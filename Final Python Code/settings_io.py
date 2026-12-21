from datetime import datetime

SETTINGS_FILE = "settings.txt"
LOG_FILE = "log.txt"
TRANSCRIPT_FILE = "transcript.txt"

# k and threshold go to the k-NN classifier (threshold is its maximum distance),
# min_margin is how clearly the winning shape must beat the second one.
# gap_close_min is a rule for recognition.decide_sign: how much the thumb-middle
# gap must change for the sign NO. In the recorded data, NO_OPEN and NO_CLOSED
# differ by about 0.9 and the shaking is below 0.15, so 0.4 sits in between.
# Any other key typed in the Settings tab (for example side_min=0.5) is passed
# to decide_sign as a rule override.
DEFAULT_SETTINGS = {"k": 3.0, "threshold": 0.6, "min_margin": 0.2, "gap_close_min": 0.4}


def append_line(path, text):
    """Add one timestamped line to a text file. Returns True if it worked."""
    try:
        with open(path, "a") as file:
            time_text = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            file.write(f"{time_text} | {text}\n")
        return True
    except OSError:
        return False


def write_log(message):
    return append_line(LOG_FILE, message)


def print_and_save_output(text):
    """Show the recognized word in the console and save it to the transcript."""
    print(text)
    return append_line(TRANSCRIPT_FILE, text)


def parse_settings(text):
    """Turn 'k=3, threshold=0.4' into {'k': 3.0, 'threshold': 0.4}.
    Returns None if any piece is badly formed."""
    settings = {}
    for piece in text.split(","):
        piece = piece.strip()
        if "=" not in piece:
            return None
        key, value = piece.split("=", 1)
        try:
            settings[key.strip()] = float(value)
        except ValueError:
            return None
    return settings


def settings_to_text(settings):
    pieces = []
    for key in settings:
        pieces.append(f"{key}={settings[key]}")
    return ", ".join(pieces)


def merge_settings(new_settings):
    """Start from the defaults and let the new values override them."""
    merged = dict(DEFAULT_SETTINGS)
    merged.update(new_settings)
    return merged


def validate_settings(settings):
    for key in ("k", "threshold", "min_margin"):
        if key not in settings:
            return False
    return (settings["k"] >= 1
            and settings["threshold"] > 0
            and 0 <= settings["min_margin"] <= 1)


def load_settings():
    """Read settings.txt. Falls back to the defaults if the file is
    missing or badly formed."""
    try:
        with open(SETTINGS_FILE, "r") as file:
            loaded = parse_settings(file.read())
    except OSError:
        return dict(DEFAULT_SETTINGS)
    if loaded is None:
        return dict(DEFAULT_SETTINGS)

    settings = merge_settings(loaded)
    if not validate_settings(settings):
        return dict(DEFAULT_SETTINGS)
    return settings


def save_settings(settings):
    try:
        with open(SETTINGS_FILE, "w") as file:
            file.write(settings_to_text(settings))
        return True
    except OSError:
        return False
