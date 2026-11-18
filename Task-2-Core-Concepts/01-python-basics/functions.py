# Function to calculate the average of three scores
def calculate_average(score1, score2, score3):
    average = (score1 + score2 + score3) / 3
    return average


# Function to determine the grade
def calculate_grade(average):
    if average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


# Get scores from the user
score1 = float(input("Enter first score: "))
score2 = float(input("Enter second score: "))
score3 = float(input("Enter third score: "))

# Call the function and store the returned average
average = calculate_average(score1, score2, score3)

# Call the grade function using the returned average
grade = calculate_grade(average)

# Display the results
print("Average:", round(average, 2))
print("Grade:", grade)