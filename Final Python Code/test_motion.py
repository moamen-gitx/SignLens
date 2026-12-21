import motion as mot

FEATURE_COUNT = 15


def fake_history(wrist_positions, sizes=None, gaps=None):
    """Build a history from a list of (x, y) wrist positions in the 0-1 frame."""
    history = mot.new_motion_history()
    for i in range(len(wrist_positions)):
        x, y = wrist_positions[i]
        size = sizes[i] if sizes else 100.0
        features = [0.0] * FEATURE_COUNT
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

# the thumb-middle gap closing, like NO_OPEN (1.3) turning into NO_CLOSED (0.45)
closing = mot.compute_motion_features(fake_history([(0.5, 0.5)] * 10, gaps=[1.3 - 0.1 * i for i in range(10)]))
assert closing["gap_change"] > 0.8

# the history is cleared when the hand disappears
history = fake_history([(0.5, 0.5)] * 10)
mot.update_motion_history(history, [], False, [], 640, 480)
assert len(history) == 0

print("motion tests passed")
