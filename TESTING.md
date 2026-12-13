# Student Management System — Testing Guide

## Test environment

- Python 3
- Entry point: `main.py`
- Test framework: Python standard-library `unittest`
- Storage: JSON file at `data/students.txt`

## Run automated tests

From the project directory, run:

```bash
python -m unittest -v
```

The automated test file is `test_student_management.py`.

## Automated test coverage

| Area | Scenario |
|---|---|
| City validation | Reject blank city names |
| City validation | Reject city names containing digits |
| City validation | Normalize spaces and capitalization |
| Marks validation | Accept 0 and 100; reject values outside the range |
| Result calculation | Calculate total, percentage, and PASS for complete marks |
| Result calculation | Return FAIL when any subject is below 40 |
| Result calculation | Reject incomplete subject marks |
| Result calculation | Reject marks outside 0–100 |

## Manual application checklist

| Feature | Check |
|---|---|
| Main menu | Start the application and confirm the menu appears |
| Add student | Add a student with valid details |
| Duplicate ID | Confirm an existing ID is rejected |
| View/search | View records and search by ID, name, city, and course |
| Update | Update each supported student field |
| Delete | Confirm deletion and cancellation both work |
| Marks | Enter marks for all five subjects |
| Result | Generate a result only after all five marks are entered |
| Updated marks | Change marks and confirm the old result is cleared |
| Reports | Generate class report and student summary |
| Save/load | Save records, restart, and load the saved data |
| Exit | Select 0 and confirm the program exits |

## Verification status

- Automated tests: **8 passed** on GitHub Actions using Python 3.12 (`python -m unittest -v`). [View the successful workflow run](https://github.com/jaykumar-analyst/Student-Management-System/actions/runs/49086998828).
- Manual checklist: pending user verification. The automated tests do not exercise every interactive menu and file save/load scenario.

Use sample records during testing. Back up any existing `data/students.txt` before testing save/load behaviour.
