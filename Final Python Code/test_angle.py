#test_angle.py (throwaway test, not part of the final project)
import cam_vision as cam_vis

print(round(cam_vis.compute_angle((1, 0, 0), (0, 0, 0), (0, 1, 0)), 1)) #expected 90.0
print(round(cam_vis.compute_angle((1, 0, 0), (0, 0, 0), (-1, 0, 0)), 1)) #expected 180.0
print(round(cam_vis.compute_angle((1, 0, 0), (0, 0, 0), (1, 1, 0)), 1)) #expected 45.0
print(round(cam_vis.compute_angle((1, 0, 0), (0, 0, 0), (0, 0, 0)), 1)) #expected 180.0 (two points are the same)
print(round(cam_vis.compute_distance((0, 0, 0), (1, 2, 2)), 1)) #expected 3.0


FINGER_CHAINS = {
                "Thumb" : (0, 1, 2, 3, 4),
                "Index" : (0, 5, 6, 7, 8),
                "Middle" : (0, 9, 10, 11, 12),
                "Ring": (0, 13, 14, 15, 16),
                "Pinky": (0, 17, 18, 19, 20)
                }



#Defining Finger Tips Points:
TIP_PAIRS = [(4, 8), #thumb-index
            (4, 12), #thumb-middle
            (4, 16), #thumb-ring
            (4, 20), #thumb-pinky
            (8, 12), #index-middle
            (12, 16), #middle-ring
            (16, 20) #ring-pinky
            ] #thumb tip with each fingertip, then each pair of neighbour fingertips (landmark indices)



#Defining Palm Lines:
PALM_LINES = [(0, 1),
            (0, 5),
            (5, 9),
            (9, 13),
            (13, 17),
            (0, 17)
            ]

ALL_HAND_LINES = list(PALM_LINES)
for chain in FINGER_CHAINS.values():
    for i in range(1, 4):
        ALL_HAND_LINES.append((chain[i], chain[i+1]))


print(ALL_HAND_LINES)