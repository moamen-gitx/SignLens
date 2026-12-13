#Dear Al-Enaby People,
#Please when u add new function file, list it here and explain what functions it contains.
#Please when using new library, add it to requirements.txt file and explain what it is used for.


#cam_vision.py contains functions related to camera vision, such as opening the camera, reading frames, flipping frames, and releasing the camera.

import cv2 as cv
import cam_vision as cam_vis
import numpy as np


cam_index = 0  #my laptop default camera index
cam = cam_vis.open_camera(cam_index)
hand_landmarker_path = "hand_landmarker.task"


if cam is False:
    print(f"SignLens Camera Could Not Be Opened \n \nPlease Check Your Camera Index: {cam_index} \n \nOr Check If Your Camera Is Being Used By Another Application")
    

else:
    print(f"SignLens Camera With Index: {cam_index} Is Opened Successfully \n \nPress 'q' To Exit The Camera Feed")

    while True:
        status, frame = cam_vis.read_frame(cam)
        if not status:
            print(f"SignLens Camera Could Not Read Frame (Lost Connection) \n \nPlease Check Your Camera Index: {cam_index} \n \nOr Check If Your Camera Is Being Used By Another Application")
            break

        else:
            flipped_frame = cam_vis.flip_frame(frame)
            window_name = "SignLens Camera Feed"
            cv.imshow(window_name, flipped_frame)

            if cv.waitKey(1) & 0xFF == ord('q'):
                print("Exiting SignLens Camera Feed")
                break


file_exists, download_link = cam_vis.check_landmarker_file(hand_landmarker_path)
if not file_exists:
    print(f"SignLens Hand Landmarker File Was Not Found \n \nYou Can Download It From That Link: {download_link}")

if cam_vis.create_hand_landmarker(hand_landmarker_path) is False:
    print(f"SignLens Hand Landmarker File Could Not Be Created \n \nPlease Check If The File Exists In The Current Directory: {hand_landmarker_path} \n \nOr Check If The File Is Corrupted")

cam_vis.release_camera(cam)
cv.destroyAllWindows()