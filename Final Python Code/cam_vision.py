#Camera vision-related functions
import cv2 as cv
import numpy as np
import mediapipe as mp
import os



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



def check_landmarker_file(hand_landmarker_path): #checks whether or not the hand_landmarker.task file exists in the current directory, if not it downloads it from the mediapipe github repo
    download_link = "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task"

    if not os.path.isfile(hand_landmarker_path):
        return False, download_link
    return True, ''



def create_hand_landmarker(hand_landmarker_path):
    base_options = mp.tasks.BaseOptions(
        #BaseOptions is a class that contains the general settings for MediaPipe's AI model, such as the model file path, 
        #the number of threads to use, and the delegate to use for acceleration.
        #it takes the data stored in it (hand_landmarker_path) and stores it in the base_options object
        model_asset_path = hand_landmarker_path
        )


# generally, a class is a blueprint that could be used to create objects that have certain values (attributes) and functions (methods).
# while an object is an instance of that class that has its own attributes and methods given from the class blueprint.


    landmarker_options = mp.tasks.vision.HandLandmarkerOptions(
        base_options = base_options,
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
        hand_landmarker = mp.tasks.vision.HandLandmarker.create_from_options(landmarker_options)
        return hand_landmarker  #it's a class object that can be used to detect hands in the video feed using the handlandmarker options 
    except Exception:
        return False