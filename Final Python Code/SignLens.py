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

FLIP_THE_FRAME_FOR_DISPLAY = True
RIGHT_HAND_LABEL = "Right"
MIN_LABEL_SCORE = 0.7

file_exists, download_link = cam_vis.check_landmarker_file(hand_landmarker_path)
hand_landmarker = cam_vis.create_hand_landmarker(hand_landmarker_path)


#the process_all_frame function must be able to change the values here, so relying only on global variables like strings and integers
#will not work the function, and can't be updated. so i used a dict so it can be updated here too by the function.

Video_State = {
    "hand_landmarker": hand_landmarker,
    "right_hand_label": RIGHT_HAND_LABEL,
    "min_label_score": MIN_LABEL_SCORE,
    "flip_frame_for_display": FLIP_THE_FRAME_FOR_DISPLAY,
    "frame_num": 0
}



if cam is False:
    print(f"SignLens Camera Could Not Be Opened \n \nPlease Check Your Camera Index: {cam_index} \n \nOr Check If Your Camera Is Being Used By Another Application")

elif hand_landmarker is False:
    if not file_exists:
        print(f"SignLens Hand Landmarker File Was Not Found \n \nYou Can Download It From That Link: {download_link} \n \nThen Put It In The Current Directory: {hand_landmarker_path}")
    else:
        print(f"SignLens Hand Landmarker Could Not Be Loaded \n \nThe File Exists But It May Be Corrupted: {hand_landmarker_path}")
    cam_vis.release_camera(cam) #the camera was already opened, so it should be closed    

else:
    print(f"SignLens Camera With Index: {cam_index} Was Opened Successfully \n \nPress 'q' To Exit The Camera Feed")

    while True:
        status, frame = cam_vis.read_frame(cam)

        
        if not status:
            print(f"SignLens Camera Could Not Read Frame (Lost Connection) \n \nPlease Check Your Camera Index: {cam_index} \n \nOr Check If Your Camera Is Being Used By Another Application")
            break

            
        else:
            window_name = "SignLens Camera Feed"

            processed_frame = cam_vis.process_all_frame(frame, Video_State)
            hand_features = processed_frame["hand_features"]
            normalized_points = processed_frame["normalized_points"]


            if Video_State["frame_num"] % 30 == 0 and hand_features: # print the right hand's data every second
                print("------- Right Hand Properties -------")
                print(f"Right Hand Size: {processed_frame['right_hand_size']: .1f} px")
                print(f"Wrist: {normalized_points[0]}")
                print(f"Middle Knuckle: {normalized_points[9]}")
                print(f"Index Tip: {normalized_points[8]}")
                print("------- Right Hand hand_features -------")

                for k in range(len(hand_features)):
                    print(f"{cam_vis.FEATURE_NAMES[k]}: {hand_features[k]: .2f}")


            cv.imshow(window_name, processed_frame["flipped_frame"])
            if cv.waitKey(1) & 0xFF == ord('q'):
                print("Exiting SignLens Camera Feed")
                break



    hand_landmarker.close()
    cam_vis.release_camera(cam)
    cv.destroyAllWindows()