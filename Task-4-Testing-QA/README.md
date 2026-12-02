# YuvaIntern Task 4 Testing and Quality Assurance

This beginner-level project tests a small Student Management System based on the Task 2 OOP exercise. `baseline/` keeps a copy of the supplied original code. The tested version is `student_management.py`; it keeps the original class, list, menu, and function approach, with checks added for valid student details, duplicate IDs, and grades from 0 to 100.

## Run the program

Use Python 3 and run `python student_management.py`.

## Run the tests

From this folder, run `python -m unittest discover -s tests -v`. The tests use Python's built-in `unittest` and cover class behavior, component integration, and scripted full-program workflows.

## Run the timing check

Run `python performance_check.py`. It measures five list scans to find the last of 10,000 student records and calculates that student's average. The timing is a small local observation and may vary between computers; it is not a benchmark of production capacity.

## Project map

- `student_management.py` — beginner-friendly application under test.
- `baseline/` — supplied Task 2 program retained for comparison.
- `tests/` — unit, integration, and subprocess system tests.
- `test_cases/test_cases.csv` — actual test case outcomes from this run.
- `evidence/` — captured console output, review notes, and debugging record.
- `performance_check.py` — simple reproducible timing script.
- `Task4_Testing_QA_Report.docx` — report, created after test and visual evidence are reviewed.

## Evidence integrity

Test results are recorded from actual executions. No independent peer review is claimed. Screenshots must show the live application or IDE; no generated mock screenshots are used.
