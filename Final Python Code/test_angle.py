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

x = [0.909, 0.8524, 0.8534, 0.8709, 0.9064, 0.9855, 1.2654, 1.3205, 1.4613, 0.3285, 0.2423, 0.4422, 0.1496, -0.9853, -0.0826]
print(f"lengthhhhhh: {len(x)}")



'''
this was after "window_name = "SignLens Camera Feed"" and before "cv.imshow(window_name, flipped_frame)"



            timestamp_ms = frame_num * 33

            hands = cam_vis.detect_hands(hand_landmarker, frame, timestamp_ms) #this is measured on the UNFLIPPED FRAME

            if FLIP_THE_FRAME_FOR_DISPLAY:
                flipped_frame = cam_vis.flip_frame(frame)
            else: 
                flipped_frame = frame

            height, width = flipped_frame.shape[:2] #getting the height and width of the frame through numpy tuple as cv attrib. (height, width, channel)

            right_hand_points = cam_vis.detect_right_hand(hands, RIGHT_HAND_LABEL, MIN_LABEL_SCORE)
            normalized_points = cam_vis.normalize_landmarks(right_hand_points, width, height)
            features = cam_vis.extract_features(normalized_points)

            
            #testing numbers:
            if frame_num % 30 == 0 and len(normalized_points) > 0: # print the right hand's numbers every second
                hand_size = cam_vis.compute_hand_size(right_hand_points, width, height)
                print(f"\n \n------- Right Hand Properties -------")
                print(f"Right Hand Size: {hand_size: .1f} px")
                print(f"Wrist: {normalized_points[0]}")
                print(f"Middle Knuckle: {normalized_points[9]}")
                print(f"Index Tip: {normalized_points[8]}")
                print(f"The Size Of The Normalized Hand: {cam_vis.compute_hand_size(normalized_points, 1, 1): .2f}") #must always be 1.000
            if frame_num % 30 == 0 and features: # print the right hand's features every second
                print(f"\n \n------- Right Hand Features ------- For Time: {timestamp_ms} -------")
                for k in range(len(features)):
                    print(f"{cam_vis.FEATURE_NAMES[k]}: {features[k]: .2f}")


            for i in range(len(hands)):
                points, label, score = hands[i]

                for x, y, z in points:
                    if FLIP_THE_FRAME_FOR_DISPLAY:
                        x = 1 - x #so that the points measured on the unflipped frame displays correctly now, x is from 0 to 1

                    center_coordinates = int(x * width), int(y * height)

                    # this cuz MediaPipe x, y, z are only calculated across single frame, so if x = 0.5, it's in the center of a
                    # frame in x, but we need its position in pixles so we multiply by the width.

                    point_circle = cv.circle(
                        flipped_frame,
                        center_coordinates,
                        5, # the center of the circle 5px
                        (72, 185, 255), # the color of the circle in BGR
                        -1 # the outline thikness so it's filled with not outline
                    )

                Hand_Data = cv.putText(
                    flipped_frame, 
                    (f"{label} Hand,  Confidence Score: {score: .2f}"), #new in python i think
                    (10, 30 + 30 * i), # the (10, 30 + 30 * i) is the anchor position in pixel, and is shifted by 30 * i so the two texts don't overlap
                    cv.FONT_HERSHEY_SIMPLEX,
                    0.8, #THE FONT SCALE
                    (0, 255, 255), #FONT COLOR IN BGR
                    2 #LINE THICKNESS IN PX
                    )

                

            
'''