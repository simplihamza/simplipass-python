# SimpliPass 🔐

A desktop password manager and generator built with Python's `tkinter`, letting you generate strong random passwords and save your website credentials locally.

## Features
- Generates randomized passwords (letters, numbers, and symbols) with randomized lengths for extra unpredictability
- Automatically copies the generated password to your clipboard
- Save website, email/username, and password entries to a local file
- Input validation (all fields required, minimum password length) with confirmation before saving
- Simple, clean GUI built with `tkinter`

## How to Run
1. Clone or download this repository to your device.
2. Make sure you have Python installed (3.x recommended) along with `pyperclip`:

pip install pyperclip

3. Make sure `logo2.png` is in the same folder as `main.py`.
4. Run `main.py`:

## ⚠️ Known Limitation
Passwords are currently saved in **plain text** (`passwords.txt`), not encrypted. This project is at an early learning stage; adding proper encryption (e.g., using Python's `cryptography` library) is a planned future improvement, and a good next step for making this genuinely secure enough for real use.

## What I Learned
- Building a multi-field GUI form with `tkinter` (Entry widgets, validation, `messagebox` dialogs)
- Generating randomized, shuffled passwords using Python's `random` module
- Working with the system clipboard via `pyperclip`
- Basic local file storage (appending structured data to a text file)
- Thinking critically about security trade-offs in a real project; recognizing plaintext storage as a limitation rather than treating the project as "done"