import contextlib
import io
import os
import tempfile
import unittest
from unittest.mock import patch

import file_manager
import student
import validators
from result import calculate_result, REQUIRED_SUBJECTS


class ValidatorTests(unittest.TestCase):
    def test_city_rejects_blank(self):
        self.assertIsNone(validators.validate_city("   "))

    def test_city_rejects_digits(self):
        self.assertIsNone(validators.validate_city("Surat2"))

    def test_city_normalizes_whitespace_and_case(self):
        self.assertEqual(validators.validate_city("  nAvSaRi  "), "Navsari")

    def test_marks_range(self):
        self.assertEqual(validators.validate_marks("100"), 100)
        self.assertEqual(validators.validate_marks("0"), 0)
        self.assertIsNone(validators.validate_marks("101"))
        self.assertIsNone(validators.validate_marks("-1"))


class ResultTests(unittest.TestCase):
    def test_complete_marks_calculate_result(self):
        marks = {subject: 80 for subject in REQUIRED_SUBJECTS}
        self.assertEqual(calculate_result(marks), {
            "total": 400, "percentage": 80.0, "status": "PASS"
        })

    def test_one_failed_subject_fails_student(self):
        marks = {subject: 80 for subject in REQUIRED_SUBJECTS}
        marks["SQL"] = 39
        self.assertEqual(calculate_result(marks)["status"], "FAIL")

    def test_incomplete_marks_are_rejected(self):
        with self.assertRaises(ValueError):
            calculate_result({"Python": 90})

    def test_out_of_range_marks_are_rejected(self):
        marks = {subject: 80 for subject in REQUIRED_SUBJECTS}
        marks["Excel"] = 101
        with self.assertRaises(ValueError):
            calculate_result(marks)


class StudentCrudTests(unittest.TestCase):
    def setUp(self):
        self.original_db = student.student_db
        student.student_db = []

    def tearDown(self):
        student.student_db = self.original_db

    def test_add_student(self):
        answers = ["1", "101", "Alice", "20", "Female", "Navsari", "Python"]
        with patch("builtins.input", side_effect=answers), contextlib.redirect_stdout(io.StringIO()):
            student.run_add_student()
        self.assertEqual(len(student.student_db), 1)
        self.assertEqual(student.student_db[0]["student ID"], 101)
        self.assertEqual(student.student_db[0]["name"], "Alice")

    def test_update_student_name(self):
        student.student_db.append({
            "student ID": 101, "name": "Alice", "age": 20,
            "gender": "Female", "city": "Navsari", "course": "Python",
            "marks": {}, "result": {}
        })
        answers = ["101", "1", "Alicia"]
        with patch("builtins.input", side_effect=answers), contextlib.redirect_stdout(io.StringIO()):
            student.run_update_student()
        self.assertEqual(student.student_db[0]["name"], "Alicia")

    def test_delete_student(self):
        student.student_db.append({
            "student ID": 101, "name": "Alice", "age": 20,
            "gender": "Female", "city": "Navsari", "course": "Python",
            "marks": {}, "result": {}
        })
        with patch("builtins.input", side_effect=["101", "yes"]), contextlib.redirect_stdout(io.StringIO()):
            student.run_delete_student()
        self.assertEqual(student.student_db, [])


class PersistenceTests(unittest.TestCase):
    def test_save_and_load_data(self):
        records = [{"student ID": 101, "name": "Alice", "marks": {}, "result": {}}]
        old_cwd = os.getcwd()
        with tempfile.TemporaryDirectory() as temp_dir:
            try:
                os.chdir(temp_dir)
                with contextlib.redirect_stdout(io.StringIO()):
                    file_manager.save_data(records)
                    loaded = file_manager.load_data()
                self.assertEqual(loaded, records)
                self.assertTrue(os.path.exists("data/students.txt"))
            finally:
                os.chdir(old_cwd)


if __name__ == "__main__":
    unittest.main()
