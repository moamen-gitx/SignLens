"""
Real-Time ASL (American Sign Language) Translator  -  TEST PROGRAM
===================================================================
Pipeline
    1. OpenCV grabs webcam frames.
    2. MediaPipe HandLandmarker (runs locally) finds 21 points per hand.
       We draw those dots + lines on the live video so you can SEE what it sees.
    3. A small state machine ("SignSegmenter") detects when you start signing
       (hands appear) and when you finish (hands leave / lower).
    4. A few frames of that sign are sent to a cloud AI vision API
       (Claude or Gemini) which answers with the English word (a "gloss").
    5. When you stop signing for a few seconds, the collected words are sent
       to the API again to be rewritten as one natural English sentence.

The GUI is plain Tkinter (ships with Python, nothing to install).
Network calls run in a background thread so the video never freezes.
"""

import base64
import os
import queue
import sys
import threading
import time
import tkinter as tk
import urllib.request
from tkinter import messagebox

import cv2
import mediapipe as mp
import requests

# ----------------------------------------------------------------------------
# 1. SETTINGS  (safe to edit)
# ----------------------------------------------------------------------------
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(SCRIPT_DIR, "hand_landmarker.task")
MODEL_URL = ("https://storage.googleapis.com/mediapipe-models/hand_landmarker/"
             "hand_landmarker/float16/latest/hand_landmarker.task")

# --- AI provider -------------------------------------------------------------
PROVIDER = "auto"                      # "auto" | "claude" | "gemini"
CLAUDE_MODEL = "claude-sonnet-5-5"     # faster/cheaper: "claude-haiku-5-5"
GEMINI_MODEL = "gemini-3.5-flash-lite"  # Gemini model names change often
REQUEST_TIMEOUT = 40                   # seconds to wait for the API

# --- Camera ------------------------------------------------------------------
CAMERA_INDEX = 0                       # try 1 if you have several cameras
FRAME_WIDTH, FRAME_HEIGHT = 640, 480
MAX_HANDS = 2

# --- When does a "sign" start and end? ---------------------------------------
MIN_HAND_FRAMES = 5            # hand must be seen this many frames to start
HANDS_GONE_SECONDS = 0.8       # hands missing this long = sign finished
MIN_SIGN_SECONDS = 0.6         # shorter than this is treated as noise
MAX_SIGN_SECONDS = 4.0         # very long sign is cut and sent anyway
SENTENCE_PAUSE_SECONDS = 3.0   # hands away this long = sentence finished
RECORD_EVERY_SECONDS = 0.1     # store roughly 10 frames/second while signing

# --- What we send to the AI --------------------------------------------------
FRAMES_TO_SEND = 6             # evenly spaced frames from the sign
SEND_WIDTH = 512               # resize before sending (cheaper + faster)
JPEG_QUALITY = 75

# Restricting the AI to a known word list makes it MUCH more accurate.
# Set RESTRICT_TO_VOCAB = False to let it guess any ASL sign.
RESTRICT_TO_VOCAB = True
VOCABULARY = [
    "HELLO", "GOODBYE", "THANK-YOU", "PLEASE", "SORRY", "YES", "NO", "HELP",
    "WATER", "EAT", "DRINK", "FOOD", "MORE", "STOP", "GO", "WANT", "LOVE",
    "FRIEND", "FAMILY", "GOOD", "BAD", "NAME", "ME", "YOU", "WHERE", "WHAT",
    "WHO", "WHY", "BATHROOM", "DOCTOR", "SCHOOL", "HOME", "WORK", "TODAY",
    "TOMORROW", "YESTERDAY",
]

# --- Drawing -----------------------------------------------------------------
# Which landmark index connects to which (MediaPipe's 21-point hand model).
HAND_CONNECTIONS = [
    (0, 1), (1, 2), (2, 3), (3, 4),            # thumb
    (0, 5), (5, 6), (6, 7), (7, 8),            # index finger
    (5, 9), (9, 10), (10, 11), (11, 12),       # middle finger
    (9, 13), (13, 14), (14, 15), (15, 16),     # ring finger
    (13, 17), (17, 18), (18, 19), (19, 20),    # pinky
    (0, 17),                                   # edge of the palm
]
FINGERTIPS = {4, 8, 12, 16, 20}


# ----------------------------------------------------------------------------
# 2. SMALL HELPERS
# ----------------------------------------------------------------------------
def load_env_file():
    """Read KEY=VALUE lines from a '.env' file next to this script (optional)."""
    path = os.path.join(SCRIPT_DIR, ".env")
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip("\"'"))


def ensure_hand_model():
    """Download MediaPipe's hand model (about 8 MB) the first time only."""
    if os.path.exists(MODEL_PATH):
        return
    print("Downloading hand model (first run only)...")
    urllib.request.urlretrieve(MODEL_URL, MODEL_PATH)


def open_camera():
    """Open the webcam. DirectShow backend is faster/more reliable on Windows."""
    backend = cv2.CAP_DSHOW if sys.platform.startswith("win") else cv2.CAP_ANY
    cap = cv2.VideoCapture(CAMERA_INDEX, backend)
    if not cap.isOpened():
        cap.release()
        cap = cv2.VideoCapture(CAMERA_INDEX)
    if not cap.isOpened():
        raise RuntimeError(
            f"Could not open camera {CAMERA_INDEX}. Close other apps using the "
            "camera, or change CAMERA_INDEX at the top of the file.")
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)
    return cap


def create_hand_landmarker():
    """Build the MediaPipe HandLandmarker (new 'Tasks' API, VIDEO mode)."""
    # We pass the model as bytes instead of a path: MediaPipe can fail on
    # folder names containing non-English characters.
    with open(MODEL_PATH, "rb") as f:
        model_bytes = f.read()
    options = mp.tasks.vision.HandLandmarkerOptions(
        base_options=mp.tasks.BaseOptions(model_asset_buffer=model_bytes),
        running_mode=mp.tasks.vision.RunningMode.VIDEO,
        num_hands=MAX_HANDS,
        min_hand_detection_confidence=0.5,
        min_hand_presence_confidence=0.5,
        min_tracking_confidence=0.5,
    )
    return mp.tasks.vision.HandLandmarker.create_from_options(options)


def draw_hands(frame, hands):
    """Draw green lines and red dots on every detected hand (in place)."""
    height, width = frame.shape[:2]
    for hand in hands:
        # Landmarks are normalised (0..1); convert to pixel positions.
        points = [(int(lm.x * width), int(lm.y * height)) for lm in hand]
        for a, b in HAND_CONNECTIONS:
            cv2.line(frame, points[a], points[b], (0, 255, 0), 2)
        for index, point in enumerate(points):
            radius = 6 if index in FINGERTIPS else 4
            cv2.circle(frame, point, radius, (0, 0, 255), -1)


def frame_to_photo(frame_bgr):
    """Convert an OpenCV frame to a Tk image using the PPM format (no Pillow)."""
    rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)
    height, width = rgb.shape[:2]
    header = f"P6\n{width} {height}\n255\n".encode("ascii")
    return tk.PhotoImage(width=width, height=height,
                         data=header + rgb.tobytes(), format="PPM")


def pick_evenly(items, count):
    """Pick `count` evenly spaced items, always keeping first and last."""
    if len(items) <= count:
        return list(items)
    if count == 1:
        return [items[len(items) // 2]]
    step = (len(items) - 1) / (count - 1)
    return [items[round(i * step)] for i in range(count)]


def frame_to_jpeg_b64(frame_bgr):
    """Resize, un-mirror and JPEG-encode a frame as a base64 string."""
    height, width = frame_bgr.shape[:2]
    new_height = int(height * SEND_WIDTH / width)
    small = cv2.resize(frame_bgr, (SEND_WIDTH, new_height))
    # The screen shows a mirror view for comfort; the AI should see the raw
    # camera view (how a person facing you would see your signing).
    small = cv2.flip(small, 1)
    ok, buffer = cv2.imencode(".jpg", small, [cv2.IMWRITE_JPEG_QUALITY, JPEG_QUALITY])
    if not ok:
        raise RuntimeError("Could not encode frame as JPEG")
    return base64.b64encode(buffer.tobytes()).decode("ascii")


def clean_gloss(text):
    """Normalise the AI's answer to a single UPPERCASE-WORD token."""
    # Take the first line that is not empty or just markdown code fences.
    lines = [ln.strip() for ln in text.strip().splitlines()
             if ln.strip().strip("`")]
    word = lines[0] if lines else ""
    word = word.strip(" .,:;!?\"'`*").upper().replace(" ", "-")[:40]
    if not word:
        return "UNKNOWN"
    if RESTRICT_TO_VOCAB and word != "UNKNOWN" and word not in VOCABULARY:
        return "UNKNOWN"
    return word


# ----------------------------------------------------------------------------
# 3. SIGN SEGMENTER  (decides where one sign starts and ends)
# ----------------------------------------------------------------------------
class SignSegmenter:
    """Feed it one camera frame at a time; it returns a list of frames each
    time a sign has just finished. Pure logic - no camera or GUI inside."""

    def __init__(self):
        self.state = "IDLE"          # "IDLE" or "SIGNING"
        self.frames = []
        self.start_time = 0.0
        self.last_hand_time = 0.0
        self.last_store_time = 0.0
        self.seen_streak = 0

    def update(self, now, hands_visible, frame):
        if hands_visible:
            self.last_hand_time = now
            self.seen_streak += 1
            if self.state == "IDLE" and self.seen_streak >= MIN_HAND_FRAMES:
                self.state = "SIGNING"
                self.start_time = now
                self.last_store_time = 0.0
                self.frames = []
        else:
            self.seen_streak = 0

        if self.state != "SIGNING":
            return None

        # Keep a clean copy of the frame (10 per second) while hands are visible.
        if hands_visible and now - self.last_store_time >= RECORD_EVERY_SECONDS:
            self.frames.append(frame.copy())
            self.last_store_time = now

        hands_gone = now - self.last_hand_time >= HANDS_GONE_SECONDS
        too_long = now - self.start_time >= MAX_SIGN_SECONDS
        if hands_gone or too_long:
            return self._finish(now, keep_signing=too_long and not hands_gone)
        return None

    def force_finish(self, now):
        """Used by the 'Translate now' button."""
        if self.state != "SIGNING":
            return None
        self.last_hand_time = max(self.last_hand_time, now)
        return self._finish(now, keep_signing=False)

    def _finish(self, now, keep_signing):
        frames = self.frames
        duration = self.last_hand_time - self.start_time
        self.frames = []
        if keep_signing:
            self.start_time = now        # keep recording the next chunk
        else:
            self.state = "IDLE"
            self.seen_streak = 0
        if duration < MIN_SIGN_SECONDS or len(frames) < 2:
            return None                  # too short: probably noise
        return frames


# ----------------------------------------------------------------------------
# 4. AI CLIENT  (Claude or Gemini over plain HTTPS using `requests`)
# ----------------------------------------------------------------------------
class AIError(Exception):
    """Raised when an API call fails; message is shown to the user."""


class AIClient:
    def __init__(self):
        claude_key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
        gemini_key = os.environ.get("GEMINI_API_KEY", "").strip()
        wanted = PROVIDER.lower()
        self.provider, self.key, self.model = None, "", ""
        if wanted in ("auto", "claude") and claude_key:
            self.provider, self.key, self.model = "claude", claude_key, CLAUDE_MODEL
        elif wanted in ("auto", "gemini") and gemini_key:
            self.provider, self.key, self.model = "gemini", gemini_key, GEMINI_MODEL

    @property
    def ready(self):
        return self.provider is not None

    # ---- public functions ---------------------------------------------------
    def identify_sign(self, frames):
        """Send a few frames of one sign; get back a cleaned gloss word."""
        chosen = pick_evenly(frames, FRAMES_TO_SEND)
        parts = [("text", f"Here are {len(chosen)} frames, in time order, "
                          "of ONE sign.")]
        for number, frame in enumerate(chosen, start=1):
            parts.append(("text", f"Frame {number}:"))
            parts.append(("image", frame_to_jpeg_b64(frame)))
        parts.append(("text", "Which sign is this? Answer with the gloss only."))
        return clean_gloss(self._ask(self._sign_prompt(), parts, max_tokens=30))

    def build_sentence(self, glosses):
        """Turn a list of gloss words into one natural English sentence."""
        system = (
            "You convert American Sign Language gloss into natural English. "
            "You get gloss words in the order they were signed. Write ONE "
            "short, grammatical English sentence that fits them. Ignore "
            "UNKNOWN. Do not invent details the words do not suggest. "
            "Reply with the sentence only.")
        parts = [("text", "Gloss: " + " ".join(glosses))]
        return self._ask(system, parts, max_tokens=80).strip()

    # ---- internals ----------------------------------------------------------
    @staticmethod
    def _sign_prompt():
        prompt = (
            "You are an expert American Sign Language (ASL) interpreter. You "
            "will see webcam frames, in time order, covering ONE sign (a word, "
            "a fingerspelled letter or a short phrase). The camera shows the "
            "signer as a person facing them would see them, so the signer's "
            "RIGHT hand appears on the LEFT of the image. Reply with ONLY the "
            "English gloss in UPPERCASE, using hyphens instead of spaces "
            "(for example HELLO or THANK-YOU). No explanation. If no clear "
            "sign is visible or you are not reasonably sure, reply UNKNOWN.")
        if RESTRICT_TO_VOCAB:
            prompt += (" You MUST answer with exactly one word from this list, "
                       "or UNKNOWN: " + ", ".join(VOCABULARY) + ".")
        return prompt

    def _ask(self, system, parts, max_tokens):
        if not self.ready:
            raise AIError("No API key found. See the setup guide.")
        if self.provider == "claude":
            return self._ask_claude(system, parts, max_tokens)
        return self._ask_gemini(system, parts, max_tokens)

    def _ask_claude(self, system, parts, max_tokens):
        content = []
        for kind, value in parts:
            if kind == "image":
                content.append({"type": "image", "source": {
                    "type": "base64", "media_type": "image/jpeg", "data": value}})
            else:
                content.append({"type": "text", "text": value})
        body = {"model": self.model, "max_tokens": max_tokens, "system": system,
                "messages": [{"role": "user", "content": content}]}
        headers = {"x-api-key": self.key, "anthropic-version": "2023-06-01",
                   "content-type": "application/json"}
        data = self._post("https://api.anthropic.com/v1/messages", headers, body)
        return "".join(block.get("text", "") for block in data.get("content", [])
                       if block.get("type") == "text")

    def _ask_gemini(self, system, parts, max_tokens):
        gem_parts = []
        for kind, value in parts:
            if kind == "image":
                gem_parts.append({"inline_data": {"mime_type": "image/jpeg",
                                                  "data": value}})
            else:
                gem_parts.append({"text": value})
        # Gemini counts hidden "thinking" tokens in the limit, so keep it roomy.
        body = {"systemInstruction": {"parts": [{"text": system}]},
                "contents": [{"role": "user", "parts": gem_parts}],
                "generationConfig": {"temperature": 0,
                                     "maxOutputTokens": max(512, max_tokens)}}
        url = ("https://generativelanguage.googleapis.com/v1beta/models/"
               f"{self.model}:generateContent")
        headers = {"x-goog-api-key": self.key, "Content-Type": "application/json"}
        data = self._post(url, headers, body)
        try:
            parts_out = data["candidates"][0]["content"]["parts"]
        except (KeyError, IndexError):
            raise AIError("Gemini returned no answer (blocked or empty).")
        return "".join(p.get("text", "") for p in parts_out if not p.get("thought"))

    @staticmethod
    def _post(url, headers, body):
        """POST JSON with one retry for temporary errors; returns parsed JSON."""
        last_error = "unknown error"
        for attempt in range(2):
            try:
                response = requests.post(url, headers=headers, json=body,
                                         timeout=REQUEST_TIMEOUT)
            except requests.RequestException as exc:
                last_error = f"network problem: {exc}"
                time.sleep(1.0)
                continue
            if response.status_code == 200:
                try:
                    return response.json()
                except ValueError:
                    raise AIError("API returned something that is not JSON.")
            last_error = f"HTTP {response.status_code}: {response.text[:200]}"
            if response.status_code in (429, 500, 502, 503, 529):
                time.sleep(2.0)          # busy / rate limited: wait and retry
                continue
            break                        # e.g. 401 bad key: retrying is useless
        raise AIError(last_error)


# ----------------------------------------------------------------------------
# 5. BACKGROUND WORKER  (keeps slow network calls off the GUI thread)
# ----------------------------------------------------------------------------
class Worker(threading.Thread):
    """Takes jobs from `jobs`, calls the AI, puts answers in `results`.
    Jobs are handled one at a time, so signs stay in the order you made them."""

    def __init__(self, client, jobs, results):
        super().__init__(daemon=True)
        self.client, self.jobs, self.results = client, jobs, results

    def run(self):
        while True:
            job = self.jobs.get()
            if job is None:              # shutdown signal
                break
            kind, payload = job
            started = time.monotonic()
            try:
                if kind == "sign":
                    answer = self.client.identify_sign(payload)
                else:
                    answer = self.client.build_sentence(payload)
                self.results.put((kind, answer, time.monotonic() - started))
            except Exception as exc:     # never let the thread die silently
                self.results.put(("error:" + kind, str(exc), 0.0))


# ----------------------------------------------------------------------------
# 6. THE GUI APPLICATION
# ----------------------------------------------------------------------------
class App:
    def __init__(self, root):
        self.root = root
        root.title("ASL Real-Time Translator (test)")
        root.protocol("WM_DELETE_WINDOW", self.on_close)

        self.client = AIClient()
        self.cap = open_camera()
        self.landmarker = create_hand_landmarker()
        self.segmenter = SignSegmenter()
        self.jobs, self.results = queue.Queue(), queue.Queue()
        self.worker = Worker(self.client, self.jobs, self.results)
        self.worker.start()

        self.glosses = []        # words recognised for the current sentence
        self.pending_signs = 0   # sign jobs still waiting for the AI
        self.last_timestamp = 0  # MediaPipe needs strictly increasing times
        self.fps, self.fps_time, self.fps_count = 0.0, time.monotonic(), 0

        self.build_widgets()
        if self.client.ready:
            self.log(f"Using {self.client.provider} ({self.client.model}).")
        else:
            self.log("NO API KEY FOUND - camera and hand dots work, but "
                     "translation is disabled. See the setup guide.")
        self.update_frame()
        self.poll_results()

    # ---- widgets ------------------------------------------------------------
    def build_widgets(self):
        self.video_label = tk.Label(self.root)
        self.video_label.pack()

        self.status_var = tk.StringVar(value="Starting...")
        tk.Label(self.root, textvariable=self.status_var, anchor="w",
                 font=("Consolas", 10)).pack(fill="x", padx=6)

        self.words_var = tk.StringVar(value="Words so far: -")
        tk.Label(self.root, textvariable=self.words_var, anchor="w",
                 font=("Arial", 12)).pack(fill="x", padx=6, pady=(6, 0))

        self.sentence_var = tk.StringVar(value="Sentence: -")
        tk.Label(self.root, textvariable=self.sentence_var, anchor="w",
                 justify="left", wraplength=620, font=("Arial", 15, "bold")
                 ).pack(fill="x", padx=6, pady=4)

        buttons = tk.Frame(self.root)
        buttons.pack(fill="x", padx=6, pady=4)
        for text, command in (("Translate sign now", self.translate_now),
                              ("Finish sentence", self.finish_sentence),
                              ("Clear words", self.clear_words),
                              ("Quit", self.on_close)):
            tk.Button(buttons, text=text, command=command).pack(side="left", padx=3)

        self.log_box = tk.Text(self.root, height=8, state="disabled",
                               font=("Consolas", 9))
        self.log_box.pack(fill="both", padx=6, pady=(0, 6))

    def log(self, message):
        stamp = time.strftime("%H:%M:%S")
        self.log_box.configure(state="normal")
        self.log_box.insert("end", f"[{stamp}] {message}\n")
        self.log_box.see("end")
        self.log_box.configure(state="disabled")

    # ---- main video loop (runs ~30 times per second) -------------------------
    def update_frame(self):
        ok, frame = self.cap.read()
        if not ok:
            self.status_var.set("Camera read failed - retrying...")
            self.root.after(200, self.update_frame)
            return

        frame = cv2.flip(frame, 1)                     # mirror view
        now = time.monotonic()

        # 1) find hands (timestamp in ms must always increase)
        timestamp = max(int(now * 1000), self.last_timestamp + 1)
        self.last_timestamp = timestamp
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        try:
            result = self.landmarker.detect_for_video(mp_image, timestamp)
            hands = result.hand_landmarks
        except Exception as exc:
            hands = []
            self.log(f"Hand tracking error: {exc}")

        # 2) segmentation (stores CLEAN frames, so call before drawing)
        finished = self.segmenter.update(now, len(hands) > 0, frame)
        if finished:
            self.submit_sign(finished)

        # 3) auto-finish the sentence after a pause with no hands
        idle_for = now - self.segmenter.last_hand_time
        if (self.glosses and self.pending_signs == 0
                and self.segmenter.state == "IDLE"
                and idle_for >= SENTENCE_PAUSE_SECONDS):
            self.finish_sentence()

        # 4) draw dots/lines and show
        draw_hands(frame, hands)
        self.update_fps(now)
        state = self.segmenter.state
        self.status_var.set(
            f"hands: {len(hands)} | state: {state} | buffered frames: "
            f"{len(self.segmenter.frames)} | waiting for AI: {self.pending_signs}"
            f" | {self.fps:.0f} FPS")
        color = (0, 200, 255) if state == "SIGNING" else (200, 200, 200)
        cv2.putText(frame, state, (10, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)
        photo = frame_to_photo(frame)
        self.video_label.configure(image=photo)
        self.video_label.image = photo                 # keep a reference!
        self.root.after(10, self.update_frame)

    def update_fps(self, now):
        self.fps_count += 1
        if now - self.fps_time >= 1.0:
            self.fps = self.fps_count / (now - self.fps_time)
            self.fps_time, self.fps_count = now, 0

    # ---- talking to the worker ------------------------------------------------
    def submit_sign(self, frames):
        if not self.client.ready:
            self.log("Sign captured, but no API key is set.")
            return
        self.pending_signs += 1
        self.jobs.put(("sign", frames))
        self.log(f"Sign captured ({len(frames)} frames) - asking the AI...")

    def poll_results(self):
        """Check (10x/second) whether the worker has finished anything."""
        while True:
            try:
                kind, text, seconds = self.results.get_nowait()
            except queue.Empty:
                break
            if kind == "sign":
                self.pending_signs -= 1
                self.log(f"AI says: {text}  ({seconds:.1f}s)")
                if text != "UNKNOWN":
                    self.glosses.append(text)
                    self.words_var.set("Words so far: " + " ".join(self.glosses))
            elif kind == "sentence":
                self.sentence_var.set("Sentence: " + text)
                self.log(f"Sentence: {text}  ({seconds:.1f}s)")
            elif kind == "error:sign":
                self.pending_signs -= 1
                self.log(f"API ERROR: {text}")
            else:
                self.log(f"API ERROR: {text}")
        self.root.after(100, self.poll_results)

    # ---- button handlers --------------------------------------------------------
    def translate_now(self):
        frames = self.segmenter.force_finish(time.monotonic())
        if frames:
            self.submit_sign(frames)
        else:
            self.log("Nothing to translate yet - show your hand first.")

    def finish_sentence(self):
        if not self.glosses:
            return
        words, self.glosses = self.glosses, []
        self.words_var.set("Words so far: -")
        if not self.client.ready:
            return
        self.jobs.put(("sentence", words))
        self.log("Building sentence from: " + " ".join(words))

    def clear_words(self):
        self.glosses = []
        self.words_var.set("Words so far: -")
        self.sentence_var.set("Sentence: -")

    def on_close(self):
        self.jobs.put(None)                            # stop the worker
        self.cap.release()
        self.landmarker.close()
        self.root.destroy()


# ----------------------------------------------------------------------------
# 7. START-UP
# ----------------------------------------------------------------------------
def main():
    load_env_file()
    root = tk.Tk()
    try:
        ensure_hand_model()
        App(root)
    except Exception as exc:
        messagebox.showerror("Could not start", str(exc))
        root.destroy()
        return
    root.mainloop()


if __name__ == "__main__":
    main()
