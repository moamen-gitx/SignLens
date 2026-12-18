#Camera vision-related functions
import cv2 as cv
import numpy as np
import os

os.environ["GLOG_minloglevel"] = "3" #hides MediaPipe's C++ log text (idk how)

import mediapipe as mp
import math



try:
    cv.utils.logging.setLogLevel(cv.utils.logging.LOG_LEVEL_ERROR) #IDK what this does but it removes the error code printed by cv2 so the program is user-friendly
except AttributeError:
    pass



def open_camera(cam_index): #uses the camera index to open the camera
    cam = cv.VideoCapture(cam_index)
    if not cam.isOpened():
        cam.release()
        return False

    for i in range(5): #tries to read 5 frames to ensure the camera is working
        ret, test_frame = cam.read()
        if ret and test_frame is not None:
            return cam
        

    cam.release()
    return False



def read_frame(cam): #gets a frame from the open_camera function and reads it
    if cam is False:
        return False, None
    else: 
        ret, frame = cam.read()
        return ret, frame



def flip_frame(frame): #flips the frame horizontally
    return cv.flip(frame, 1) #1 for the horizontal flip



def release_camera(cam): #releases the camera when done, else returns False not error
    if cam is not False:
        cam.release()
    return False



##############################################
############################################## MediaPipe
##############################################


MAX_TOTAL_BEND = 270.0 #عملتها عنا عشان كل شوية انزل اعدلها

#Defining Hand Landmarks and Indexes:
WRIST = 0 ; THUMB_CMC = 1 ; THUMB_MCP = 2 ; THUMB_IP = 3 ; THUMB_TIP = 4 ; INDEX_FINGER_MCP = 5
INDEX_FINGER_PIP = 6 ; INDEX_FINGER_DIP = 7 ; INDEX_FINGER_TIP = 8 ; MIDDLE_FINGER_MCP = 9
MIDDLE_FINGER_PIP = 10 ; MIDDLE_FINGER_DIP = 11 ; MIDDLE_FINGER_TIP = 12 ; RING_FINGER_MCP = 13
RING_FINGER_PIP = 14 ; RING_FINGER_DIP = 15 ; RING_FINGER_TIP = 16 ; PINKY_MCP = 17
PINKY_PIP = 18 ; PINKY_DIP = 19 ; PINKY_TIP = 20
#https://developers.google.com/static/edge/mediapipe/images/solutions/diagrams/hand_landmarks.svg



#Defining Finger Chain pints:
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
            (0, 17),
            (0, 9),
            (0, 13)
            ]


ALL_HAND_LINES = list(PALM_LINES)
for chain in FINGER_CHAINS.values():
    for i in range(1, 4):
        ALL_HAND_LINES.append((chain[i], chain[i+1]))
#(0, 1), (0, 5), (5, 9), (9, 13), (13, (5, 6), (6, 7), (7, 8), (9, 10), (10, 1 16), (17, 18), (18, 19), (19, 20)



FEATURE_NAMES = [ #the names of the features in the EXACT order extract_features returns them
                "Thumb Curl",
                "Index Curl",
                "Middle Curl",
                "Ring Curl",
                "Pinky Curl",
                "Thumb Index Gap",
                "Thumb Middle Gap",
                "Thumb Ring Gap",
                "Thumb Pinky Gap",
                "Index Middle Gap",
                "Middle Ring Gap",
                "Ring Pinky Gap",
                "Palm Dir-x",
                "Palm Dir-y",
                "Palm Dir-z",
                ]






def check_landmarker_file(hand_landmarker_path): #checks whether or not the hand_landmarker.task file exists in the current directory, if not it sends the download link 
    download_link = "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task"

    if not os.path.isfile(hand_landmarker_path):
        return False, download_link
    return True, ''



def create_hand_landmarker(hand_landmarker_path):
    model_base_options = mp.tasks.BaseOptions(
        #BaseOptions is a class that contains the general settings for MediaPipe's AI model, such as the model file path, 
        #the number of threads to use, and the delegate to use for acceleration.
        #it takes the data stored in it (hand_landmarker_path) and stores it in the model_base_options object
        model_asset_path = hand_landmarker_path
        )


# generally, a class is a blueprint that could be used to create objects that have certain values (attributes) and functions (methods).
# while an object is an instance of that class that has its own attributes and methods given from the class blueprint.


    hand_landmarker_options = mp.tasks.vision.HandLandmarkerOptions(
        base_options = model_base_options,
        running_mode = mp.tasks.vision.RunningMode.VIDEO,
        # I searched and found that mp.tasks.vision.RunningMode.VIDEO is better than the
        # mp.tasks.vision.RunningMode.LIVE_STREAM as it proccesses every video frame and returns the hand landmarks for each frame, 
        # while the LIVE_STREAM mode could always drop or skip frames if the processing is too slow to keep the stream running,
        # which could lead to missing hand landmarks in some frames.
        num_hands = 2,
        min_hand_detection_confidence = 0.7,
        min_hand_presence_confidence = 0.7,
        min_tracking_confidence = 0.7,
    )

    try:
        hand_landmarker = mp.tasks.vision.HandLandmarker.create_from_options(hand_landmarker_options)
        return hand_landmarker  #it's a class object that can be used to detect hands in the video feed using the handlandmarker options 
    except Exception:
        return False



def detect_hands(hand_landmarker, frame, timestamp_ms):
    if not hand_landmarker:
        return []

    RGB_frame = cv.cvtColor(frame, cv.COLOR_BGR2RGB) #simply converts from BGR to RGB

    #Mediapipe for some RANDOM UNREASONABLE REASON doesn't use NumPy arrays and needs certain image object format

    MP_frame = mp.Image(image_format = mp.ImageFormat.SRGB, data = RGB_frame) #the mp.ImageFormate.SRGB is the type of the NumPy array standard 8-bit Red-Green-Blue format.

    Model_Detection_Result = hand_landmarker.detect_for_video(MP_frame, timestamp_ms)
    # this is an object holding two lists, the first (result.hand.landmarks) one has three nested lists:
    # 1st: holds an entry for every detected hand (0, 1, or 2)
    # 2nd: holds 21 landmarks points for the hand points
    # 3rd: holds the x, y, and z coordinates of each landmark point

    #the second list (result.handedness) also contain three nested lists:
    #1st: holds an entry for every detected hand, same
    #2nd: holds entries of the detected hands sorted by confidence score, so L[i][0] give the highest confi. score
    #3rd: holds two attributes of .category_name (which is Left or Right strings) and the confidence score .score

    hands = []

    for hand in range (len(Model_Detection_Result.hand_landmarks)): #loops through each detected hand from 0 to 2
        points_tuples = []
        for point in Model_Detection_Result.hand_landmarks[hand]:
            points_tuples.append((point.x, point.y, point.z)) #a tuple containing the coordinates, i used point.x not point[0] as it's attributes (named labels)

        label = Model_Detection_Result.handedness[hand][0].category_name
        score = float(Model_Detection_Result.handedness[hand][0].score)

        hands.append((points_tuples, label, score))

    return hands



# tell now, the prgram reads hands, but can't decide a hand to read the signs from, which forces us to choose a single
# hand that will preform the signs and the program will read from it.


def detect_right_hand(hands, right_hand_label, min_label_score):
    best_points_tuple = []
    best_score = 0.0

    for points, label, score in hands:
        if label == right_hand_label and score >= min_label_score and float(score) > float(best_score):
            best_score = score
            best_points_tuple = points

    
    return best_points_tuple



def compute_hand_size(points, width, height):
    if len(points) <= MIDDLE_FINGER_MCP: #9
        return False

    wrist_x, wrist_y, wrist_z = points[WRIST]
    middleMCP_x, middleMCP_y, middleMCP_z = points[MIDDLE_FINGER_MCP]

    dx = (middleMCP_x - wrist_x) * width
    dy = (middleMCP_y - wrist_y)* height
    dz = (middleMCP_z - wrist_z) * width  #Mediapipe for some reason calculates depth by width

    hand_size = math.sqrt(dx**2 + dy**2 + dz**2)

    return hand_size



# for a classtifer to work correctly, points coordinates should be the same wherever the hand is in reallife,
# as showing the camera an opened hand at the top left will always show differente coordinates from the same 
# opened hand in the bottom right, which won't allow the classtifer to compute the distances from the wrist
# easily, so we need to make the wrist points as the orign.


def normalize_landmarks(points, width, height): 
    #here we should translate the origin into the wrist points tuple and scale the whole camera to the hand size computed.
    
    hand_size = compute_hand_size(points, width, height)

    if not hand_size:
        return []   #so it won't crash when divid by zero


    wrist_x, wrist_y, wrist_z = points[WRIST]

    normalized_points = []

    for x, y, z, in points:
        normalized_x = ((x - wrist_x) * width) / hand_size
        normalized_y = ((y - wrist_y) * height) / hand_size
        normalized_z = ((z - wrist_z) * width) / hand_size

        normalized_points.append((normalized_x, normalized_y, normalized_z))

    return normalized_points



def compute_distance(a, b):
    distance = math.sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2 + (a[2] - b[2])**2)
    return distance



def compute_angle(a, b, c):

    vec_ba = [(a[0] - b[0]), (a[1] - b[1]), (a[2] - b[2])]
    vec_bc = [(c[0] - b[0]), (c[1] - b[1]), (c[2] - b[2])]

    length_ba = compute_distance(a, b)
    length_bc = compute_distance(c, b)

    if length_ba == 0 or length_bc == 0:
        angle = 180.0
        return angle

    cos_angle = ((a[0] - b[0]) * (c[0] - b[0]) + (a[1] - b[1]) * (c[1] - b[1]) + (a[2] - b[2]) * (c[2] - b[2])) / (length_bc * length_ba)
    cos_angle = max(-1.0, min(1.0, cos_angle))
    # so the cosine is not above 1 or below -1

    angle = math.degrees(math.acos(cos_angle))

    return angle



def compute_finger_curl(points, finger_name):

    if finger_name not in FINGER_CHAINS or len(points) != 21:
        return 0.0

    chain = FINGER_CHAINS[finger_name] # = (0, 1, 2, 3, 4)
    total_bend = 0.0

    for joint in range(1, 4): #it loops 3 times as each finger_chain contains 3 joints
        angle = compute_angle(points[chain[joint - 1]], points[chain[joint]], points[chain[joint + 1]])
        # chain[joint] calls the number of the joint in the finger chain, which when used inside points[] gives its coordinates

        total_bend += (180.0 - angle)

    bend_score = total_bend / MAX_TOTAL_BEND #MAXUMUM POSSIBLE BEND
    bend_score = max(0.0, min(1.0, bend_score))

    return bend_score



def extract_features(points): #turns the 21 NORMALIZED points into the list of numbers the recognizer uses (same order as FEATURE_NAMES), returns an empty list if the points are invalid
    if len(points) != 21:
        return []

    features = []

    for finger_name in FINGER_CHAINS: #5 curl values (a dictionary loop gives its keys in the order they were written)
        features.append(compute_finger_curl(points, finger_name))

    for first_tip, second_tip in TIP_PAIRS: #7 fingertip distances
        features.append(compute_distance(points[first_tip], points[second_tip]))

    palm_x, palm_y, palm_z = points[MIDDLE_FINGER_MCP] #after normalization this point is the wrist->middle knuckle vector with length 1, so it is the direction the hand points
    features.append(palm_x)
    features.append(palm_y)
    features.append(palm_z)

    return features


def landmarks_to_pixels(joint_points, width, height, is_flipped):
    #this is because the landmarks points are coordinates relative to the wrist point, not showing its read coordinates on the frame,
    #and to draw lines or points we need frame coordinates.
    x, y = joint_points[0], joint_points[1]

    if is_flipped:
            x = 1 - x

    px = int(x * width)
    py = int(y * height)

    return px, py



def draw_hand_sekelton(frame, points, label_text, is_flipped, active):
    if len(points) != 21:
        return frame

    height, width = frame.shape[:2]

    if active:
        LINES_COLOR = (180, 130, 70)   # in BGR
        DOTS_COLOR = (255, 200, 110)
        LABEL_COLOR = (255, 215, 145)
    else:
        LINES_COLOR = (85, 85, 85)
        DOTS_COLOR = (130, 130, 130)
        LABEL_COLOR = (165, 165, 165)


    for first_pt, second_pt in ALL_HAND_LINES:
        point_start = landmarks_to_pixels(points[first_pt], width, height, is_flipped)
        point_end = landmarks_to_pixels(points[second_pt], width, height, is_flipped)

        cv.line(frame, point_start, point_end, LINES_COLOR, 2)

    for dot in points:
        center_coordinates = landmarks_to_pixels(dot, width, height, is_flipped)
        cv.circle(frame, center_coordinates, 5, DOTS_COLOR, -1)


    wrist_x, wrist_y = landmarks_to_pixels(points[WRIST], width, height, is_flipped)
    label_x, label_y = (wrist_x - 40), (wrist_y + 35)
    cv.putText(frame, label_text, (label_x, label_y), cv.FONT_HERSHEY_SIMPLEX, 0.7, LABEL_COLOR, 2)


    return frame



#i realized that the camera footage will be used in multiple senarios, for example in translating and also in recording new sign,
# so i need the processed frame found in SignLens.py to be a function to be able to use in in multiple windows.


def process_all_frame(frame, Video_State):
    timestamp_ms = Video_State["frame_num"] * 33
    Video_State["frame_num"] += 1
    hands = detect_hands(Video_State["hand_landmarker"], frame, timestamp_ms)

    if Video_State["flip_frame_for_display"]:
        flipped_frame = flip_frame(frame)
    else:
        flipped_frame = frame


    height, width = frame.shape[:2]


    right_hand_points = detect_right_hand(hands, Video_State["right_hand_label"], Video_State["min_label_score"])
    right_hand_size = compute_hand_size(right_hand_points, width, height)
    normalized_points = normalize_landmarks(right_hand_points, width, height)
    features = extract_features(normalized_points)


    for i in range(len(hands)):
        points, label, score = hands[i]
        active = True

        if points is right_hand_points:
            label_text = f"{label} Hand, ({score: .2f})"
        
        else: 
            label_text = f"{label} Hand (Ignored)"
            active = False

        draw_hand_sekelton(flipped_frame, points, label_text, Video_State["flip_frame_for_display"], active)

    
    processed_frame = {
        "flipped_frame": flipped_frame,
        "hands": hands,
        "right_hand_points": right_hand_points,
        "right_hand_size": right_hand_size,
        "normalized_points": normalized_points,
        "hand_features": features
    }

    return processed_frame
    
