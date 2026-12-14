# Student Management System — Testing Guide

## Test environment

- Python 3
- Entry point: `main.py`
- Test framework: Python standard-library `unittest`
- Data storage: JSON file at `data/students.txt`

## Run automated tests

From the project directory, run:

```bash
python -m unittest -v
```

The automated test file is `test_student_management.py`.

## Automated test coverage

| Area | Scenario | Result |
|---|---|---|
| City validation | Reject blank city names | Passed |
| City validation | Reject city names containing digits | Passed |
| City validation | Normalize spaces and capitalization | Passed |
| Marks validation | Accept 0 and 100; reject values outside the range | Passed |
| Result calculation | Calculate total, percentage, and PASS for complete marks | Passed |
| Result calculation | Return FAIL when any subject is below 40 | Passed |
| Result calculation | Reject incomplete subject marks | Passed |
| Result calculation | Reject marks outside 0–100 | Passed |\n| Student CRUD | Add a student record | Passed |\n| Student CRUD | Update a student name | Passed |\n| Student CRUD | Delete a student record | Passed |\n| Data persistence | Save and reload JSON student records | Passed |

**Automated result:** 12 tests passed on GitHub Actions using Python 3.12.

[View the successful GitHub Actions run](https://github.com/jaykumar-analyst/Student-Management-System/actions/workflows/tests.yml).

## Manual application checklist

The following manual checks were confirmed by the project owner after running the application.

| Feature | Verification | Result |
|---|---|---|
| Main menu | Application starts and displays the menu | Passed |
| Add student | Add a student record | Passed |
| View students | Display saved student records | Passed |
| Search student | Search student records | Passed |
| Update student | Update student details | Passed |
| Delete student | Delete a student record | Passed |
| Marks | Enter marks for the five subjects | Passed |
| Result | Generate an individual result | Passed |
| Class report | Generate the class performance report | Passed |
| Class summary | Generate the student summary | Passed |
| Save data | Save student records to `data/students.txt` | Passed |
| Load data | Load records from `data/students.txt` | Passed |
| Exit | Exit the application using option 0 | Passed |

## Screenshot evidence

Application screenshots are available in the [images folder](images/). The README includes a screenshot gallery.

## Notes

- The automated unit tests check validation and result-calculation logic. They do not replace interactive end-to-end testing.
- Manual menu and save/load checks above are based on the project owner's confirmation.
- Use sample records when testing. Back up any important local `data/students.txt` file before testing save/load behaviour.
