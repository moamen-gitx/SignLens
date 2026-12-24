# SignLens

**See The Sign. Get The Word.**

SignLens is a desktop app that recognizes a small set of American Sign Language (ASL) words in real time from a webcam. It was built for CSCI 101 (Introduction to Computer Science) by Moamen Mohamed, Omar Khalil and Omar Abdeldayem.

Recognition runs on your own computer with our own k-nearest-neighbours classifier. No cloud service is used.

## Recognized signs

| Word | Hand shape | Motion |
|---|---|---|
| HELLO | `FLAT_HAND` | Wave side to side |
| THANK U | `FLAT_HAND` | Move toward the camera and down |
| YES | `FIST` | Nod up and down |
| NO | `NO_OPEN` / `NO_CLOSED` | Open and close the thumb–middle finger gap |
| I LOVE U | `I_LOVE_U` | Shake up and down |

Use your **right hand**. `NEUTRAL` is the relaxed hand shape that means "no sign".

## Features

- Live recognition with the hand skeleton drawn on the video
- Recording of new samples from inside the app
- Adjustable recognition settings
- Accuracy report with a confusion matrix
- Saved transcript, log and session history

## Requirements

- Python 3.12 or newer
- A webcam
- The libraries in `requirements.txt`
- `hand_landmarker.task` (included; also available from [Google](https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task))

## Installation

```bash
git clone https://github.com/moamen-gitx/ZC-CSCI101-Final-Project.git
cd "ZC-CSCI101-Final-Project/Final Python Code"
pip install -r requirements.txt
python SignLens.py
```

Run the program from inside `Final Python Code`, because it looks for its data files in the current folder.

## How to use

1. **Start page:** enter your name (at least 2 letters) and age (5 to 120), then press **Start**.
2. **Live:** sign in front of the camera. The word and the sentence appear on screen.
3. **Record:** choose a hand shape, hold it in view and press **Record** (30 samples). Repeat until you have 50 or more, then press **Save**. **Clear shape** removes that shape's samples.
4. **Settings:** type values such as `k=3, threshold=0.6, min_margin=0.2` and press **Save settings**.
5. **Report:** press **Sample counts** or **Run evaluation**.

## Settings

| Key | Default | Meaning |
|---|---|---|
| `k` | 3 | Number of nearest samples that vote |
| `threshold` | 0.6 | Largest accepted distance; farther is `UNKNOWN` |
| `min_margin` | 0.2 | How clearly the winner must beat the runner-up |
| `gap_close_min` | 0.4 | Finger gap change needed for NO |

Settings are saved in `settings.txt`. If the file is missing or invalid, the defaults are used.

## Project structure

```
Final Python Code/
├── SignLens.py          entry point
├── GUI.py               start page, tabs and camera loop
├── session.py           name and age checks, session record
├── settings_io.py       settings, log and transcript files
├── cam_vision.py        camera, MediaPipe, features, drawing
├── recognition.py       k-NN classifier and word rules
├── motion.py            hand movement over time
├── dataset.py           recorded samples (load, save, check)
├── stability.py         voting, cooldown, sentence
├── evaluation.py        accuracy and confusion matrix
├── diagnose.py          checks the MediaPipe setup
├── test_*.py            tests
├── Sign_Dataset.json    recorded samples
└── hand_landmarker.task MediaPipe hand model
```

| Module | Owner |
|---|---|
| Vision | Moamen Mohamed |
| Recognition | Omar Abdeldayem |
| Interface and files | Omar Khalil |

## Files the program writes

| File | Content |
|---|---|
| `session.txt` | Name, age and start time |
| `transcript.txt` | Recognized words |
| `log.txt` | Program events and problems |
| `settings.txt` | Saved settings |

## Adding a new sign

1. Add a shape name to `SHAPE_LABELS` in `dataset.py`.
2. Record at least 50 samples of it in the **Record** tab and save.
3. Check it in the **Report** tab.
4. Add a rule for the new word in `decide_sign` in `recognition.py`.

## Troubleshooting

- **Camera does not open:** close other apps that use the camera and check the camera index.
- **Hand model missing:** put `hand_landmarker.task` in `Final Python Code`.
- **Signs are confused:** record samples again in your current lighting.

## Limitations

It supports right-handed signing only and needs good lighting.
