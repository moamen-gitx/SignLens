import os
import tempfile

import dataset as dtst
import motion as mot

# ---------------------------------------------------------------- dataset
data = dtst.new_dataset()
assert set(data.keys()) == set(dtst.SHAPE_LABELS)

vector = [0.1] * dtst.FEATURE_COUNT
assert dtst.add_sample(data, "FIST", vector)[0] is True
assert len(data["FIST"]) == 1
assert dtst.add_sample(data, "FIST", [0.1])[0] is False       # wrong length
assert dtst.add_sample(data, "BANANA", vector)[0] is False    # unknown shape

path = os.path.join(tempfile.gettempdir(), "test_sign_dataset.json")
assert dtst.save_dataset(data, path) is True
loaded, message = dtst.load_dataset(path)
assert loaded["FIST"] == [vector]

with open(path, "w") as file:       # corrupt file must not crash
    file.write("{not json")
loaded, message = dtst.load_dataset(path)
assert loaded["FIST"] == []

os.remove(path)
loaded, message = dtst.load_dataset(path)   # missing file must not crash
assert loaded["FIST"] == []

report = dtst.validate_dataset(data, 50)
assert report["counts"]["FIST"] == 1
assert len(report["warnings"]) == len(dtst.SHAPE_LABELS)

# ---------------------------------------------------------------- motion
def fake_history(wrist_positions, sizes=None, gaps=None):
    """Build a history from a list of (x, y) wrist positions in the 0-1 frame."""
    history = mot.new_motion_history()
    for i in range(len(wrist_positions)):
        x, y = wrist_positions[i]
        size = sizes[i] if sizes else 100.0
        features = [0.0] * dtst.FEATURE_COUNT
        if gaps:
            features[mot.GAP_FEATURE_INDEX] = gaps[i]
        mot.update_motion_history(history, [(x, y, 0.0)], size, features, 640, 480)
    return history


# too few frames: no motion
assert mot.compute_motion_features(fake_history([(0.5, 0.5)] * 3)) == mot.EMPTY_MOTION

# a still hand
still = mot.compute_motion_features(fake_history([(0.5, 0.5)] * 20))
assert still["dx"] == 0 and still["dy"] == 0 and still["reversals"] == 0

# waving: x goes left and right
wave = mot.compute_motion_features(fake_history([(0.3, 0.5), (0.7, 0.5)] * 10))
assert wave["dx"] > 0.4

# nodding: y goes up and down
nod = mot.compute_motion_features(fake_history([(0.5, 0.4), (0.5, 0.5)] * 10))
assert nod["reversals"] >= 2

# moving down and toward the camera
down = mot.compute_motion_features(
    fake_history([(0.5, 0.3 + 0.02 * i) for i in range(20)], sizes=[100.0 + 3 * i for i in range(20)]))
assert down["dy"] > 0 and down["dz"] > 0

# thumb-index gap changing
gap = mot.compute_motion_features(fake_history([(0.5, 0.5)] * 10, gaps=[0.9 - 0.08 * i for i in range(10)]))
assert gap["gap_change"] > 0.5

# the history is cleared when the hand disappears
history = fake_history([(0.5, 0.5)] * 10)
mot.update_motion_history(history, [], False, [], 640, 480)
assert len(history) == 0

# stable_word
assert mot.stable_word(["HELLO", "HELLO", "NONE", "HELLO", "YES"], 3) == "HELLO"
assert mot.stable_word(["HELLO", "YES", "NONE", "NO", "YES"], 3) == "NONE"
assert mot.stable_word([], 3) == "NONE"

print("dataset and motion tests passed")
