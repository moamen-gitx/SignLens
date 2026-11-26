"""
Hand-Gesture YouTube Controller  (test program)
===============================================
Shows your webcam in a small window, draws dots + lines on your hand
(MediaPipe's 21 hand landmarks), recognises 4 hand poses and turns them
into mouse-wheel scrolls and play/pause for whatever is playing in your browser.

Gestures (use ONE hand, palm facing the camera):
    1 finger  (index up)            -> scroll UP
    2 fingers (index + middle up)   -> scroll DOWN
    Fist      (all 4 fingers closed)-> PLAY / PAUSE (once per fist)
    Open palm (all 4 fingers up)    -> do nothing (safe "rest" pose)

Run:  python gesture_control.py
"""

import math
import os
import sys
import time
import tkinter as tk
import urllib.request
from tkinter import messagebox

import cv2                                   # camera + drawing
import mediapipe as mp                       # hand landmark detection
import pyautogui                             # sends scroll / key presses to the OS
from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision
from PIL import Image, ImageTk               # converts an OpenCV frame for Tkinter

# --------------------------------------------------------------------------
# SETTINGS  (change these to tune the program)
# --------------------------------------------------------------------------
MODEL_PATH = "hand_landmarker.task"
MODEL_URL = ("https://storage.googleapis.com/mediapipe-models/"
             "hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task")

CAMERA_INDEX = 0          # 0 = default webcam. Try 1 or 2 if the wrong camera opens
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

STABLE_FRAMES = 4         # a pose must be seen this many frames in a row to count
SCROLL_AMOUNT = 200       # wheel units per scroll step (Windows: 120 = one notch)
SCROLL_INTERVAL = 0.15    # seconds between scroll steps while the pose is held
TOGGLE_COOLDOWN = 1.0     # minimum seconds between two play/pause toggles
PLAY_PAUSE_KEY = "playpause"   # global media key. Use "k" if you prefer YouTube's own
                               # shortcut (then the browser tab must be focused)

pyautogui.PAUSE = 0       # no built-in delay after every pyautogui call
pyautogui.FAILSAFE = True  # slam the mouse into a screen corner to trigger an emergency stop

# --------------------------------------------------------------------------
# HAND GEOMETRY
# --------------------------------------------------------------------------
# MediaPipe numbers the 21 hand points like this: 0 = wrist, 1-4 = thumb,
# 5-8 = index, 9-12 = middle, 13-16 = ring, 17-20 = pinky (4,8,12,16,20 are tips).
HAND_CONNECTIONS = [
    (0, 1), (1, 2), (2, 3), (3, 4),            # thumb
    (0, 5), (5, 6), (6, 7), (7, 8),            # index
    (5, 9), (9, 10), (10, 11), (11, 12),       # middle
    (9, 13), (13, 14), (14, 15), (15, 16),     # ring
    (13, 17), (17, 18), (18, 19), (19, 20),    # pinky
    (0, 17),                                   # palm edge
]
FINGERTIPS = (4, 8, 12, 16, 20)

# finger name -> (tip landmark, middle-joint landmark)
FINGER_JOINTS = {
    "Index": (8, 6),
    "Middle": (12, 10),
    "Ring": (16, 14),
    "Pinky": (20, 18),
}

# (index, middle, ring, pinky) up/down  ->  gesture name
GESTURE_TABLE = {
    (True, False, False, False): "ONE_FINGER",
    (True, True, False, False): "TWO_FINGERS",
    (False, False, False, False): "FIST",
    (True, True, True, True): "OPEN_PALM",
}


# --------------------------------------------------------------------------
# RECOGNITION LOGIC  (no camera / GUI here, so it is easy to test)
# --------------------------------------------------------------------------
def distance(p1, p2):
    """Straight-line distance between two (x, y) points."""
    return math.hypot(p1[0] - p2[0], p1[1] - p2[1])


def get_finger_states(points):
    """
    points: list of 21 (x, y) pixel tuples for one hand.
    Returns a tuple of 4 booleans (index, middle, ring, pinky): True = finger is up.
    A finger counts as "up" when its tip is farther from the wrist than its
    middle joint. This still works if the hand is tilted, unlike comparing y values.
    """
    wrist = points[0]
    states = []
    for tip_id, joint_id in FINGER_JOINTS.values():
        is_up = distance(points[tip_id], wrist) > distance(points[joint_id], wrist)
        states.append(is_up)
    return tuple(states)


def classify_gesture(finger_states):
    """Turn the 4 finger booleans into a gesture name ('NONE' if unknown)."""
    return GESTURE_TABLE.get(finger_states, "NONE")


class GestureStabilizer:
    """
    Camera detections flicker for a frame or two. This class only reports a
    gesture as 'stable' after it was seen STABLE_FRAMES frames in a row.
    """

    def __init__(self, needed_frames):
        self.needed_frames = needed_frames
        self.candidate = "NONE"
        self.count = 0
        self.stable = "NONE"

    def update(self, gesture):
        """Feed one frame's gesture; returns the current stable gesture."""
        if gesture == self.candidate:
            self.count += 1
        else:
            self.candidate = gesture
            self.count = 1
        if self.count >= self.needed_frames:
            self.stable = self.candidate
        return self.stable


# --------------------------------------------------------------------------
# ACTIONS  (what the gestures do to your computer)
# --------------------------------------------------------------------------
def scroll_up():
    pyautogui.scroll(SCROLL_AMOUNT)      # positive = wheel up


def scroll_down():
    pyautogui.scroll(-SCROLL_AMOUNT)     # negative = wheel down


def toggle_play_pause():
    pyautogui.press(PLAY_PAUSE_KEY)


# --------------------------------------------------------------------------
# SETUP HELPERS
# --------------------------------------------------------------------------
def ensure_model():
    """Download the hand model file (about 7 MB) the first time the program runs."""
    if os.path.exists(MODEL_PATH):
        return
    print("Downloading hand model (one time only)...")
    try:
        urllib.request.urlretrieve(MODEL_URL, MODEL_PATH)
    except Exception as error:
        print("Could not download the model:", error)
        print("Download it manually from:\n ", MODEL_URL)
        print("and save it next to this script as:", MODEL_PATH)
        sys.exit(1)


def open_camera():
    """Open the webcam; returns the capture object or None if it fails."""
    backend = cv2.CAP_DSHOW if os.name == "nt" else cv2.CAP_ANY   # DSHOW opens faster on Windows
    cap = cv2.VideoCapture(CAMERA_INDEX, backend)
    if not cap.isOpened():
        return None
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)
    return cap


def create_landmarker():
    """Create the MediaPipe hand detector (VIDEO mode = tracks hands across frames)."""
    options = vision.HandLandmarkerOptions(
        base_options=mp_python.BaseOptions(model_asset_path=MODEL_PATH),
        running_mode=vision.RunningMode.VIDEO,
        num_hands=1,
        min_hand_detection_confidence=0.6,
        min_hand_presence_confidence=0.6,
        min_tracking_confidence=0.6,
    )
    return vision.HandLandmarker.create_from_options(options)


def draw_hand(frame, points, finger_states):
    """Draw lines between landmarks, a dot on every landmark, and the finger states."""
    for a, b in HAND_CONNECTIONS:
        cv2.line(frame, points[a], points[b], (0, 255, 0), 2)           # green lines
    for i, point in enumerate(points):
        color = (0, 255, 255) if i in FINGERTIPS else (0, 0, 255)       # yellow tips, red joints
        cv2.circle(frame, point, 5, color, -1)
    text = "I:%d M:%d R:%d P:%d" % tuple(int(s) for s in finger_states)
    cv2.putText(frame, text, (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)


# --------------------------------------------------------------------------
# THE APP (Tkinter window)
# --------------------------------------------------------------------------
class GestureApp:
    def __init__(self, root, cap, landmarker):
        self.root = root
        self.cap = cap
        self.landmarker = landmarker

        self.stabilizer = GestureStabilizer(STABLE_FRAMES)
        self.previous_stable = "NONE"
        self.last_scroll_time = 0.0
        self.last_toggle_time = 0.0
        self.last_timestamp_ms = 0
        self.photo = None                      # keep a reference or Tkinter drops the image

        root.title("Gesture YouTube Controller")
        self.video_label = tk.Label(root)
        self.video_label.pack()

        self.control_var = tk.BooleanVar(value=False)
        tk.Checkbutton(
            root, text="ENABLE CONTROL (sends scroll / play-pause to your computer)",
            variable=self.control_var,
        ).pack(anchor="w", padx=8, pady=4)

        self.status_var = tk.StringVar(value="Starting...")
        tk.Label(root, textvariable=self.status_var, font=("Consolas", 11)).pack(anchor="w", padx=8)

        help_text = ("1 finger = scroll UP   |   2 fingers = scroll DOWN\n"
                     "Fist = play/pause     |   Open palm = rest (does nothing)")
        tk.Label(root, text=help_text, justify="left").pack(anchor="w", padx=8, pady=4)

        root.protocol("WM_DELETE_WINDOW", self.on_close)
        self.update_frame()

    # ---- one camera frame: read -> detect -> draw -> act -> show ----
    def update_frame(self):
        try:
            self.process_one_frame()
        except pyautogui.FailSafeException:
            self.control_var.set(False)
            self.status_var.set("FAILSAFE triggered - control turned OFF")
        except Exception as error:                      # keep the app alive on any error
            self.status_var.set("Error: %s" % error)
        self.root.after(10, self.update_frame)          # schedule the next frame

    def process_one_frame(self):
        ok, frame = self.cap.read()
        if not ok:
            self.status_var.set("Cannot read from camera")
            return

        frame = cv2.flip(frame, 1)                      # mirror view feels natural
        height, width = frame.shape[:2]
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)    # OpenCV = BGR, MediaPipe = RGB

        # MediaPipe needs a strictly increasing timestamp in milliseconds
        timestamp_ms = int(time.monotonic() * 1000)
        if timestamp_ms <= self.last_timestamp_ms:
            timestamp_ms = self.last_timestamp_ms + 1
        self.last_timestamp_ms = timestamp_ms

        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        result = self.landmarker.detect_for_video(mp_image, timestamp_ms)

        raw_gesture = "NONE"
        if result.hand_landmarks:
            landmarks = result.hand_landmarks[0]        # first (only) hand
            # landmarks are 0..1 fractions -> convert to pixel positions
            points = [(int(lm.x * width), int(lm.y * height)) for lm in landmarks]
            states = get_finger_states(points)
            raw_gesture = classify_gesture(states)
            draw_hand(frame, points, states)

        stable = self.stabilizer.update(raw_gesture)
        action_text = self.run_action(stable)
        self.previous_stable = stable

        self.status_var.set("Gesture: %-11s Control: %s  %s" % (
            stable, "ON " if self.control_var.get() else "OFF", action_text))
        self.show_frame(frame)

    def run_action(self, gesture):
        """Do the action for the stable gesture (only when control is enabled)."""
        if not self.control_var.get():
            return ""
        now = time.monotonic()

        if gesture in ("ONE_FINGER", "TWO_FINGERS"):
            if now - self.last_scroll_time >= SCROLL_INTERVAL:
                self.last_scroll_time = now
                if gesture == "ONE_FINGER":
                    scroll_up()
                    return "-> scroll up"
                scroll_down()
                return "-> scroll down"

        elif gesture == "FIST":
            just_started = self.previous_stable != "FIST"      # trigger once per fist
            if just_started and now - self.last_toggle_time >= TOGGLE_COOLDOWN:
                self.last_toggle_time = now
                toggle_play_pause()
                return "-> play/pause"
        return ""

    def show_frame(self, frame):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        self.photo = ImageTk.PhotoImage(Image.fromarray(rgb))
        self.video_label.configure(image=self.photo)

    def on_close(self):
        self.cap.release()
        self.landmarker.close()
        self.root.destroy()


def main():
    ensure_model()
    cap = open_camera()
    if cap is None:
        messagebox.showerror("Camera error",
                             "Could not open the camera.\nClose other apps using it "
                             "or change CAMERA_INDEX at the top of the file.")
        sys.exit(1)
    landmarker = create_landmarker()
    root = tk.Tk()
    GestureApp(root, cap, landmarker)
    root.mainloop()


if __name__ == "__main__":
    main()
