"""Beginner-level student management app for YuvaIntern Task 4."""

from math import isfinite


class Student:
    def __init__(self, name, student_id, course):
        self.name = name.strip()
        self.student_id = student_id.strip()
        self.course = course.strip()
        self.grades = []

    def add_grade(self, grade):
        """Save a grade only when it is a finite number from 0 to 100."""
        if isinstance(grade, bool):
            raise ValueError("Grade must be a number from 0 to 100.")

        try:
            grade = float(grade)
        except (TypeError, ValueError):
            raise ValueError("Grade must be a number from 0 to 100.") from None

        if not isfinite(grade) or grade < 0 or grade > 100:
            raise ValueError("Grade must be a number from 0 to 100.")

        self.grades.append(grade)

    def calculate_average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def display_info(self):
        print("\nStudent Information")
        print("Name:", self.name)
        print("Student ID:", self.student_id)
        print("Course:", self.course)

        if self.grades:
            print("Grades:", self.grades)
            print("Average:", round(self.calculate_average(), 2))
        else:
            print("Grades: No grades recorded")


# A list keeps the collection easy to understand for a beginner.
students = []


def find_student(student_id):
    """Return the first student with this ID, or None when not found."""
    for student in students:
        if student.student_id == student_id.strip():
            return student
    return None


def add_student():
    name = input("Enter student name: ").strip()
    student_id = input("Enter student ID: ").strip()
    course = input("Enter course: ").strip()

    if not name or not student_id or not course:
        print("Name, student ID, and course are required.")
        return

    if find_student(student_id):
        print("That student ID is already registered.")
        return

    students.append(Student(name, student_id, course))
    print("Student added successfully.")


def add_grade():
    student_id = input("Enter student ID: ").strip()
    student = find_student(student_id)

    if student is None:
        print("Student not found.")
        return

    while True:
        try:
            grade_text = input("Enter grade: ")
            try:
                grade = float(grade_text)
            except ValueError:
                print("Please enter a valid number.")
                continue

            student.add_grade(grade)
            print("Grade added successfully.")
            return
        except ValueError as error:
            print(error)


def display_students():
    if not students:
        print("No students registered.")
        return

    for student in students:
        student.display_info()


def run_program():
    while True:
        print("\nStudent Management System")
        print("1. Add Student")
        print("2. Add Grade")
        print("3. Display Students")
        print("4. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            add_grade()
        elif choice == "3":
            display_students()
        elif choice == "4":
            print("Exiting program...")
            break
        else:
            print("Invalid option. Please choose 1-4.")


if __name__ == "__main__":
    run_program()
