# Function to determine a student's grade
def calculate_grade(score):
    if score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 50:
        return "D"
    else:
        return "F"

# List to store student records
students = []

# Get the number of students
while True:
    try:
        number_of_students = int(input("How many students do you want to enter? "))

        if number_of_students <= 0:
            print("Please enter a number greater than 0.")
        else:
            break

    except ValueError:
        print("Please enter a valid number.")

# Collect student information
for i in range(number_of_students):
    print(f"\nStudent {i + 1}")

    name = input("Enter student name: ")

    # Validate the score
    while True:
        try:
            score = float(input("Enter score: "))

            if score < 0 or score > 100:
                print("Invalid score. Please enter a score between 0 and 100.")
            else:
                break

        except ValueError:
            print("Invalid input. Please enter a numeric score.")

    # Create a dictionary for the student
    student = {
        "name": name,
        "score": score,
        "grade": calculate_grade(score)
    }

    # Add the dictionary to the list
    students.append(student)


# Display the final results
print("\nStudent Results")

for student in students:
    print(
        f"{student['name']} - "
        f"{student['score']} - "
        f"Grade {student['grade']}"
    )