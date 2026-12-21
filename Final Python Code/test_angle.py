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

x = [[0.9247, 0.8642, 0.8545, 0.8591, 0.8864, 0.8086, 1.1713, 1.2821, 1.525, 0.4308, 0.2421, 0.5086, -0.0068, -0.9984, -0.056], [0.9213, 0.8633, 0.8555, 0.8602, 0.8876, 0.7691, 1.1288, 1.2519, 1.5018, 0.4219, 0.2514, 0.5076, 0.0003, -0.9979, -0.0642], [0.9162, 0.859, 0.8524, 0.8584, 0.8844, 0.7786, 1.1285, 1.2528, 1.5064, 0.409, 0.2614, 0.5133, 0.0256, -0.996, -0.0858], [0.9236, 0.8713, 0.8632, 0.8623, 0.8876, 0.7819, 1.1316, 1.2793, 1.5286, 0.4126, 0.2664, 0.517, 0.0381, -0.998, -0.0512], [0.9221, 0.8639, 0.8603, 0.8631, 0.8895, 0.8047, 1.1137, 1.2712, 1.5106, 0.3706, 0.2896, 0.5077, 0.0652, -0.9958, -0.0645], [0.9157, 0.8554, 0.8536, 0.86, 0.8894, 0.83, 1.1431, 1.2912, 1.5304, 0.378, 0.2776, 0.5136, 0.0722, -0.994, -0.0823], [0.923, 0.8713, 0.8647, 0.8692, 0.8993, 0.8275, 1.1548, 1.2876, 1.5232, 0.3811, 0.2533, 0.5102, 0.0657, -0.997, -0.0404], [0.9265, 0.8759, 0.8682, 0.8715, 0.9032, 0.8083, 1.1287, 1.2643, 1.482, 0.3728, 0.2578, 0.4986, 0.0799, -0.9966, -0.0219], [0.9255, 0.8765, 0.8687, 0.8713, 0.9021, 0.805, 1.1268, 1.26, 1.4842, 0.372, 0.2579, 0.492, 0.0919, -0.9956, -0.0199], [0.9264, 0.8766, 0.869, 0.8713, 0.9002, 0.8073, 1.1236, 1.257, 1.5193, 0.3661, 0.2746, 0.5192, 0.0838, -0.9961, -0.0273], [0.9246, 0.8726, 0.8682, 0.8742, 0.9055, 0.8409, 1.1637, 1.2887, 1.5478, 0.3829, 0.2654, 0.519, 0.0744, -0.9966, -0.0349], [0.9209, 0.8742, 0.8682, 0.8757, 0.9084, 0.8841, 1.2451, 1.353, 1.6045, 0.416, 0.2579, 0.5068, 0.1101, -0.9933, -0.0346], [0.9224, 0.8769, 0.8679, 0.8733, 0.9043, 0.8891, 1.2482, 1.352, 1.6119, 0.4138, 0.2566, 0.5225, 0.1336, -0.9904, -0.036], [0.9256, 0.8754, 0.8677, 0.8738, 0.9057, 0.9254, 1.2759, 1.4125, 1.6134, 0.4211, 0.2793, 0.475, 0.14, -0.9891, -0.0451], [0.9238, 0.8735, 0.8652, 0.8714, 0.9029, 0.9225, 1.2679, 1.4202, 1.6146, 0.398, 0.3028, 0.4729, 0.139, -0.9888, -0.0541], [0.9247, 0.8726, 0.8686, 0.8763, 0.9103, 0.9122, 1.2454, 1.3834, 1.581, 0.4176, 0.2724, 0.4896, 0.127, -0.9908, -0.046], [0.932, 0.8744, 0.8687, 0.8725, 0.9017, 0.8737, 1.1868, 1.3172, 1.5189, 0.3915, 0.2676, 0.4862, 0.103, -0.9936, -0.0467], [0.9289, 0.8717, 0.865, 0.8717, 0.9037, 0.8935, 1.239, 1.3614, 1.5651, 0.4175, 0.2776, 0.508, 0.0959, -0.9943, -0.0468], [0.9285, 0.8723, 0.8665, 0.8709, 0.9024, 0.8919, 1.2266, 1.3635, 1.5671, 0.4069, 0.2879, 0.5069, 0.1101, -0.9927, -0.0502], [0.9233, 0.8696, 0.864, 0.8736, 0.9069, 0.9194, 1.2545, 1.353, 1.5651, 0.396, 0.2611, 0.5076, 0.1344, -0.9898, -0.0474], [0.9181, 0.8745, 0.874, 0.8867, 0.9185, 0.9305, 1.2395, 1.312, 1.5089, 0.3606, 0.2645, 0.4696, 0.1797, -0.9832, -0.0308], [0.9179, 0.8642, 0.8581, 0.8647, 0.8919, 0.8914, 1.2226, 1.3443, 1.5664, 0.3936, 0.2697, 0.5166, 0.1618, -0.983, -0.0867], [0.9414, 0.874, 0.8581, 0.8568, 0.8838, 0.8531, 1.1293, 1.2316, 1.3741, 0.3303, 0.238, 0.4839, 0.05, -0.9971, -0.0579], [0.9415, 0.8713, 0.8528, 0.8518, 0.8789, 0.8543, 1.1469, 1.2273, 1.3414, 0.3468, 0.2218, 0.4625, 0.0417, -0.9973, -0.0597], [0.9434, 0.8705, 0.85, 0.8495, 0.8775, 0.8409, 1.1348, 1.2088, 1.3096, 0.3428, 0.2242, 0.4619, 0.028, -0.9976, -0.0639], [0.943, 0.8682, 0.8486, 0.8483, 0.876, 0.8376, 1.1184, 1.1937, 1.2807, 0.3359, 0.2136, 0.4542, 0.0194, -0.9975, -0.0676], [0.9323, 0.8778, 0.8648, 0.8648, 0.894, 0.8295, 1.1192, 1.2224, 1.4156, 0.3395, 0.2299, 0.4896, 0.1211, -0.992, -0.0355], [0.9299, 0.8727, 0.8651, 0.8723, 0.9047, 0.916, 1.2492, 1.3533, 1.5369, 0.3866, 0.2767, 0.4802, 0.1224, -0.9912, -0.0509], [0.9216, 0.8666, 0.8635, 0.8754, 0.9101, 0.9518, 1.2502, 1.3428, 1.5178, 0.3411, 0.2713, 0.4716, 0.1331, -0.9894, -0.0574], [0.909, 0.8524, 0.8534, 0.8709, 0.9064, 0.9855, 1.2654, 1.3205, 1.4613, 0.3285, 0.2423, 0.4422, 0.1496, -0.9853, -0.0826]]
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