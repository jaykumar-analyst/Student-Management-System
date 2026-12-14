# Student Management System

[![Python unit tests](https://github.com/jaykumar-analyst/Student-Management-System/actions/workflows/tests.yml/badge.svg)](https://github.com/jaykumar-analyst/Student-Management-System/actions/workflows/tests.yml)

A menu-driven command-line application built with Python to manage student records, student details, subject marks, individual results, and class-level reports.

## Features

- Register students with unique IDs and validated personal details.
- View, search, update, and delete student records.
- Search student records by ID, name, city, or course.
- Enter marks for Python, SQL, Excel, Power BI, and Statistics.
- Validate marks within the 0–100 range.
- Generate individual results with total marks, percentage, and PASS/FAIL status.
- Require marks for all five subjects before generating a result.
- Generate a class performance report and student summary.
- Save and load student records using JSON file storage.
- Handle invalid input and common file errors.

## Technologies Used

- Python 3
- JSON and file handling
- Modular programming and functions
- Input validation and exception handling
- Python standard-library `unittest`

## Project Structure

```text
Student-Management-System/
├── data/
│   └── students.txt
├── images/
│   ├── Screenshot (47).png
│   ├── Screenshot (48).png
│   ├── ...
│   └── Screenshot (61).png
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

## Application Screenshots

The screenshots below are stored in the [images folder](images/). Open the folder to view the full-size screenshots.

| Screenshot | Preview |
|---|---|
| Screenshot 47 | ![Screenshot 47](images/Screenshot%20%2847%29.png) |
| Screenshot 48 | ![Screenshot 48](images/Screenshot%20%2848%29.png) |
| Screenshot 49 | ![Screenshot 49](images/Screenshot%20%2849%29.png) |
| Screenshot 50 | ![Screenshot 50](images/Screenshot%20%2850%29.png) |
| Screenshot 51 | ![Screenshot 51](images/Screenshot%20%2851%29.png) |
| Screenshot 52 | ![Screenshot 52](images/Screenshot%20%2852%29.png) |
| Screenshot 53 | ![Screenshot 53](images/Screenshot%20%2853%29.png) |
| Screenshot 54 | ![Screenshot 54](images/Screenshot%20%2854%29.png) |
| Screenshot 55 | ![Screenshot 55](images/Screenshot%20%2855%29.png) |
| Screenshot 57 | ![Screenshot 57](images/Screenshot%20%2857%29.png) |
| Screenshot 58 | ![Screenshot 58](images/Screenshot%20%2858%29.png) |
| Screenshot 59 | ![Screenshot 59](images/Screenshot%20%2859%29.png) |
| Screenshot 60 | ![Screenshot 60](images/Screenshot%20%2860%29.png) |
| Screenshot 61 | ![Screenshot 61](images/Screenshot%20%2861%29.png) |

## Run Automated Tests

From the project folder, run:

```bash
python -m unittest -v
```

The 12 automated tests cover input validation, result calculations, adding/updating/deleting student records, and saving/loading JSON data.

## Data Storage

Student records are stored as JSON in `data/students.txt`. The application creates the `data` directory automatically when Save Data is selected. The committed `data/students.txt` file starts with an empty JSON list (`[]`) so the repository does not publish personal-looking demo records. Saving from the application writes the current student records to this file.

## Testing Status

- **Automated tests:** 12 tests passed on GitHub Actions using Python 3.12.
- **Manual application testing:** The user confirmed that all 11 menu operations ran successfully, and that saving and loading data worked successfully.
- See [TESTING.md](TESTING.md) for the test coverage and manual verification checklist.

[View the successful GitHub Actions run](https://github.com/jaykumar-analyst/Student-Management-System/actions/workflows/tests.yml).

## Learning Outcomes

This project demonstrates modular Python development, input validation, exception handling, structured data management, JSON persistence, unit testing, and basic student result/report calculations.
