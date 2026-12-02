import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

import student_management as app


class IntegrationTests(unittest.TestCase):
    def setUp(self):
        app.students.clear()

    def test_register_add_grade_and_display_same_student(self):
        with patch("builtins.input", side_effect=["Ada Lovelace", "S-104", "Python"]):
            app.add_student()
        with patch("builtins.input", side_effect=["S-104", "88"]):
            app.add_grade()

        output = StringIO()
        with redirect_stdout(output):
            app.display_students()

        self.assertEqual(len(app.students), 1)
        self.assertEqual(app.students[0].grades, [88.0])
        self.assertIn("Name: Ada Lovelace", output.getvalue())
        self.assertIn("Average: 88.0", output.getvalue())

    def test_bad_grade_is_retried_and_only_valid_grade_is_saved(self):
        app.students.append(app.Student("Ada", "S1", "Python"))
        output = StringIO()
        with patch("builtins.input", side_effect=["S1", "abc", "101", "90"]):
            with redirect_stdout(output):
                app.add_grade()
        self.assertEqual(app.students[0].grades, [90.0])
        self.assertIn("Please enter a valid number.", output.getvalue())
        self.assertIn("Grade must be a number from 0 to 100.", output.getvalue())

    def test_unknown_id_and_duplicate_id_are_handled(self):
        app.students.append(app.Student("Ada", "S1", "Python"))
        output = StringIO()
        with patch("builtins.input", side_effect=["S404", "Grace", "S1", "Math"]):
            with redirect_stdout(output):
                app.add_grade()
                app.add_student()
        self.assertIn("Student not found.", output.getvalue())
        self.assertIn("already registered", output.getvalue())
        self.assertEqual(len(app.students), 1)

    def test_display_empty_list(self):
        output = StringIO()
        with redirect_stdout(output):
            app.display_students()
        self.assertIn("No students registered.", output.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=2)
