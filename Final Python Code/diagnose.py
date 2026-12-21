import os
import mediapipe as mp

path = "hand_landmarker.task"
print("size in bytes:", os.path.getsize(path))

options = mp.tasks.vision.HandLandmarkerOptions(
    base_options=mp.tasks.BaseOptions(model_asset_path=path),
    running_mode=mp.tasks.vision.RunningMode.VIDEO,
)
landmarker = mp.tasks.vision.HandLandmarker.create_from_options(options)
print("loaded OK")