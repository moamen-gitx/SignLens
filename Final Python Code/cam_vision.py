#Camera vision-related functions
import cv2 as cv
import numpy as np
import time 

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
        time.sleep(0.1) #waits 0.1 seconds before trying again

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



def release_camera(cam): #releases the camera when done
    if cam is not False:
        cam.release()