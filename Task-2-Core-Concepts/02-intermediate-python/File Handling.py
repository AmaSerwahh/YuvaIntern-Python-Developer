# File handling example

# Write the initial student record to a file
with open("student_record.txt", "w") as file:
    file.write("Name: Eugenia\n")
    file.write("Course: Computer Science\n")
    file.write("Level: 200\n")

print("Student record created successfully.")

# Read and display the student record
with open("student_record.txt", "r") as file:
    content = file.read()

print("\nStudent Record:")
print(content)

# Append additional information
with open("student_record.txt", "a") as file:
    file.write("Status: Active student\n")

print("Additional information added successfully.")

# Read the updated file
with open("student_record.txt", "r") as file:
    updated_content = file.read()

print("\nUpdated Student Record:")
print(updated_content)