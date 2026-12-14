#Camera vision-related functions
import cv2 as cv
import numpy as np
import os

os.environ["GLOG_minloglevel"] = "3" #hides MediaPipe's C++ log text (idk how)

import mediapipe as mp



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



############################################## MediaPipe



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