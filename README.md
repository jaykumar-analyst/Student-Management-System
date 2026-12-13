# Student Management System

A menu-driven Student Management System built with Python. The application helps manage student records, academic marks, individual results, and class reports through a simple command-line interface.

## Project Overview

This project demonstrates how Python can be used to build a modular, file-based student management application. Student information and academic records can be managed through the application menu and saved locally in JSON format.

## Features

- Add student records with input validation and unique student IDs.
- View all registered student records.
- Search students by ID, name, city, or course.
- Update student details.
- Delete student records with confirmation.
- Enter marks for Python, SQL, Excel, Power BI, and Statistics.
- Generate an individual student's total, percentage, and pass/fail status.
- Generate class reports with average, highest, and lowest percentages.
- Display class summaries, including student counts, cities, courses, and genders.
- Save and load student records using local JSON-based file storage.

## Technologies Used

- Python 3
- JSON
- File handling
- Functions and modules
- Input validation
- Exception handling

## Project Structure

```text
Student-Management-System/
├── main.py
├── student.py
├── validators.py
├── result.py
├── report.py
├── file_manager.py
├── README.md
└── TESTING.md
```

## File Description

| File | Description |
|---|---|
| `main.py` | Main menu and application flow |
| `student.py` | Student record operations and marks entry |
| `validators.py` | Input validation functions |
| `result.py` | Individual result calculations |
| `report.py` | Class reports and summaries |
| `file_manager.py` | Saving and loading student data |
| `TESTING.md` | Manual testing checklist and test status |

## Requirements

- Python 3.x
- No third-party packages are required.

## How to Run

1. Download or clone this repository.
2. Open a terminal in the `Student-Management-System` folder.
3. Run the application:

```bash
python main.py
```

4. Follow the on-screen menu options.

## Data Storage

The application saves student records locally in JSON format at:

```text
data/students.txt
```

The data file is created locally when the application saves records. Use the application's save and load menu options to manage stored data.

## Testing

The project includes a separate [TESTING.md](TESTING.md) checklist with 17 test cases covering student registration, validation, record management, marks and results, reports, and data storage.

**Testing status:** The developer has previously run the application successfully. The current GitHub version has not yet been re-tested, so the checklist remains to be verified against this version.

## Learning Outcomes

This project demonstrates practical use of:

- Modular Python programming
- Functions and separation of responsibilities
- Input validation and exception handling
- JSON data handling
- File read/write operations
- Building a menu-driven command-line application

## Project Status

- Core application files: organized in the project folder.
- Project documentation: README and testing checklist prepared.
- Current-version testing: pending.

---

**Developed as a Python programming project.**
