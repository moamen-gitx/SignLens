"""
Real-time ASL -> English translator (prototype)

Runs locally : OpenCV (webcam + window) and MediaPipe HandLandmarker (draws the
               hand skeleton and detects when you are signing).
Runs in cloud: Google Gemini API (free tier, vision). Frames of each signing
               segment are sent to the model, which returns ASL glosses and a
               natural English sentence.

Keys:  SPACE = translate what was captured so far
       C     = clear the on-screen text
       Q/ESC = quit
"""

import json
import os
import queue
import sys
import threading
import time
import urllib.request

import cv2
import mediapipe as mp
from dotenv import load_dotenv
from google import genai
from google.genai import types
from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision

load_dotenv()

# ----------------------------- settings --------------------------------------
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
CAMERA_INDEX = 0          # try 1 or 2 if you get the wrong/black camera
SAMPLE_EVERY = 0.15       # seconds between frames kept while hands are visible
PAUSE_SECONDS = 1.2       # hands gone this long = end of a phrase
MIN_SEGMENT = 0.6         # ignore hand "blips" shorter than this (seconds)
MAX_SEGMENT = 5.0         # translate anyway if someone signs nonstop this long
MAX_FRAMES_SENT = 10      # frames sent to the API per phrase
SEND_WIDTH = 640          # width of frames sent to the API (pixels)
JPEG_QUALITY = 75
CONTEXT_SENTENCES = 3     # previous sentences sent as context
MIN_SECONDS_BETWEEN_CALLS = 6.0   # keeps you under the free-tier requests/minute limit

HAND_MODEL_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hand_landmarker.task")
HAND_MODEL_URL = (
    "https://storage.googleapis.com/mediapipe-models/hand_landmarker/"
    "hand_landmarker/float16/latest/hand_landmarker.task"
)

FONT = cv2.FONT_HERSHEY_SIMPLEX

# The 21 hand landmarks and which ones are joined by lines
HAND_CONNECTIONS = [
    (0, 1), (1, 2), (2, 3), (3, 4),            # thumb
    (0, 5), (5, 6), (6, 7), (7, 8),            # index
    (5, 9), (9, 10), (10, 11), (11, 12),       # middle
    (9, 13), (13, 14), (14, 15), (15, 16),     # ring
    (13, 17), (17, 18), (18, 19), (19, 20),    # pinky
    (0, 17),                                   # palm edge
]

SYSTEM_PROMPT = """You are the recognition engine of a sign language translator prototype.
You receive evenly spaced frames from one short webcam clip of a person signing American Sign Language (ASL). The frames are NOT mirrored.

Task: work out which ASL signs (or fingerspelled letters) were performed, in order, and write the natural English sentence they express.

Rules:
- Write glosses in UPPERCASE (HELLO, THANK-YOU, WATER). Fingerspelled words use hyphenated letters (D-O-C).
- Base your answer only on what is visible: handshape, location on the body/face, palm orientation, and movement across the frames.
- Do not guess. If the frames are too unclear to identify a sign, leave it out. If nothing meaningful is visible, return empty values.
- Previous sentences are given for context only; never repeat them.
- Reply with ONLY this JSON and nothing else:
{"glosses": ["..."], "sentence": "...", "confidence": "low" | "medium" | "high"}"""


# ----------------------------- helpers ---------------------------------------
def ensure_hand_model():
    """Download MediaPipe's hand model once (about 8 MB) if it is not here yet."""
    if os.path.exists(HAND_MODEL_PATH):
        return
    print("Downloading hand_landmarker.task (one time only)...")
    try:
        urllib.request.urlretrieve(HAND_MODEL_URL, HAND_MODEL_PATH)
    except Exception as e:
        sys.exit(
            f"Could not download the hand model: {e}\n"
            f"Download it manually from:\n{HAND_MODEL_URL}\n"
            f"and save it next to this script as hand_landmarker.task"
        )


def encode_frame(frame):
    """Resize a BGR frame and return it as JPEG bytes."""
    h, w = frame.shape[:2]
    scale = SEND_WIDTH / w
    small = cv2.resize(frame, (SEND_WIDTH, int(h * scale)))
    ok, buf = cv2.imencode(".jpg", small, [cv2.IMWRITE_JPEG_QUALITY, JPEG_QUALITY])
    return buf.tobytes()


def pick_evenly(items, n):
    if len(items) <= n:
        return list(items)
    step = (len(items) - 1) / (n - 1)
    return [items[round(i * step)] for i in range(n)]


def parse_json(text):
    if not text:
        return None
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end == -1:
        return None
    try:
        return json.loads(text[start : end + 1])
    except json.JSONDecodeError:
        return None


def wrap(text, width=58):
    lines, cur = [], ""
    for word in text.split():
        if len(cur) + len(word) + 1 > width:
            lines.append(cur)
            cur = word
        else:
            cur = (cur + " " + word).strip()
    if cur:
        lines.append(cur)
    return lines


def draw_hand(img, landmarks):
    """Draw the dots and lines for one hand (landmarks are normalized 0..1)."""
    h, w = img.shape[:2]
    pts = [(int(lm.x * w), int(lm.y * h)) for lm in landmarks]
    for a, b in HAND_CONNECTIONS:
        cv2.line(img, pts[a], pts[b], (0, 255, 0), 2, cv2.LINE_AA)
    for p in pts:
        cv2.circle(img, p, 4, (0, 0, 255), -1, cv2.LINE_AA)


# ----------------------------- API worker ------------------------------------
def translate_clip(client, frames_jpeg, previous_sentences):
    """Send one clip to Gemini and return the parsed JSON dict."""
    contents = []
    for i, jpg in enumerate(frames_jpeg, 1):
        contents.append(f"Frame {i}/{len(frames_jpeg)}")
        contents.append(types.Part.from_bytes(data=jpg, mime_type="image/jpeg"))
    context = " | ".join(previous_sentences) if previous_sentences else "(none)"
    contents.append(
        f"Return the JSON for this clip."
    )
    resp = client.models.generate_content(
        model=MODEL,
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            response_mime_type="application/json",
            temperature=0.2,
            max_output_tokens=2048,
        ),
    )
    return parse_json(resp.text)


def worker(client, jobs, state):
    last_call = 0.0
    while True:
        frames = jobs.get()
        if frames is None:
            return
        try:
            wait = MIN_SECONDS_BETWEEN_CALLS - (time.time() - last_call)
            if wait > 0:
                with state["lock"]:
                    state["status"] = f"Waiting {wait:.0f}s (free-tier rate limit)..."
                time.sleep(wait)
            with state["lock"]:
                state["status"] = "Translating..."
                prev = state["sentences"][-CONTEXT_SENTENCES:]
            last_call = time.time()
            result = translate_clip(client, frames, prev)
            with state["lock"]:
                if not result:
                    state["status"] = "Could not parse the model reply"
                elif not result.get("sentence"):
                    state["status"] = "No clear sign detected in that clip"
                else:
                    state["glosses"] = result.get("glosses", [])
                    state["sentences"].append(result["sentence"])
                    state["status"] = f"Done (confidence: {result.get('confidence', '?')})"
                    print(f"GLOSSES : {' '.join(state['glosses'])}")
                    print(f"ENGLISH : {result['sentence']}  [{result.get('confidence', '?')}]\n")
        except Exception as e:  # network, bad key, wrong model name, quota, etc.
            msg = str(e)
            with state["lock"]:
                if "429" in msg or "RESOURCE_EXHAUSTED" in msg:
                    state["status"] = "Free-tier limit hit - wait a minute (or until tomorrow)"
                else:
                    state["status"] = f"API error: {msg[:80]}"
            print("API error:", e)
        finally:
            with state["lock"]:
                state["pending"] -= 1


# ----------------------------- drawing ---------------------------------------
def draw_overlay(img, hands_visible, n_frames, state):
    h, w = img.shape[:2]
    with state["lock"]:
        pending = state["pending"]
        status = state["status"]
        glosses = list(state["glosses"])
        sentences = list(state["sentences"][-2:])

    color = (0, 255, 0) if hands_visible else (0, 0, 255)
    cv2.putText(
        img,
        f"hands: {'YES' if hands_visible else 'no'} | captured frames: {n_frames} | waiting on API: {pending}",
        (10, 22), FONT, 0.55, color, 1, cv2.LINE_AA,
    )
    cv2.putText(img, status, (10, 44), FONT, 0.55, (255, 255, 0), 1, cv2.LINE_AA)

    lines = []
    if glosses:
        lines += wrap("Glosses: " + " ".join(glosses))
    for s in sentences:
        lines += wrap("> " + s)
    lines = lines[-6:]
    if lines:
        panel_h = 24 * len(lines) + 12
        cv2.rectangle(img, (0, h - panel_h), (w, h), (0, 0, 0), -1)
        for i, line in enumerate(lines):
            cv2.putText(
                img, line, (10, h - panel_h + 24 * (i + 1)),
                FONT, 0.6, (255, 255, 255), 1, cv2.LINE_AA,
            )


# ----------------------------- main ------------------------------------------
def main():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        sys.exit("GEMINI_API_KEY not found. Put it in a .env file next to this script.")

    ensure_hand_model()
    client = genai.Client(api_key=api_key)
    state = {"lock": threading.Lock(), "sentences": [], "glosses": [], "status": "Ready", "pending": 0}
    jobs = queue.Queue()
    threading.Thread(target=worker, args=(client, jobs, state), daemon=True).start()

    cap = cv2.VideoCapture(CAMERA_INDEX, cv2.CAP_DSHOW) if os.name == "nt" else cv2.VideoCapture(CAMERA_INDEX)
    if not cap.isOpened():
        sys.exit(f"Could not open camera {CAMERA_INDEX}. Try another CAMERA_INDEX.")

    options = vision.HandLandmarkerOptions(
        base_options=mp_python.BaseOptions(model_asset_path=HAND_MODEL_PATH),
        running_mode=vision.RunningMode.VIDEO,
        num_hands=2,
        min_hand_detection_confidence=0.6,
        min_hand_presence_confidence=0.5,
        min_tracking_confidence=0.5,
    )

    seg_frames, seg_start, last_seen, last_sample = [], None, 0.0, 0.0

    def submit():
        nonlocal seg_frames
        if seg_frames:
            with state["lock"]:
                state["pending"] += 1
            jobs.put(pick_evenly(seg_frames, MAX_FRAMES_SENT))
        seg_frames = []

    t0, last_ts = time.time(), -1

    with vision.HandLandmarker.create_from_options(options) as landmarker:
        while True:
            ok, frame = cap.read()
            if not ok:
                print("Camera read failed.")
                break
            now = time.time()

            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
            ts = int((now - t0) * 1000)
            ts = max(ts, last_ts + 1)  # timestamps must keep increasing
            last_ts = ts
            result = landmarker.detect_for_video(mp_image, ts)
            hands_visible = len(result.hand_landmarks) > 0

            # Draw the dots + lines on a copy (the clean frame is what gets sent to the API)
            annotated = frame.copy()
            for hand in result.hand_landmarks:
                draw_hand(annotated, hand)

            # ---- phrase segmentation ----
            if hands_visible:
                last_seen = now
                if seg_start is None:
                    seg_start, last_sample = now, 0.0
                if now - last_sample >= SAMPLE_EVERY:
                    seg_frames.append(encode_frame(frame))  # unmirrored, clean frame
                    last_sample = now

            if seg_start is not None:
                ended = (now - last_seen) >= PAUSE_SECONDS
                too_long = (now - seg_start) >= MAX_SEGMENT
                if ended or too_long:
                    if last_seen - seg_start >= MIN_SEGMENT:
                        submit()
                    else:
                        seg_frames = []
                    seg_start = None if ended else now

            # Mirror only the display so it feels like a mirror; text is drawn afterwards
            display = cv2.flip(annotated, 1)
            draw_overlay(display, hands_visible, len(seg_frames), state)
            cv2.imshow("ASL translator (SPACE=translate now, C=clear, Q=quit)", display)

            key = cv2.waitKey(1) & 0xFF
            if key in (ord("q"), 27):
                break
            elif key == ord(" "):
                submit()
                seg_start = None
            elif key == ord("c"):
                with state["lock"]:
                    state["sentences"].clear()
                    state["glosses"] = []
                    state["status"] = "Cleared"

    jobs.put(None)
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
