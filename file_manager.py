import json
import os

FILE_NAME = "data/students.txt"


def save_data(student_db):

    try:
        os.makedirs("data", exist_ok=True)

        with open(FILE_NAME, "w") as file:
            json.dump(student_db, file, indent=4)

        print("Data saved successfully.")

    except PermissionError:
        print("Error: You don't have permission to write the file.")

    except OSError as e:
        print(f"File Error: {e}")

    except Exception as e:
        print(f"Unexpected Error: {e}")


def load_data():

    try:
        with open(FILE_NAME, "r") as file:
            student_db = json.load(file)

        print("Data loaded successfully.")
        return student_db

    except FileNotFoundError:
        print("No saved data found.")
        return []

    except json.JSONDecodeError:
        print("Error: Saved file contains invalid data.")
        return []

    except OSError as e:
        print(f"File Error: {e}")

    except Exception as e:
        print(f"Unexpected Error: {e}")

    return []