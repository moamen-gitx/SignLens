"""Motion functions: keep a short history of the hand and turn it into numbers.

compute_motion_features returns the dictionary that recognition.decide_sign reads:
{"dx", "dy", "dz", "reversals", "gap_change"}.
All distances are measured in hand sizes, so they do not depend on how far the
hand is from the camera.
"""
from collections import deque

HISTORY_LENGTH = 30      # about one second of frames
MIN_FRAMES = 5           # with fewer frames than this, motion is reported as zero
NOISE_STEP = 0.03        # a change smaller than this between two frames is shaking, not motion
GAP_FEATURE_INDEX = 6    # "Thumb Middle Gap" in cam_vision.FEATURE_NAMES. In the recorded
                         # dataset it is about 1.3 for NO_OPEN and 0.45 for NO_CLOSED, while
                         # "Thumb Index Gap" stays near 0.95 in both, so index 6 is the one that moves.

EMPTY_MOTION = {"dx": 0.0, "dy": 0.0, "dz": 0.0, "reversals": 0, "gap_change": 0.0}


def new_motion_history():
    return deque(maxlen=HISTORY_LENGTH)


def update_motion_history(history, right_hand_points, hand_size, features, width, height):
    """Add one small dictionary for this frame. The history is cleared
    when the hand disappears, so old motion never mixes with new motion."""
    if not right_hand_points or not hand_size or not features:
        history.clear()
        return

    wrist = right_hand_points[0]
    history.append({
        "x": wrist[0] * width / hand_size,
        "y": wrist[1] * height / hand_size,
        "size": hand_size,  # a bigger hand on screen means it moved toward the camera
        "gap": features[GAP_FEATURE_INDEX],
    })


def count_reversals(values):
    """Count how many times the direction of a list of numbers flips."""
    reversals = 0
    direction = 0
    for i in range(1, len(values)):
        step = values[i] - values[i - 1]
        if abs(step) < NOISE_STEP:
            continue
        new_direction = 1 if step > 0 else -1
        if direction != 0 and new_direction != direction:
            reversals += 1
        direction = new_direction
    return reversals


def compute_motion_features(history):
    """Turn the history into the numbers decide_sign needs."""
    if len(history) < MIN_FRAMES:
        return dict(EMPTY_MOTION)

    xs = []
    ys = []
    sizes = []
    gaps = []
    for entry in history:
        xs.append(entry["x"])
        ys.append(entry["y"])
        sizes.append(entry["size"])
        gaps.append(entry["gap"])

    average_size = sum(sizes) / len(sizes)
    return {
        "dx": max(xs) - min(xs),                      # side to side range (waving)
        "dy": ys[-1] - ys[0],                         # positive = moved down
        "dz": (sizes[-1] - sizes[0]) / average_size,  # positive = moved toward the camera
        "reversals": count_reversals(ys),             # up and down changes (nodding)
        "gap_change": max(gaps) - min(gaps),          # how much the thumb-middle gap changed
    }
