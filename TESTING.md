# Student Management System — Testing Checklist

This checklist documents the main functional and validation tests for the console-based Student Management System.

## Test environment

- Language: Python 3
- Entry point: `main.py`
- Dependencies: Python standard library and the project's local modules
- Data storage: JSON-formatted file at `data/students.txt`

## Test cases

| ID | Feature | Test scenario | Expected result | Status |
|---|---|---|---|---|
| TC-01 | Main menu | Start `main.py` | Menu is displayed without an import error | Previously run successfully; not re-run for this checklist |
| TC-02 | Add student | Enter valid student details and a new ID | Student is added to the in-memory student list | To re-verify |
| TC-03 | Duplicate ID | Add a student using an existing ID | Duplicate ID is rejected | To re-verify |
| TC-04 | Age validation | Enter an age outside 16–60 or non-numeric input | Invalid age is rejected and requested again | To re-verify |
| TC-05 | Gender validation | Enter a value other than Male or Female | Invalid gender is rejected | To re-verify |
| TC-06 | Course validation | Enter a course not in the allowed course list | Invalid course is rejected | To re-verify |
| TC-07 | View students | Select View All Students | Registered students are displayed | To re-verify |
| TC-08 | Search student | Search using a valid ID, name, city, or course | Matching student record(s) are displayed | To re-verify |
| TC-09 | Update student | Update a student's valid field | The selected student's record is updated | To re-verify |
| TC-10 | Delete student | Confirm deletion of an existing student | The selected record is removed | To re-verify |
| TC-11 | Marks validation | Enter marks outside 0–100 or non-numeric input | Invalid marks are rejected | To re-verify |
| TC-12 | Generate result | Generate a result after entering marks | Total, percentage, and pass/fail status are displayed | To re-verify |
| TC-13 | Class report | Generate report when results exist | Class result statistics are displayed | To re-verify |
| TC-14 | Class summary | Generate summary | Total students and unique cities, courses, and genders are displayed | To re-verify |
| TC-15 | Save data | Save registered student records | Data is written to `data/students.txt` | To re-verify |
| TC-16 | Load data | Load previously saved records | Saved records are restored | To re-verify |
| TC-17 | Exit | Select option 0 | Program exits cleanly | To re-verify |

## Notes

- The developer previously reported that the program ran successfully. That historical result is recorded above; the full test suite has not been independently re-run as part of this documentation update.
- Tests marked **To re-verify** are planned checks, not claimed pass results.
- Test with sample records. Keep a backup of any existing `data/students.txt` before testing save or load behaviour.
- A future improvement is to automate repeatable checks with Python's `unittest` framework.
