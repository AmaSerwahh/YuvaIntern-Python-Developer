# Exception handling example: division calculator

try:
    first_number = float(input("Enter the first number: "))
    second_number = float(input("Enter the second number: "))

    result = round(first_number / second_number, 2)

except ValueError:
    print("Error: Please enter valid numbers.")

except ZeroDivisionError:
    print("Error: Cannot divide by zero.")

else:
    print("Result:", result)
    print("Division completed successfully.")

finally:
    print("Program finished.")