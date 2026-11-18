# List comprehension: squares of numbers 1-10
squares = [number ** 2 for number in range(1, 11)]

print("Squares:", squares)


# Conditional list comprehension: even numbers from 1-20
even_numbers = [number for number in range(1, 21) if number % 2 == 0]

print("Even numbers:", even_numbers)


# Dictionary comprehension: numbers and their squares
square_dictionary = {number: number ** 2 for number in range(1, 6)}

print("Square dictionary:", square_dictionary)