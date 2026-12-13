import unittest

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


if __name__ == "__main__":
    unittest.main()
