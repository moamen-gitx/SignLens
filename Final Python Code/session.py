from datetime import datetime


def validate_name(name):
    name = name.strip()
    return len(name) >= 2 and name.replace(" ", "").isalpha()


def validate_age(age_text):
    if not age_text.isdigit():
        return False
    return 5 <= int(age_text) <= 120


def save_session(name, age):
    try:
        with open("User_Database.txt", "a") as file:
            time_text = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            file.write(f"{time_text} | {name} | {age}\n")
        return True
    except OSError:
        return False