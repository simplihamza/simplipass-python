# SimpliPass 🔐

A desktop password manager and generator built with Python's `tkinter`, letting you generate strong random passwords, save your website credentials, and look them up again later.

## Features
- Generates randomized passwords (letters, numbers, and symbols) with randomized lengths for extra unpredictability
- Automatically copies the generated password to your clipboard
- Save website, email/username, and password entries, stored as structured JSON data (`passwords.json`)
- Search for a saved website to instantly retrieve its email and password
- Input validation (all fields required, minimum password length) with confirmation before saving
- Handles missing or corrupted data files gracefully, with clear error messages instead of crashing
- Simple, clean GUI built with `tkinter`

## How to Run
1. Clone or download this repository to your device.
2. Make sure you have Python installed (3.x recommended) along with `pyperclip`:

pip install pyperclip

3. Make sure `logo2.png` is in the same folder as `main.py`.
4. Run `main.py`:

## ⚠️ Known Limitation
Passwords are currently stored as plain, unencrypted values inside the JSON file. This project is at an early learning stage, adding proper encryption (e.g., using Python's `cryptography` library) is a planned future improvement, and a good next step for making this genuinely secure enough for real use.

## What I Learned
- Building a multi-field GUI form with `tkinter` (Entry widgets, validation, `messagebox` dialogs)
- Generating randomized, shuffled passwords using Python's `random` module
- Working with the system clipboard via `pyperclip`
- Migrating from plain text file storage to structured JSON storage, using `json.load()` and `json.dump()`
- Handling multiple distinct exception types (`FileNotFoundError`, `json.JSONDecodeError`) gracefully, both individually and combined in a single `except` clause
- Debugging a scope issue where code that should have been inside a `try` block was accidentally placed outside it, causing exceptions to go uncaught
- Adding a search/lookup feature that reads and queries saved JSON data, with appropriate feedback for every possible outcome (missing file, not found, found)