#settings.py contains the functions that read, check and save the program settings (from a file, from typed text or from the command window)

import os
from recognition import DEFAULT_RULES


SETTING_RANGES = { #every setting with its smallest value, its biggest value and its type
    "k": (1, 15, int),
    "max_distance": (0.1, 5.0, float),
    "min_margin": (0.0, 1.0, float),
    "vote_window_size": (3, 60, int),
    "min_vote_ratio": (0.3, 1.0, float),
    "cooldown_s": (0.0, 10.0, float),
    "still_max": (0.0, 2.0, float),
    "side_min": (0.0, 5.0, float),
    "forward_min": (0.0, 5.0, float),
    "down_min": (0.0, 5.0, float),
    "reversals_min": (1, 10, int),
    "gap_close_min": (0.0, 5.0, float)
}



def get_default_settings():
    settings = dict(DEFAULT_RULES) #the motion rules already have their default values in recognition.py
    settings.update({"k": 3, "max_distance": 0.8, "min_margin": 0.0, "vote_window_size": 10, "min_vote_ratio": 0.7, "cooldown_s": 2.0})
    return settings



def parse_setting_value(key, text): #returns (True, the value) or (False, the reason)
    if key not in SETTING_RANGES:
        return (False, f"Unknown setting: {key}")

    low, high, kind = SETTING_RANGES[key]

    try:
        value = float(text)
    except ValueError:
        return (False, f"{key} must be a number")

    if value < low or value > high:
        return (False, f"{key} must be between {low} and {high}")

    if kind == int:
        if value != int(value):
            return (False, f"{key} must be a whole number")
        value = int(value)

    return (True, value)



def apply_setting_lines(lines, settings): #changes the settings dictionary in place, returns how many lines were skipped
    skipped = 0

    for line in lines:
        line = line.strip()
        if line == "" or line.startswith("#"):
            continue

        if "=" not in line:
            skipped += 1
            continue

        key, text = line.split("=", 1)
        ok, value = parse_setting_value(key.strip(), text.strip())
        if ok:
            settings[key.strip()] = value
        else:
            skipped += 1

    return skipped



def read_settings_file(filename): #reads the settings from a file, returns (settings, message), a missing or broken file gives the default settings
    settings = get_default_settings()

    if not os.path.isfile(filename):
        return (settings, f"No settings file found ({filename}), using the default settings")

    try:
        with open(filename, "r", encoding="utf-8") as file:
            lines = file.readlines()
    except (OSError, UnicodeDecodeError):
        return (settings, f"The settings file could not be read ({filename}), using the default settings")

    skipped = apply_setting_lines(lines, settings)
    return (settings, f"Settings loaded from {filename} ({skipped} bad lines skipped)")



def parse_typed_settings(text, settings): #the settings typed in the window, like: k=5, cooldown_s=1.5 (commas or new lines), returns a message
    skipped = apply_setting_lines(text.replace(",", "\n").split("\n"), settings)
    return f"Settings applied ({skipped} bad entries skipped)"



def settings_to_text(settings):
    text = ""
    for key in SETTING_RANGES:
        text += f"{key}={settings[key]}\n"
    return text



def save_settings_file(settings, filename):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write("#SignLens settings, one setting per line as key=value\n")
            file.write(settings_to_text(settings))
        return True
    except OSError:
        return False



def console_settings_prompt(settings): #asks for every setting in the command window, Enter keeps the current value
    print("Enter a new value for each setting, or press Enter to keep the current value")

    for key in SETTING_RANGES:
        while True:
            answer = input(f"{key} [{settings[key]}]: ").strip()
            if answer == "":
                break

            ok, value = parse_setting_value(key, answer)
            if ok:
                settings[key] = value
                break
            print(f"Invalid: {value}")

    return settings