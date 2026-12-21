#Dear Abdeldayem,
#i took some of the functions u wrote in the recognition.py as put it here, some are in other files also
#(split into dataset.py, recognition.py, evaluation.py and stability.py)

import json
import os



SHAPE_LABELS = ["I_LOVE_U", "FLAT_HAND", "FIST", "NO_OPEN", "NO_CLOSED", "REST"]
FEATURE_COUNT = 15



def create_empty_dataset():
    dataset = {}
    for label in SHAPE_LABELS:
        dataset[label] = []
    return dataset



def add_sample(dataset, label, features):
    #this function records all the 15 features of the hand over 30frams
    if label not in SHAPE_LABELS:     #لو الاسم مش موجود في القائمه بتاعه الكلمات هيرجع القائمه زي ما هي
        return (False, f"Unknown Shape Label: {label}")
    
    if not isinstance(features, list) or len(features) != FEATURE_COUNT: #لو الطول مش 15 هيترفض
        return (False, f"A Sample Needs Exactly {FEATURE_COUNT} Features")
    for value in features:
        if not isinstance(value, (int, float)):
            return (False, "Every Feature Must Be a Number")
    dataset.setdefault(label, []).append([round(value, 4) for value in features])
    #من غير setdefault كان أول عيّنة لأي إشارة هتطلّع KeyError
    return (True, "ok")



def save_dataset(dataset, filename):
    # here, the recorded data are saved as json file, it's a list of lists, the bigger list is the 30 frames.
    # each frame is a list of all 15 features numbers
    """
    بكتب ال dataset في ملف بصيغه JSON 
    """
    temp_filename = filename + ".tmp"
    try:
        with open(temp_filename, 'w', encoding='utf-8') as file:
            json.dump(dataset, file)
        os.replace(temp_filename, filename)
        return True
    except (OSError, TypeError):
        return False



def load_dataset(filename):
    """
    بقرأ ال dataset من ملف بصيغه JSON 
    """
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            data = json.load(file)
    except FileNotFoundError:
        return (create_empty_dataset(), "FileNotFoundError: " + filename)
    except (json.JSONDecodeError, UnicodeDecodeError, OSError):
        return (create_empty_dataset(), "JSONDecodeError: " + filename)
    if not isinstance(data, dict):
        return (create_empty_dataset(), "notDictError: " + filename)

    dataset = create_empty_dataset()
    skipped = 0
    for label in SHAPE_LABELS:
        samples = data.get(label, [])

        if not isinstance(samples, list):
            skipped += 1
            continue

        for vector in samples:
            ok, message = add_sample(dataset, label, vector)
            if not ok:
                skipped += 1

    return (dataset, f"Dataset loaded from {filename} ({skipped} bad samples skipped)")



def validate_dataset(dataset, min_samples, labels=SHAPE_LABELS):
    
    counts ={}
    missing = []
    too_few = []
    warnings = []
    for label in labels:
        counts[label] = len(dataset.get(label, []))
        if counts[label] == 0:
            missing.append(label)
            warnings.append(f"{label}: no samples recorded")
        elif counts[label] < min_samples:
            too_few.append(label)
            warnings.append(f"{label}: only {counts[label]} samples ({min_samples} recommended)")
    return {"counts": counts, "missing": missing, "too_few": too_few, "warnings": warnings, "ready": len(warnings) == 0}