"""Small timing exercise for Task 4; results depend on the computer used."""

from statistics import median
from time import perf_counter

from student_management import Student


def main():
    students = [Student(f"Student {number}", f"ID-{number}", "Python")
                for number in range(10000)]
    for student in students:
        student.add_grade(80)

    durations = []
    for _ in range(5):
        start = perf_counter()
        found = None
        for student in students:
            if student.student_id == "ID-9999":
                found = student
                break
        if found is None:
            raise RuntimeError("Expected student was not found")
        found.calculate_average()
        durations.append(perf_counter() - start)

    print("Records: 10,000")
    print("Repeated lookups: 5")
    print("Lookup strategy: scan the list from the beginning")
    print("Times in milliseconds:", [round(value * 1000, 3) for value in durations])
    print("Median milliseconds:", round(median(durations) * 1000, 3))
    print("This is a small local measurement, not a guarantee for other computers.")


if __name__ == "__main__":
    main()
