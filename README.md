# Student Management System

[![Python unit tests](https://github.com/jaykumar-analyst/Student-Management-System/actions/workflows/tests.yml/badge.svg)](https://github.com/jaykumar-analyst/Student-Management-System/actions/workflows/tests.yml)

A menu-driven command-line application built with Python to manage student records, subject marks, individual results, and class-level reports.

## Features

- Register students with unique IDs and validated personal details.
- View, search, update, and delete student records.
- Search by student ID, name, city, or course.
- Enter marks for Python, SQL, Excel, Power BI, and Statistics.
- Validate marks within the 0–100 range.
- Generate an individual result with total, percentage, and pass/fail status.
- Require marks for all five subjects before generating a result.
- Generate a class performance report and a student demographic summary.
- Save and load records locally using JSON file storage.

## Technologies

- Python 3
- JSON and file handling
- Functions and modular programming
- Input validation and exception handling
- Python `unittest`

## Project Structure

```text
Student-Management-System/
├── main.py
├── student.py
├── validators.py
├── result.py
├── report.py
├── file_manager.py
├── test_student_management.py
├── README.md
└── TESTING.md
```

## Run the Application

1. Install Python 3.
2. Clone or download this repository.
3. Open a terminal in the project folder.
4. Run:

```bash
python main.py
```

No third-party packages are required.

## Run Automated Tests

Run the unit tests from the project folder:

```bash
python -m unittest -v
```

The tests cover city validation, marks validation, complete and incomplete marks, and pass/fail calculations.

## Data Storage

Student records are saved locally as JSON in `data/students.txt`. The data folder and file are created when the Save Data menu option is used. The file is local runtime data and is not included in the repository.

## Testing Status

<details>
<summary>Automated tests: 8 passed on GitHub Actions</summary>

The workflow ran `python -m unittest -v` with Python 3.12 and passed all 8 automated tests. [View the successful workflow run](https://github.com/jaykumar-analyst/Student-Management-System/actions/runs/49086998828).

</details>

Manual end-to-end checks of the interactive menu and save/load workflow are still pending. See [TESTING.md](TESTING.md) for the checklist.

## Learning Outcomes

This project demonstrates modular Python development, input validation, exception handling, structured data management, JSON persistence, and basic result/report calculations.
