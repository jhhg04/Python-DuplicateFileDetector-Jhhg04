import os
import hashlib
import logging
import json
import shutil


def setup_logging():
    logging.basicConfig(
        filename="duplicate_detector.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )


def load_config():
    with open("config.json", "r") as file:
        return json.load(file)


def calculate_file_hash(file_path):
    hash_md5 = hashlib.md5()
    try:
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                hash_md5.update(chunk)
        return hash_md5.hexdigest()
    except Exception as e:
        logging.error(f"Error reading file {file_path}: {str(e)}")
        return None


def find_duplicates(target_directory):
    hashes = {}
    duplicates = []

    for root, _, files in os.walk(target_directory):
        for file_name in files:
            file_path = os.path.join(root, file_name)

            file_hash = calculate_file_hash(file_path)

            if file_hash:
                if file_hash in hashes:
                    existing_file = hashes[file_hash]

                    # Compare modification times
                    existing_mtime = os.path.getmtime(existing_file)
                    current_mtime = os.path.getmtime(file_path)

                    # Keep the older file, mark the newer as duplicate
                    if current_mtime > existing_mtime:
                        duplicates.append(file_path)
                    else:
                        duplicates.append(existing_file)
                        hashes[file_hash] = file_path
                else:
                    hashes[file_hash] = file_path

    return duplicates


def move_duplicates(duplicates, target_directory):
    duplicates_folder = os.path.join(target_directory, "Duplicates")

    if not os.path.exists(duplicates_folder):
        os.makedirs(duplicates_folder)
        logging.info(f"Created folder: {duplicates_folder}")

    for file_path in duplicates:
        try:
            shutil.move(file_path, duplicates_folder)
            logging.info(f"Moved duplicate: {file_path}")
        except Exception as e:
            logging.error(f"Error moving duplicate {file_path}: {str(e)}")


def main():
    setup_logging()
    config = load_config()

    target_directory = config["target_directory"]
    should_move = config["move_duplicates"]

    logging.info("Starting duplicate detection process")

    duplicates = find_duplicates(target_directory)

    if duplicates:
        logging.info(f"Found {len(duplicates)} duplicate files")
        for file_path in duplicates:
            logging.info(f"Duplicate: {file_path}")

        if should_move:
            move_duplicates(duplicates, target_directory)
    else:
        logging.info("No duplicates found")

    logging.info("Duplicate detection process completed")


if __name__ == "__main__":
    main()
