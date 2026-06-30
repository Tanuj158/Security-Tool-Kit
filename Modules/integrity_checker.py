import hashlib
import json
import os


DATABASE_FILE = "file_hashes.json"


def calculate_file_hash(file_path):

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:

        while chunk := file.read(4096):
            sha256.update(chunk)

    return sha256.hexdigest()


def load_database():

    if not os.path.exists(DATABASE_FILE):
        return {}

    with open(DATABASE_FILE, "r") as file:
        return json.load(file)


def save_database(data):

    with open(DATABASE_FILE, "w") as file:
        json.dump(data, file, indent=4)


def save_baseline(file_path):

    database = load_database()

    file_hash = calculate_file_hash(file_path)

    database[file_path] = file_hash

    save_database(database)

    return file_hash


def verify_integrity(file_path):

    database = load_database()

    if file_path not in database:
        return None, "No baseline found."

    stored_hash = database[file_path]

    current_hash = calculate_file_hash(file_path)

    if stored_hash == current_hash:
        return True, current_hash

    return False, current_hash