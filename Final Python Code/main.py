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

frame_num = 0


file_exists, download_link = cam_vis.check_landmarker_file(hand_landmarker_path)

hand_landmarker = cam_vis.create_hand_landmarker(hand_landmarker_path)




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
            timestamp_ms = frame_num * 33

            hands = cam_vis.detect_hands(hand_landmarker, frame, timestamp_ms) #this is measured on the UNFLIPPED FRAME

            if FLIP_THE_FRAME_FOR_DISPLAY:
                flipped_frame = cam_vis.flip_frame(frame)
            else: 
                flipped_frame = frame

            height, width = flipped_frame.shape[:2] #getting the height and width of the frame through numpy tuple (height, width, channel)

            for i in range(len(hands)):
                points, label, score = hands[i]

                for x, y, z in points:
                    if FLIP_THE_FRAME_FOR_DISPLAY:
                        x = 1 - x #so that the points measured on the unflipped frame displays correctly now, x is from 0 to 1

                    center_coordinates = int(x * width), int(y * height)

                    point_circle = cv.circle(
                        flipped_frame,
                        center_coordinates,
                        5, # the center of the circle 5px
                        (0, 255, 0), # the color of the circle in BGR
                        -1 # the outline thikness so it's filled with not outline
                    )

                    Hand_Data = cv.putText(
                        flipped_frame, 
                        (f"{label} Hand,  Confidence Score: {score: .2f}"), 
                        (10, 30 + 30 * i), # the (10, 30 + 30 * i) is the anchor position in pixel, and is shifted by 30 * i so the two texts don't overlap
                        cv.FONT_HERSHEY_SIMPLEX,
                        0.8, #THE FONT SCALE
                        (0, 255, 255), #FONT COLOR IN BGR
                        2 #LINE THICKNESS IN PX
                        )

            
            
            cv.imshow(window_name, flipped_frame)
            if cv.waitKey(1) & 0xFF == ord('q'):
                print("Exiting SignLens Camera Feed")
                break

            frame_num = frame_num + 1


    hand_landmarker.close()
    cam_vis.release_camera(cam)
    cv.destroyAllWindows()