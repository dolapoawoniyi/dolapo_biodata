# Biodata Collection Program
# Collects up to 10 users' name, age, and gender, with validation and age categorization.

from typing import Dict, List, Optional

SECRET_MESSAGE = "STOP"
MAX_USERS = 10


def normalize_gender(raw_gender: str) -> str:
    g = raw_gender.strip().lower()
    if g in ("m", "male"):
        return "Male"
    if g in ("f", "female"):
        return "Female"
    if g in ("o", "other", "others"):
        return "Other"
    return raw_gender.strip().title()


def age_category(age: int) -> str:
    if 3 <= age <= 12:
        return "Child"
    elif 13 <= age <= 19:
        return "Teenager"
    elif 20 <= age <= 39:
        return "Young Adult"
    elif 40 <= age <= 64:
        return "Middle Aged"
    elif age >= 65:
        return "Senior"
    return "Unknown"


def read_name() -> Optional[str]:
    while True:
        name = input("Enter name (or type 'STOP' to quit): ").strip()

        if name.upper() == SECRET_MESSAGE:
            print("Stopping input...")
            return None

        if name == "":
            print("Name cannot be empty.")
        elif any(char.isdigit() for char in name):
            print("Name cannot contain numbers.")
        else:
            return name


def read_age() -> int:
    while True:
        age_input = input("Enter age: ").strip()

        if not age_input.isdigit():
            print("Enter a valid whole number.")
            continue

        age = int(age_input)
        if 3 <= age <= 120:
            return age
        print("Age must be between 3 and 120.")


def read_gender() -> str:
    while True:
        gender_raw = input("Enter gender (male/female/other): ").strip()

        if any(char.isdigit() for char in gender_raw):
            print("Gender cannot contain numbers.")
            continue

        gender_norm = normalize_gender(gender_raw)

        if gender_norm in ("Male", "Female", "Other"):
            return gender_norm
        print("Invalid gender. Try again.")


def collect_biodata() -> Dict[str, List[object]]:
    users_info: Dict[str, List[object]] = {}

    while len(users_info) < MAX_USERS:
        print(f"\n--- User {len(users_info) + 1} of {MAX_USERS} ---")

        name = read_name()
        if name is None:
            break

        age = read_age()
        gender = read_gender()
        category = age_category(age)

        users_info[name] = [age, category, gender]

    if len(users_info) == MAX_USERS:
        print("\nLimit reached.")

    return users_info


def print_biodata(users_info: Dict[str, List[object]]) -> None:
    print("\nCollected Biodata:")

    if not users_info:
        print("(No entries)")
        return

    for name, details in users_info.items():
        age, category, gender = details
        print(f"Name: {name}, Age: {age}, Age Category: {category}, Gender: {gender}")

    print("\nDictionary Output:")
    print(users_info)


if __name__ == "__main__":
    final_data = collect_biodata()
    print_biodata(final_data)
    