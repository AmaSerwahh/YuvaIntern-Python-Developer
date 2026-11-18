class Student:
    def __init__(self, name, student_id, course):
        self.name = name
        self.student_id = student_id
        self.course = course
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade)

    def calculate_average(self):
        if len(self.grades) == 0:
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


# List to store students
students = []


# Function to add a student
def add_student():
    name = input("Enter student name: ")
    student_id = input("Enter student ID: ")
    course = input("Enter course: ")

    student = Student(name, student_id, course)
    students.append(student)

    print("Student added successfully.")


# Function to add a grade
def add_grade():
    student_id = input("Enter student ID: ")

    for student in students:
        if student.student_id == student_id:

            while True:
                try:
                    grade = float(input("Enter grade: "))

                    if grade < 0 or grade > 100:
                        print("Grade must be between 0 and 100.")
                    else:
                        student.add_grade(grade)
                        print("Grade added successfully.")
                        break

                except ValueError:
                    print("Please enter a valid number.")

            return

    print("Student not found.")


# Function to display all students
def display_students():
    if not students:
        print("No students registered.")
        return

    for student in students:
        student.display_info()


# Main menu
while True:
    print("\nStudent Management System")
    print("1. Add Student")
    print("2. Add Grade")
    print("3. Display Students")
    print("4. Exit")

    choice = input("Choose an option: ")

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