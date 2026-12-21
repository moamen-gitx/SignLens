#Dear Al-Enaby People,
#Please when u add new function file, list it here and explain what functions it contains.
#Please when using new library, add it to requirements.txt file and explain what it is used for.


#cam_vision.py contains functions related to camera vision, such as opening the camera, reading frames, flipping frames, and releasing the camera.

import cv2 as cv
import numpy as np
import cam_vision as cam_vis
import dataset as dtst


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


DATASET_FILE = "Sign_Dataset.json"
SAMPLES_PER_BURST = 30 #how many samples one press of 'r' records
FRAMES_BETWEEN_SAMPLES = 3 #one sample every 3 frames, so the samples are a little different from each other
MIN_SAMPLES_PER_SHAPE = 50

dataset, load_message = dtst.load_dataset(DATASET_FILE)
print(load_message)

report = dtst.validate_dataset(dataset, MIN_SAMPLES_PER_SHAPE)
print(f"Samples Per Shape: {report['counts']}")
for warning in report["warnings"]:
    print(warning)

selected_index = 0 #the shape that is currently being recorded (index in SHAPE_LABELS)
burst_samples_left = 0
frames_since_sample = 0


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

            selected_label = dtst.SHAPE_LABELS[selected_index]

            if burst_samples_left > 0 and hand_features: #a sample is saved only while the right hand is visible
                frames_since_sample += 1

                if frames_since_sample >= FRAMES_BETWEEN_SAMPLES:
                    ok, message = dtst.add_sample(dataset, selected_label, hand_features)
                    if not ok:
                        print(f"Sample Was Not Saved: {message}")

                    burst_samples_left -= 1
                    frames_since_sample = 0

                    if burst_samples_left == 0: #the burst is finished, so the file is saved
                        dtst.save_dataset(dataset, DATASET_FILE)
                        print(f"Burst Finished, {selected_label} Now Has {len(dataset[selected_label])} Samples")

            status_text = f"Shape {selected_index + 1}: {selected_label} ({len(dataset[selected_label])} samples)"
            if burst_samples_left > 0:
                status_text += f"   RECORDING, {burst_samples_left} left"

            frame_height = processed_frame["flipped_frame"].shape[0]
            cv.putText(processed_frame["flipped_frame"], status_text, (10, 30), cv.FONT_HERSHEY_SIMPLEX, 0.7, (255, 215, 145), 2)
            cv.putText(processed_frame["flipped_frame"], "1-6 shape | r record | x clear shape | s save | q quit", (10, frame_height - 15), cv.FONT_HERSHEY_SIMPLEX, 0.55, (165, 165, 165), 1)



            '''if Video_State["frame_num"] % 30 == 0 and hand_features: # print the right hand's data every second
                print("------- Right Hand Properties -------")
                print(f"Right Hand Size: {processed_frame['right_hand_size']: .1f} px")
                print(f"Wrist: {normalized_points[0]}")
                print(f"Middle Knuckle: {normalized_points[9]}")
                print(f"Index Tip: {normalized_points[8]}")
                print("------- Right Hand hand_features -------")

                for k in range(len(hand_features)):
                    print(f"{cam_vis.FEATURE_NAMES[k]}: {hand_features[k]: .2f}")'''


            cv.imshow(window_name, processed_frame["flipped_frame"])
            key = cv.waitKey(1) & 0xFF

            if key == ord('q'):
                print("Exiting SignLens Camera Feed")
                break

            elif key == ord('r'): #starts recording a burst of samples of the selected shape
                burst_samples_left = SAMPLES_PER_BURST
                frames_since_sample = 0

            elif key == ord('x'): #deletes all the samples of the selected shape so it can be recorded again
                dataset[selected_label] = []
                print(f"Cleared All Samples Of {selected_label}")

            elif key == ord('s'):
                if dtst.save_dataset(dataset, DATASET_FILE):
                    print("Dataset Saved")
                else:
                    print("Dataset Could Not Be Saved")

            elif ord('1') <= key < ord('1') + len(dtst.SHAPE_LABELS): #keys 1 to 6 select the shape
                selected_index = key - ord('1')
                burst_samples_left = 0 #changing the shape stops a running burst, so no samples go to the wrong label


    dtst.save_dataset(dataset, DATASET_FILE)
    hand_landmarker.close()
    cam_vis.release_camera(cam)
    cv.destroyAllWindows()