# Duplicate File Detector

## 📌 Problem

Over time, duplicate files accumulate across directories, wasting disk space and making file management inefficient.

Manually identifying duplicate files is time-consuming and error-prone.

---

## 💡 Solution

Duplicate File Detector is a Python automation tool that scans a target directory, identifies duplicate files using MD5 hashing, and optionally moves duplicate files into a dedicated `Duplicates` folder.

The application preserves the oldest file and marks newer duplicates for relocation.

All operations are logged for transparency and traceability.

---

## 🚀 Features

- Recursive directory scanning
- Duplicate detection using file hashing (MD5)
- Preserves oldest file automatically
- Optional automatic relocation of duplicates
- Detailed logging system
- Configurable behavior via JSON
- Code formatting enforced with Black
- Isolated virtual environment support

---

## 🛠 Technologies Used

- Python 3
- Standard Library (os, hashlib, shutil, json, logging)
- Black (code formatter)
- Virtual Environment (venv)

---

## 📂 Project Structure

![Project Screenshot](docs/images/project.png)

## ⚙ Configuration

Modify `config.json` to define:

- Target directory to scan
- Whether duplicates should be moved automatically

Example:

```json
{
  "target_directory": "C:/Users/jhhg04/Downloads",
  "move_duplicates": true
}
```

## ▶ How to Run
Clone the repository:
git clone https://github.com/jhhg04/duplicate-file-detector.git

Navigate to the project directory:
cd duplicate-file-detector

Create a virtual environment:
py -m venv venv

Activate the environment (Git Bash):
source venv/Scripts/activate

Install dependencies:
pip install -r requirements.txt

Run the application:
python main.py

## 📊 Example Log Output
INFO - Starting duplicate detection process
INFO - Found 1 duplicate files
INFO - Duplicate: C:/Users/.../example_copy.txt
INFO - Created folder: C:/Users/.../Duplicates
INFO - Moved duplicate: C:/Users/.../example_copy.txt
INFO - Duplicate detection process completed

## 📷 Demonstration
Duplicate Detection Example

### Before

![Before Screenshot](docs/images/before.png)

### After

![After Screenshot](docs/images/after.png)

### Log Output

![Log Screenshot](docs/images/log-output.png)

## 📈 Impact
This tool automates duplicate file detection and cleanup, helping maintain efficient storage usage and organized file systems.

## 🔮 Future Improvements
Dry-run mode (preview duplicates without moving them)

SHA256 hashing option

Command-line argument support

Summary report generation

Scheduled execution support

Unit testing integration