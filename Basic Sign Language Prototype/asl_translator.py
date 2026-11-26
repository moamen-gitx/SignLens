import os
import sys
import time
import textwrap
import threading
import urllib.request
from pathlib import Path

import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision
from google import genai
from google.genai import types

# =============================================================================
# CONFIGURATION
# =============================================================================
# "gemini-3.5-flash-lite" is fastest and cheapest for real-time testing.
# Swap to "gemini-3.8-flash" if you want higher accuracy on complex sentences.
MODEL_NAME = "gemini-3.5-flash-lite"

# MediaPipe official hand landmarker bundle (auto-downloaded if missing)
MODEL_URL = (
    "https://storage.googleapis.com/mediapipe-models/"
    "hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task"
)
MODEL_PATH = Path(__file__).parent / "hand_landmarker.task"

# Real-time capture & API pacing settings
FRAME_SAMPLE_INTERVAL = 0.35   # Seconds between buffered frames while signing
MAX_BUFFERED_FRAMES = 6        # Max frames sent per API call (motion window)
AUTO_TRANSLATE_INTERVAL = 3.0  # Translate every N seconds while signing
HAND_DROP_PAUSE = 1.0          # Also translate 1s after hands leave frame

# Standard 21-landmark hand skeleton connections
HAND_CONNECTIONS = [
    (0, 1), (1, 2), (2, 3), (3, 4),          # Thumb
    (0, 5), (5, 6), (6, 7), (7, 8),          # Index
    (5, 9), (9, 10), (10, 11), (11, 12),     # Middle
    (9, 13), (13, 14), (14, 15), (15, 16),   # Ring
    (13, 17), (17, 18), (18, 19), (19, 20),  # Pinky
    (0, 17),                                 # Palm base
]
FINGERTIP_IDS = {4, 8, 12, 16, 20}

SYSTEM_INSTRUCTION = (
    "You are an expert American Sign Language (ASL) interpreter. "
    "You will receive a chronological sequence of webcam frames showing a person "
    "signing ASL over 1 to 3 seconds. Translate the signs and fingerspelling into "
    "a single natural, readable English phrase or sentence. "
    "Use facial expression and hand motion across frames as context. "
    "Rules:\n"
    "- Output ONLY the translated English text (no quotes, explanations, or labels).\n"
    "- If the person is not clearly signing ASL (e.g., resting hands or adjusting camera), "
    "respond with exactly: ..."
)


# =============================================================================
# SHARED STATE (for non-blocking API worker thread)
# =============================================================================
state_lock = threading.Lock()
latest_translation = "Show your hands and sign in ASL..."
status_text = "Ready (show hands to begin)"
is_translating = False
recent_context: list[str] = []


def ensure_hand_model() -> str:
    """Download MediaPipe's hand_landmarker.task model once if not present."""
    if not MODEL_PATH.exists():
        print(f"Downloading MediaPipe Hand Landmarker model to {MODEL_PATH}...")
        urllib.request.urlretrieve(MODEL_URL, MODEL_PATH)
        print("Download complete.")
    return str(MODEL_PATH)


def encode_frame_jpeg(frame: np.ndarray, max_width: int = 512) -> bytes:
    """Resize and JPEG-compress a frame for fast, low-bandwidth API upload."""
    h, w = frame.shape[:2]
    if w > max_width:
        scale = max_width / w
        frame = cv2.resize(frame, (max_width, int(h * scale)))
    ok, buf = cv2.imencode(".jpg", frame, [int(cv2.IMWRITE_JPEG_QUALITY), 80])
    return buf.tobytes() if ok else b""


def draw_hand_skeleton(frame: np.ndarray, detection_result) -> int:
    """Draw dots, connecting lines, and Left/Right labels on detected hands."""
    if not detection_result.hand_landmarks:
        return 0

    h, w = frame.shape[:2]
    for idx, landmarks in enumerate(detection_result.hand_landmarks):
        points = [(int(lm.x * w), int(lm.y * h)) for lm in landmarks]

        # Draw skeleton lines
        for start_idx, end_idx in HAND_CONNECTIONS:
            cv2.line(frame, points[start_idx], points[end_idx], (0, 220, 120), 2, cv2.LINE_AA)

        # Draw landmark dots (orange for fingertips, cyan for joints)
        for lm_idx, (px, py) in enumerate(points):
            if lm_idx in FINGERTIP_IDS:
                cv2.circle(frame, (px, py), 6, (0, 140, 255), -1, cv2.LINE_AA)
                cv2.circle(frame, (px, py), 6, (255, 255, 255), 1, cv2.LINE_AA)
            else:
                cv2.circle(frame, (px, py), 4, (255, 230, 0), -1, cv2.LINE_AA)

        # Draw handedness label above the hand
        if detection_result.handedness and idx < len(detection_result.handedness):
            label = detection_result.handedness[idx][0].category_name
            min_x = min(p[0] for p in points)
            min_y = max(25, min(p[1] for p in points) - 12)
            cv2.putText(
                frame,
                f"{label} Hand",
                (min_x, min_y),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 160),
                2,
                cv2.LINE_AA,
            )

    return len(detection_result.hand_landmarks)


def draw_overlay(
    frame: np.ndarray,
    translation: str,
    status: str,
    hand_count: int,
    auto_mode: bool,
    buffered_count: int,
) -> None:
    """Draw semi-transparent top status bar and bottom translation subtitle box."""
    h, w = frame.shape[:2]
    overlay = frame.copy()

    # Top status bar
    cv2.rectangle(overlay, (0, 0), (w, 46), (20, 20, 20), -1)

    # Bottom subtitle box
    wrapped_lines = textwrap.wrap(translation, width=max(30, w // 14))[-3:]
    box_height = max(70, 32 + len(wrapped_lines) * 30)
    cv2.rectangle(overlay, (0, h - box_height), (w, h), (15, 15, 15), -1)

    cv2.addWeighted(overlay, 0.72, frame, 0.28, 0, frame)

    # Top bar text
    mode_label = "AUTO" if auto_mode else "MANUAL"
    top_info = f"Hands: {hand_count} | Buffer: {buffered_count}/{MAX_BUFFERED_FRAMES} | Mode: {mode_label} | {status}"
    cv2.putText(
        frame,
        top_info,
        (14, 29),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (220, 240, 255),
        1,
        cv2.LINE_AA,
    )

    # Bottom translated English text
    y_start = h - box_height + 34
    for i, line in enumerate(wrapped_lines):
        cv2.putText(
            frame,
            line,
            (18, y_start + i * 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.78,
            (255, 255, 255),
            2,
            cv2.LINE_AA,
        )

    # Subtle keybind hint in bottom-right
    hint = "[SPACE] Translate now  [A] Auto/Manual  [C] Clear  [Q] Quit"
    cv2.putText(
        frame,
        hint,
        (18, h - 10),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.44,
        (170, 170, 170),
        1,
        cv2.LINE_AA,
    )


def translate_frames_worker(client: genai.Client, frames_jpeg: list[bytes]) -> None:
    """Send buffered webcam frames to Gemini API in a background thread."""
    global latest_translation, status_text, is_translating

    try:
        parts = [
            types.Part.from_bytes(data=jpeg, mime_type="image/jpeg")
            for jpeg in frames_jpeg
            if jpeg
        ]
        if not parts:
            return

        with state_lock:
            context_str = " | ".join(recent_context[-3:])

        prompt = (
            f"Translate these {len(parts)} chronological ASL frames into English."
        )
        if context_str:
            prompt += f" Previous phrases for context (do not repeat unless signed again): {context_str}"

        parts.append(types.Part.from_text(text=prompt))

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=parts,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION,
                temperature=0.2,
                max_output_tokens=100,
            ),
        )

        result = (response.text or "").strip()
        with state_lock:
            if result and result != "...":
                latest_translation = result
                recent_context.append(result)
                status_text = "Translated"
                print(f"[ASL -> EN]: {result}")
            else:
                status_text = "No clear sign detected"

    except Exception as exc:
        with state_lock:
            status_text = f"API error: {type(exc).__name__}"
        print(f"[API Error]: {exc}", file=sys.stderr)
    finally:
        with state_lock:
            is_translating = False


def main() -> None:
    global latest_translation, status_text, is_translating

    model_file = ensure_hand_model()
    client = genai.Client(api_key="AQ.Ab8RN6Ivtr67cnGf8QXOClpDSzmVFfJMtAP4XvK1KtLX_d6gTw")

    # Initialize MediaPipe Hand Landmarker in VIDEO mode
    options = vision.HandLandmarkerOptions(
        base_options=mp_python.BaseOptions(model_asset_path=model_file),
        running_mode=vision.RunningMode.VIDEO,
        num_hands=2,
        min_hand_detection_confidence=0.5,
        min_hand_presence_confidence=0.5,
        min_tracking_confidence=0.5,
    )

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("ERROR: Could not open webcam (camera index 0).", file=sys.stderr)
        sys.exit(1)

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    frame_buffer: list[bytes] = []
    auto_mode = True
    last_sample_time = 0.0
    last_api_time = time.monotonic()
    last_hand_seen_time = 0.0
    last_timestamp_ms = 0

    print("Webcam started. Press Q or ESC to quit.")

    with vision.HandLandmarker.create_from_options(options) as landmarker:
        while True:
            ret, raw_frame = cap.read()
            if not ret:
                break

            now = time.monotonic()

            # Mirror for natural selfie viewing; MediaPipe expects mirrored input
            # for accurate Left/Right handedness labels.
            display_frame = cv2.flip(raw_frame, 1)
            rgb_frame = cv2.cvtColor(display_frame, cv2.COLOR_BGR2RGB)
            mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)

            # MediaPipe VIDEO mode requires strictly increasing timestamps (ms)
            timestamp_ms = max(int(now * 1000), last_timestamp_ms + 1)
            last_timestamp_ms = timestamp_ms

            detection = landmarker.detect_for_video(mp_image, timestamp_ms)
            hand_count = draw_hand_skeleton(display_frame, detection)

            # Sample clean, un-mirrored frames (true observer perspective for ASL)
            # whenever hands are visible so skeleton lines don't hide finger shapes.
            if hand_count > 0:
                last_hand_seen_time = now
                if now - last_sample_time >= FRAME_SAMPLE_INTERVAL:
                    frame_buffer.append(encode_frame_jpeg(raw_frame))
                    if len(frame_buffer) > MAX_BUFFERED_FRAMES:
                        frame_buffer.pop(0)
                    last_sample_time = now

            # Decide whether to trigger an API translation
            should_translate = False
            key = cv2.waitKey(1) & 0xFF

            if key in (ord("q"), ord("Q"), 27):  # Q or ESC
                break
            elif key in (ord("a"), ord("A")):
                auto_mode = not auto_mode
            elif key in (ord("c"), ord("C")):
                with state_lock:
                    latest_translation = "Cleared. Ready for next sign..."
                    recent_context.clear()
                    status_text = "Cleared"
                frame_buffer.clear()
            elif key == ord(" "):  # SPACE: force immediate translation
                if not frame_buffer:
                    frame_buffer.append(encode_frame_jpeg(raw_frame))
                should_translate = True

            if auto_mode and len(frame_buffer) >= 2:
                paused_after_signing = (
                    hand_count == 0 and (now - last_hand_seen_time) >= HAND_DROP_PAUSE
                )
                interval_elapsed = (
                    hand_count > 0 and (now - last_api_time) >= AUTO_TRANSLATE_INTERVAL
                )
                if paused_after_signing or interval_elapsed:
                    should_translate = True

            with state_lock:
                busy = is_translating

            if should_translate and not busy and frame_buffer:
                batch = list(frame_buffer)
                frame_buffer.clear()
                last_api_time = now
                with state_lock:
                    is_translating = True
                    status_text = "Translating via Gemini API..."
                threading.Thread(
                    target=translate_frames_worker,
                    args=(client, batch),
                    daemon=True,
                ).start()

            with state_lock:
                cur_text = latest_translation
                cur_status = status_text

            draw_overlay(
                display_frame,
                cur_text,
                cur_status,
                hand_count,
                auto_mode,
                len(frame_buffer),
            )
            cv2.imshow("Real-Time ASL Translator (MediaPipe + Gemini API)", display_frame)

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()