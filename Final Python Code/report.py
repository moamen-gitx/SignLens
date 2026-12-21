#report.py contains the functions that print the results on the screen and save them in files, and the accuracy test of the recognizer

from datetime import datetime
from evaluation import split_train_test, evaluate_accuracy



def get_timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")



def print_and_save_output(text, filename, mode="a"): #prints the text on the screen and writes the same text in a file ("a" adds to the file, "w" replaces it)
    print(text)

    try:
        with open(filename, mode, encoding="utf-8") as file:
            file.write(text + "\n")
        return True
    except OSError:
        return False



def generate_report_text(results, user_name):
    lines = ["------- SignLens Accuracy Report -------", f"User: {user_name}", f"Date: {get_timestamp()}", ""]
    lines.append(f"Overall accuracy: {results['overall'] * 100:.1f} %")
    lines.append(f"Rejected samples (UNKNOWN or UNCERTAIN): {results['rejected']}")
    lines.append("")
    lines.append("Accuracy per shape:")
    for label in results["labels"]:
        lines.append(f"  {label}: {results['per_word'][label] * 100:.1f} %")

    lines.append("")
    lines.append("Confusion matrix (rows = true shape, columns = predicted shape):")
    lines.append(" " * 12 + " ".join(f"{label[:9]:>9}" for label in results["labels"]))
    for i in range(len(results["labels"])):
        lines.append(f"{results['labels'][i]:<12}" + " ".join(f"{count:>9}" for count in results["matrix"][i]))

    return "\n".join(lines)



def evaluate_and_save(dataset, settings, user_name, filename, test_ratio=0.2): #tests the recognizer on samples it was not trained on, prints the report and saves it
    train, test = split_train_test(dataset, test_ratio)
    results = evaluate_accuracy(train, test, settings)
    text = generate_report_text(results, user_name)
    print_and_save_output(text, filename, "w")
    return (results, text)