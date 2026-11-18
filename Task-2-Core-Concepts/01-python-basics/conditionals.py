score = int(input("Enter your score: "))

if score < 0 or score > 100:
    print("Invalid score.")
    print("Please enter a score between 0 and 100.")

elif score >= 80:
    grade = "A"
    print("Grade:", grade)

elif score >= 70:
    grade = "B"
    print("Grade:", grade)

elif score >= 60:
    grade = "C"
    print("Grade:", grade)

elif score >= 50:
    grade = "D"
    print("Grade:", grade)

else:
    grade = "F"
    print("Grade:", grade)