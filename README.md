# Student Record Management System

A small command-line Python project demonstrating functions, parameters, return values, list comprehensions/generator expressions, CSV file handling, and exception handling.

## Run

1. Install Python 3.
2. In this folder, create and activate a virtual environment:
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
   - Windows: `py -m venv .venv` then `.venv\\Scripts\\activate`
3. Run `python student_manager.py` (or `python3 student_manager.py`).
4. Choose Add, View, Update, Delete, or Exit. The app creates `students.csv` beside the script.

## Concepts

- `add_student`, `find_student`, `update_student`, `delete_student` are reusable functions.
- `find_student` uses a generator expression; `FIELDS` keeps CSV columns in one place.
- `csv.DictReader` / `csv.DictWriter` load and save records.
- `try` / `except` handles invalid ages and file errors; `finally` runs after each menu action.

## Before publishing

Try each menu option with sample data, remove any personal data, and add your own screenshots or notes. Do not commit `.venv/`.
