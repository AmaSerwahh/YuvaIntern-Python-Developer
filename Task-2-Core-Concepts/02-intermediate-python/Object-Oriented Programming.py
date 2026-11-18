# Object-Oriented Programming example

# Create a Student class
class Student:
    # Constructor
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    # Method to introduce the student
    def introduce(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)

    # Method to show what the student is studying
    def study(self):
        print(self.name, "is studying", self.course)


# Create two Student objects
student1 = Student("Eugenia", 20, "Computer Science")
student2 = Student("Ama", 21, "Computer Science")

# Display information for the first student
print("Student 1:")
student1.introduce()
student1.study()

print()

# Display information for the second student
print("Student 2:")
student2.introduce()
student2.study()