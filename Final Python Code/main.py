#Dear Al-Enaby People,
#Please when u add new function file, list it here and explain what functions it contains.
#Please when using new library, add it to requirements.txt file and explain what it is used for.


#cam_vision.py contains functions related to camera vision, such as opening the camera, reading frames, flipping frames, and releasing the camera.

import cv2 as cv
from cam_vision import open_camera, read_frame, flip_frame, release_camera
import numpy as np


cam_index = 0  #my laptop default camera index
cam = open_camera(cam_index)


if cam is False:
    print(f"SignLens Camera Could Not Be Opened \n \nPlease Check Your Camera Index: {cam_index} \n \nOr Check If Your Camera Is Being Used By Another Application")
    

else:
    print(f"SignLens Camera With Index: {cam_index} Is Opened Successfully \n \nPress 'q' To Exit The Camera Feed")

    while True:
        status, frame = read_frame(cam)
        if not status:
            print(f"SignLens Camera Could Not Read Frame (Lost Connection) \n \nPlease Check Your Camera Index: {cam_index} \n \nOr Check If Your Camera Is Being Used By Another Application")
            break

        else:
            flipped_frame = flip_frame(frame)
            window_name = "SignLens Camera Feed"
            cv.imshow(window_name, flipped_frame)

            if cv.waitKey(1) & 0xFF == ord('q'):
                print("Exiting SignLens Camera Feed")
                break

release_camera(cam)
cv.destroyAllWindows()

