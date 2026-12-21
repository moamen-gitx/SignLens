import time

import customtkinter as ctk
from PIL import Image

import dataset as dtst
import motion as mot
import recognition as recog
import stability as stab
from session import validate_name, validate_age, save_session
from settings_io import (load_settings, save_settings, parse_settings,
                         settings_to_text, validate_settings, merge_settings,
                         write_log, print_and_save_output)

# The vision module needs OpenCV and MediaPipe. If they are not installed the
# window still opens and the Live and Record tabs explain what is missing.
try:
    import cv2 as cv
    import cam_vision as cam_vis
    VISION_ERROR = ""
except ImportError as error:
    cv = None
    cam_vis = None
    VISION_ERROR = str(error)

# The accuracy report needs matplotlib.
try:
    import evaluation as evalu
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
    EVALUATION_ERROR = ""
except ImportError as error:
    evalu = None
    FigureCanvasTkAgg = None
    EVALUATION_ERROR = str(error)

CAM_INDEX = 0
LANDMARKER_PATH = "hand_landmarker.task"
DATASET_FILE = "Sign_Dataset.json"
RIGHT_HAND_LABEL = "Right"
MIN_LABEL_SCORE = 0.7
FLIP_FRAME = True

SAMPLES_PER_BURST = 30       # how many samples one press of "Record" collects
FRAMES_BETWEEN_SAMPLES = 3   # one sample every 3 frames, so samples differ a little
MIN_SAMPLES_PER_SHAPE = 50
TEST_RATIO = 0.2             # every 5th sample is kept for testing

DISPLAY_WIDTH = 480
UPDATE_MS = 10
STABLE_WINDOW = 5            # the last 5 frames vote for the word
STABLE_MIN_RATIO = 0.6       # a word needs 3 of those 5 votes
COOLDOWN_S = 2.0             # the same word is saved again only after 2 seconds
SENTENCE_MAX_AGE_S = 10      # words disappear from the sentence after 10 seconds




def show_message(parent, text):

    popup = ctk.CTkToplevel(parent)
    popup.title("Message")
    popup.geometry("360x150")
    ctk.CTkLabel(popup, text=text, wraplength=320).pack(pady=(25, 10))
    ctk.CTkButton(popup, text="OK", command=popup.destroy).pack()
    popup.lift()


# ---------------------------------------------------------------- vision

def start_vision(state):
    #opens the cam displaying any errors that occur
    if cam_vis is None:
        return "Vision libraries are missing: " + VISION_ERROR

    file_exists, download_link = cam_vis.check_landmarker_file(LANDMARKER_PATH)
    if not file_exists:
        return "hand_landmarker.task was not found. Download it from:\n" + download_link

    landmarker = cam_vis.create_hand_landmarker(LANDMARKER_PATH)
    if landmarker is False:
        return "The hand landmarker could not be loaded. The file may be corrupted, or Windows blocked a MediaPipe file."

    cam = cam_vis.open_camera(CAM_INDEX)
    if cam is False:
        landmarker.close()
        return "The camera could not be opened. Check the camera index, or close other apps that use it."

    state["cam"] = cam
    state["landmarker"] = landmarker
    state["video_state"] = {
        "hand_landmarker": landmarker,
        "right_hand_label": RIGHT_HAND_LABEL,
        "min_label_score": MIN_LABEL_SCORE,
        "flip_frame_for_display": FLIP_FRAME,
        "frame_num": 0,
    }
    return ""


def stop_vision(state):
    #stops the cam
    if state["landmarker"] is not None:
        state["landmarker"].close()
    if state["cam"] is not None:
        cam_vis.release_camera(state["cam"])


def recognize_hand(features, state):
    """Classify the hand shape, then use the motion to decide the word.
    Returns (shape, confidence, word)."""
    settings = state["settings"]
    try:
        shape, confidence = recog.classify_shape_knn(
            features, state["dataset"], int(settings["k"]),
            settings["threshold"], settings["min_margin"])
    except ValueError:  # a stored sample has a different length than the features
        return "UNKNOWN", 0.0, "NONE"

    motion = mot.compute_motion_features(state["history"])
    word = recog.decide_sign(shape, motion, settings)
    return shape, confidence, word


def update_recognition(state, processed):
    """Update the motion history, find the word, and save it when it is new."""
    features = processed["hand_features"]
    height, width = processed["flipped_frame"].shape[:2]
    mot.update_motion_history(state["history"], processed["right_hand_points"],
                              processed["right_hand_size"], features, width, height)

    if features:
        shape, confidence, word = recognize_hand(features, state)
    else:
        shape, confidence, word = "-", 0.0, "NONE"

    # The last few frames vote, so one wrong frame does not change the output.
    now = time.time()
    state["votes"] = stab.update_vote_window(state["votes"], word, STABLE_WINDOW)
    stable = stab.get_stable_word(state["votes"], STABLE_MIN_RATIO)

    emit, state["last_time"] = stab.apply_cooldown(
        stable, state["last_word"], state["last_time"], now, COOLDOWN_S)
    if emit:
        print_and_save_output(stable)
        state["sentence"] = stab.append_word_to_sentence(state["sentence"], stable, now)
        state["last_word"] = stable
    state["sentence"] = stab.remove_old_words(state["sentence"], now, SENTENCE_MAX_AGE_S)

    sentence_text = stab.build_sentence_text(state["sentence"])
    shown_word = stable if stable else "---"
    state["result_label"].configure(
        text=f"Word: {shown_word}\nShape: {shape} ({confidence:.2f})\nSentence: {sentence_text}")


def record_sample_if_needed(state, features):
    """While a burst is running, save one sample every few frames if a hand is visible."""
    if state["burst_left"] <= 0 or not features:
        return

    state["frames_since_sample"] += 1
    if state["frames_since_sample"] < FRAMES_BETWEEN_SAMPLES:
        return
    state["frames_since_sample"] = 0

    ok, message = dtst.add_sample(state["dataset"], state["selected_shape"], features)
    if not ok:
        write_log("Sample not saved: " + message)
    state["burst_left"] -= 1

    if state["burst_left"] == 0:
        saved = dtst.save_dataset(state["dataset"], DATASET_FILE)
        update_record_status(state, "Burst finished" if saved else "Burst finished, but saving failed")
    else:
        update_record_status(state)


def show_frame(state, frame):
    """Show the frame in the video label of the tab that is open."""
    height, width = frame.shape[:2]
    rgb = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
    size = (DISPLAY_WIDTH, int(DISPLAY_WIDTH * height / width))
    state["image"] = ctk.CTkImage(light_image=Image.fromarray(rgb), size=size)

    tab_name = state["tabs"].get()
    if tab_name in state["video_labels"]:
        state["video_labels"][tab_name].configure(image=state["image"], text="")


def update_frame(app, state):
    """Runs once per camera frame, then schedules itself again with after()."""
    if not state["running"]:
        return

    ok, frame = cam_vis.read_frame(state["cam"])
    if not ok:
        write_log("Camera lost connection")
        state["result_label"].configure(text="Camera lost connection")
        show_message(app, "The camera stopped sending frames. Check the connection and restart the program.")
        return

    processed = cam_vis.process_all_frame(frame, state["video_state"])
    update_recognition(state, processed)
    record_sample_if_needed(state, processed["hand_features"])
    show_frame(state, processed["flipped_frame"])
    app.after(UPDATE_MS, lambda: update_frame(app, state))


# ---------------------------------------------------------------- report

def run_evaluation(state):
    """Test the k-NN on samples it has not trained on.
    Returns (text, result). The result is None if there is nothing to test."""
    train, test = evalu.split_train_test(state["dataset"], TEST_RATIO)

    total = 0
    for label in test:
        total += len(test[label])
    if total == 0:
        return "Not enough samples to test. Record more samples first.", None

    settings = state["settings"]
    eval_settings = {"k": int(settings["k"]),
                     "max_distance": settings["threshold"],
                     "min_margin": settings["min_margin"]}
    result = evalu.evaluate_accuracy(train, test, eval_settings)

    lines = [f"Overall accuracy: {result['overall'] * 100:.1f}% on {total} test samples",
             f"Rejected as unknown or uncertain: {result['rejected']}",
             "Per shape:"]
    for label in result["labels"]:
        accuracy = result["per_word"][label] * 100
        lines.append(f"  {label}: {accuracy:.1f}% ({len(test[label])} test samples)")
    return "\n".join(lines), result


def draw_figure(plot_frame, figure, state):
    """Replace the chart in the frame with a new matplotlib figure."""
    for widget in plot_frame.winfo_children():
        widget.destroy()
    if state["figure"] is not None:
        evalu.plt.close(state["figure"])

    state["figure"] = figure
    canvas = FigureCanvasTkAgg(figure, master=plot_frame)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)


def create_report_tab(tab, app, state):
    box = ctk.CTkTextbox(tab, height=150)
    box.pack(fill="x", padx=20, pady=(15, 5))
    plot_frame = ctk.CTkFrame(tab)
    plot_frame.pack(fill="both", expand=True, padx=20, pady=5)

    def show_text(text):
        box.configure(state="normal")
        box.delete("1.0", "end")
        box.insert("1.0", text)
        box.configure(state="disabled")

    def on_counts():
        report = dtst.validate_dataset(state["dataset"], MIN_SAMPLES_PER_SHAPE)
        lines = ["Samples per shape:"]
        for shape in report["counts"]:
            lines.append(f"  {shape}: {report['counts'][shape]}")
        lines.extend(report["warnings"])
        show_text("\n".join(lines))

    def on_evaluate():
        if evalu is None:
            show_message(app, "The report needs matplotlib: " + EVALUATION_ERROR)
            return
        text, result = run_evaluation(state)
        show_text(text)
        if result is None:
            return

        figure = evalu.plot_confusion_matrix(result["matrix"], result["labels"])
        figure.set_size_inches(4.6, 3.2)
        for tick in figure.axes[0].get_xticklabels():
            tick.set_rotation(30)
            tick.set_ha("right")
        figure.tight_layout()
        draw_figure(plot_frame, figure, state)

    buttons = ctk.CTkFrame(tab)
    buttons.pack(pady=(0, 10))
    ctk.CTkButton(buttons, text="Sample counts", width=130, command=on_counts).pack(side="left", padx=5, pady=5)
    ctk.CTkButton(buttons, text="Run evaluation", width=130, command=on_evaluate).pack(side="left", padx=5, pady=5)
    on_counts()


# ---------------------------------------------------------------- tabs

def update_record_status(state, note=""):
    shape = state["selected_shape"]
    text = shape + ": " + str(len(state["dataset"][shape])) + " samples"
    if state["burst_left"] > 0:
        text += "   (recording, " + str(state["burst_left"]) + " left)"
    if note:
        text += "\n" + note
    state["record_status"].configure(text=text)


def create_record_tab(tab, app, state):
    video_label = ctk.CTkLabel(tab, text="Starting camera...")
    video_label.pack(pady=(10, 5))
    state["video_labels"]["Record"] = video_label

    status = ctk.CTkLabel(tab, text="")
    state["record_status"] = status

    def on_shape_change(shape):
        state["selected_shape"] = shape
        state["burst_left"] = 0  # changing the shape stops a running burst
        update_record_status(state)

    def on_record():
        if state["cam"] is None:
            show_message(app, state["vision_error"])
            return
        state["burst_left"] = SAMPLES_PER_BURST
        state["frames_since_sample"] = 0
        update_record_status(state)

    def on_clear():
        state["dataset"][state["selected_shape"]] = []
        state["burst_left"] = 0
        update_record_status(state, "Samples cleared")

    def on_save():
        if dtst.save_dataset(state["dataset"], DATASET_FILE):
            update_record_status(state, "Dataset saved")
        else:
            show_message(app, "Could not save the dataset")

    shape_menu = ctk.CTkOptionMenu(tab, values=dtst.SHAPE_LABELS, command=on_shape_change)
    shape_menu.pack(pady=5)

    buttons = ctk.CTkFrame(tab)
    buttons.pack(pady=5)
    ctk.CTkButton(buttons, text="Record", width=90, command=on_record).pack(side="left", padx=5, pady=5)
    ctk.CTkButton(buttons, text="Clear shape", width=90, command=on_clear).pack(side="left", padx=5, pady=5)
    ctk.CTkButton(buttons, text="Save", width=90, command=on_save).pack(side="left", padx=5, pady=5)

    status.pack(pady=5)
    update_record_status(state)


def create_live_tab(tab, state):
    video_label = ctk.CTkLabel(tab, text="Starting camera...")
    video_label.pack(pady=10)
    state["video_labels"]["Live"] = video_label

    result_label = ctk.CTkLabel(tab, text="Word: -", font=ctk.CTkFont(size=20))
    result_label.pack(pady=10)
    state["result_label"] = result_label


def create_settings_tab(tab, app, state):
    settings = state["settings"]
    ctk.CTkLabel(tab, text="Format: k=3, threshold=0.6, min_margin=0.2").pack(pady=(20, 5))
    box = ctk.CTkTextbox(tab, height=100)
    box.pack(padx=20)
    box.insert("1.0", settings_to_text(settings))
    status = ctk.CTkLabel(tab, text="")
    status.pack(pady=10)

    def on_save():
        new_settings = parse_settings(box.get("1.0", "end"))
        if new_settings is None:
            show_message(app, "Invalid settings. Use: k=3, threshold=0.6")
            return
        merged = merge_settings(new_settings)
        if not validate_settings(merged):
            show_message(app, "Invalid values. k must be at least 1, threshold above 0, min_margin from 0 to 1.")
            return

        settings.clear()
        settings.update(merged)
        box.delete("1.0", "end")
        box.insert("1.0", settings_to_text(settings))
        if save_settings(settings):
            status.configure(text="Settings saved")
        else:
            show_message(app, "Could not save the settings")

    ctk.CTkButton(tab, text="Save settings", command=on_save).pack()


# ---------------------------------------------------------------- windows

def on_close(app, state):
    """Stop the frame loop, release the camera, save the dataset, close the window."""
    state["running"] = False
    stop_vision(state)
    dtst.save_dataset(state["dataset"], DATASET_FILE)
    if evalu is not None:
        evalu.plt.close("all")
    write_log("Program closed")
    app.destroy()


def create_main_window(app, user_name):
    for widget in app.winfo_children():
        widget.destroy()

    app.geometry("800x700")
    app.title("SignLens - " + user_name)

    dataset, load_message = dtst.load_dataset(DATASET_FILE)
    write_log(load_message)
    state = {
        "running": True,
        "settings": load_settings(),
        "dataset": dataset,
        "cam": None,
        "landmarker": None,
        "video_state": None,
        "vision_error": "",
        "history": mot.new_motion_history(),
        "votes": [],
        "last_word": None,
        "last_time": 0.0,
        "sentence": [],
        "selected_shape": dtst.SHAPE_LABELS[0],
        "burst_left": 0,
        "frames_since_sample": 0,
        "image": None,
        "figure": None,
        "video_labels": {},
        "tabs": None,
        "result_label": None,
        "record_status": None,
    }

    tabs = ctk.CTkTabview(app)
    tabs.pack(fill="both", expand=True)
    for tab_name in ["Record", "Live", "Settings", "Report"]:
        tabs.add(tab_name)
    state["tabs"] = tabs

    create_record_tab(tabs.tab("Record"), app, state)
    create_live_tab(tabs.tab("Live"), state)
    create_settings_tab(tabs.tab("Settings"), app, state)
    create_report_tab(tabs.tab("Report"), app, state)

    state["vision_error"] = start_vision(state)
    if state["vision_error"]:
        write_log("Vision not started: " + state["vision_error"])
        for label in state["video_labels"].values():
            label.configure(text=state["vision_error"], wraplength=450)
    else:
        update_frame(app, state)

    app.protocol("WM_DELETE_WINDOW", lambda: on_close(app, state))
    write_log("Session started: " + user_name)


def create_start_page():
    app = ctk.CTk()
    app.title("SignLens")
    app.geometry("400x350")

    ctk.CTkLabel(app, text="Name:").pack(pady=(30, 5))
    name_entry = ctk.CTkEntry(app)
    name_entry.pack()

    ctk.CTkLabel(app, text="Age:").pack(pady=(15, 5))
    age_entry = ctk.CTkEntry(app)
    age_entry.pack()

    message = ctk.CTkLabel(app, text="")
    message.pack(pady=15)

    def on_start():
        name = name_entry.get()
        age = age_entry.get()
        if not validate_name(name):
            message.configure(text="Invalid name", text_color="red")
        elif not validate_age(age):
            message.configure(text="Invalid age", text_color="red")
        elif save_session(name.strip(), age):
            create_main_window(app, name.strip())
        else:
            message.configure(text="Could not save the session", text_color="red")

    ctk.CTkButton(app, text="Start", command=on_start).pack()
    return app
