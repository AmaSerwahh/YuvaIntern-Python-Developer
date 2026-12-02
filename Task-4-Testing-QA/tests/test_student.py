import unittest
from contextlib import redirect_stdout
from io import StringIO

from student_management import Student


class StudentTests(unittest.TestCase):
    def test_student_starts_with_no_grades_and_average_zero(self):
        student = Student("Ada", "S1", "Python")
        self.assertEqual(student.grades, [])
        self.assertEqual(student.calculate_average(), 0)

    def test_adds_regular_and_boundary_grades(self):
        student = Student("Ada", "S1", "Python")
        for grade in (80, 0, 100):
            student.add_grade(grade)
        self.assertEqual(student.grades, [80.0, 0.0, 100.0])

    def test_rejects_invalid_grades(self):
        student = Student("Ada", "S1", "Python")
        for grade in (-1, 101, float("nan"), float("inf"), True, "abc"):
            with self.subTest(grade=grade):
                with self.assertRaises(ValueError):
                    student.add_grade(grade)
        self.assertEqual(student.grades, [])

    def test_average_for_multiple_decimal_grades(self):
        student = Student("Ada", "S1", "Python")
        student.add_grade(75.5)
        student.add_grade(84.5)
        self.assertEqual(student.calculate_average(), 80)

    def test_display_info_for_student_with_and_without_grades(self):
        student = Student("Ada", "S1", "Python")
        output = StringIO()
        with redirect_stdout(output):
            student.display_info()
        self.assertIn("Grades: No grades recorded", output.getvalue())

        student.add_grade(82.25)
        output = StringIO()
        with redirect_stdout(output):
            student.display_info()
        self.assertIn("Average: 82.25", output.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=2)
