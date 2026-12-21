"""Dataset functions: store recorded feature vectors, grouped by hand shape.

The dataset is a dictionary: {"FIST": [vector, vector, ...], ...}
A vector is a list of FEATURE_COUNT floats, in the order of cam_vision.FEATURE_NAMES.
"""
import json
import os

# The names must match the shape names used in recognition.decide_sign.
# NEUTRAL is the "no sign" hand, so the program has something to answer when nothing is signed.
SHAPE_LABELS = ["I_LOVE_U", "FIST", "FLAT_HAND", "NO_OPEN", "NO_CLOSED", "NEUTRAL"]
FEATURE_COUNT = 15


def new_dataset():
    """Return a dataset with an empty list for every shape."""
    dataset = {}
    for label in SHAPE_LABELS:
        dataset[label] = []
    return dataset


def is_valid_vector(vector):
    return isinstance(vector, list) and len(vector) == FEATURE_COUNT


def load_dataset(path):
    """Read the dataset file. Returns (dataset, message).
    A missing or corrupt file gives an empty dataset instead of a crash."""
    dataset = new_dataset()
    if not os.path.isfile(path):
        return dataset, "No dataset file yet, starting with an empty dataset"

    try:
        with open(path, "r") as file:
            loaded = json.load(file)
    except (OSError, json.JSONDecodeError):
        return dataset, "Dataset file could not be read, starting with an empty dataset"

    if not isinstance(loaded, dict):
        return dataset, "Dataset file has the wrong format, starting with an empty dataset"

    for label in dataset:
        samples = loaded.get(label, [])
        if isinstance(samples, list):
            for sample in samples:
                if is_valid_vector(sample):  # old or damaged vectors are skipped
                    dataset[label].append(sample)
    return dataset, "Dataset loaded"


def save_dataset(dataset, path):
    """Write the dataset to a JSON file. Returns True if it worked."""
    try:
        with open(path, "w") as file:
            json.dump(dataset, file)
        return True
    except OSError:
        return False


def add_sample(dataset, label, vector):
    """Add one vector under a shape. Returns (ok, message)."""
    if label not in dataset:
        return False, "Unknown shape: " + str(label)
    if not is_valid_vector(vector):
        return False, "A sample must be a list of " + str(FEATURE_COUNT) + " numbers"
    dataset[label].append(vector)
    return True, "Sample added"


def validate_dataset(dataset, min_samples):
    """Count the samples of each shape and warn about shapes with too few.
    Returns {"counts": {...}, "warnings": [...]}."""
    counts = {}
    warnings = []
    for label in SHAPE_LABELS:
        counts[label] = len(dataset.get(label, []))
        if counts[label] < min_samples:
            warnings.append(f"Warning: {label} has {counts[label]} samples, at least {min_samples} are recommended")
    return {"counts": counts, "warnings": warnings}
