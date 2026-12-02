import subprocess
import sys
import unittest
from pathlib import Path


APP_FILE = Path(__file__).resolve().parents[1] / "student_management.py"


def run_app(user_input):
    return subprocess.run(
        [sys.executable, str(APP_FILE)],
        input=user_input,
        capture_output=True,
        text=True,
        timeout=5,
        check=False,
    )


class SystemTests(unittest.TestCase):
    def test_full_student_workflow(self):
        result = run_app("1\nAda Lovelace\nS-104\nPython\n2\nS-104\n88\n3\n4\n")
        self.assertEqual(result.returncode, 0)
        self.assertIn("Student added successfully.", result.stdout)
        self.assertIn("Grade added successfully.", result.stdout)
        self.assertIn("Average: 88.0", result.stdout)
        self.assertIn("Exiting program...", result.stdout)

    def test_invalid_menu_and_empty_display(self):
        result = run_app("x\n3\n4\n")
        self.assertIn("Invalid option. Please choose 1-4.", result.stdout)
        self.assertIn("No students registered.", result.stdout)

    def test_non_numeric_and_out_of_range_grades_are_retried(self):
        result = run_app("1\nAda\nS1\nPython\n2\nS1\nabc\n101\n0\n3\n4\n")
        self.assertIn("Please enter a valid number.", result.stdout)
        self.assertIn("Grade must be a number from 0 to 100.", result.stdout)
        self.assertIn("Grades: [0.0]", result.stdout)
        self.assertIn("Average: 0.0", result.stdout)

    def test_missing_student_id_shows_message_and_continues(self):
        result = run_app("2\nS404\n4\n")
        self.assertIn("Student not found.", result.stdout)
        self.assertIn("Exiting program...", result.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
