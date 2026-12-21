#motion.py contains the functions that track how the right hand moves during the last second, they separate the signs that have the same hand shape (HELLO and THANK U)

import cam_vision as cam_vis


THUMB_INDEX_GAP = cam_vis.FEATURE_NAMES.index("Thumb Index Gap") #where the gap between the thumb and the index finger is in the features list
THUMB_MIDDLE_GAP = cam_vis.FEATURE_NAMES.index("Thumb Middle Gap")
MIN_HISTORY = 10 #the motion is measured only after this many frames, before that the hand is treated as still
REVERSAL_MIN_MOVE = 0.1 #a direction change only counts if the hand moved at least this much (in hand sizes), so small shaking is ignored



def update_motion_history(history, right_hand_points, hand_features, hand_size, width, height, max_len):
    if not right_hand_points or not hand_features or not hand_size: #no right hand in the frame, so the old motion is forgotten
        return []

    knuckle_x, knuckle_y, knuckle_z = right_hand_points[cam_vis.MIDDLE_FINGER_MCP] #the middle knuckle moves with the wrist and also when the fist nods
    gap = (hand_features[THUMB_INDEX_GAP] + hand_features[THUMB_MIDDLE_GAP]) / 2

    history.append((knuckle_x * width, knuckle_y * height, hand_size, gap)) #position in pixels, hand size in pixels, thumb gap
    if len(history) > max_len:
        history.pop(0)
    return history



def count_reversals(values, min_move):
    reversals = 0
    direction = 0 #1 = the values are going up, -1 = going down, 0 = not moving yet
    extreme = values[0] #the highest (or lowest) value reached in the current direction

    for value in values[1:]:
        if direction == 0:
            if abs(value - extreme) >= min_move:
                direction = 1 if value > extreme else -1
                extreme = value
        elif direction == 1:
            if value > extreme:
                extreme = value
            elif extreme - value >= min_move:
                reversals += 1
                direction = -1
                extreme = value
        else:
            if value < extreme:
                extreme = value
            elif value - extreme >= min_move:
                reversals += 1
                direction = 1
                extreme = value

    return reversals



def compute_motion_features(history): #all the distances are divided by the hand size at the start, so the numbers do not depend on how far the hand is from the camera
    motion = {"dx": 0.0, "dy": 0.0, "dz": 0.0, "reversals": 0, "gap_change": 0.0}

    if len(history) < MIN_HISTORY:
        return motion

    first_size = history[0][2]
    xs = [item[0] / first_size for item in history]
    ys = [item[1] / first_size for item in history]
    gaps = [item[3] for item in history]

    motion["dx"] = max(xs) - min(xs) #how far the hand moved sideways
    motion["dy"] = ys[-1] - ys[0] #positive = the hand moved down
    motion["dz"] = (history[-1][2] - first_size) / first_size #positive = the hand got bigger = it moved toward the camera
    motion["reversals"] = count_reversals(ys, REVERSAL_MIN_MOVE) #how many times the hand changed its up/down direction (nodding)
    motion["gap_change"] = max(gaps) - min(gaps) #how much the thumb gap opened and closed

    return motion