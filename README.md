## Development Environment

- Operating System: Windows 11
- Programming Language: Python
- Python Version: Python 3.13.0
- Code Editor/IDE: PyCharm
- Version Control: Git
- Repository Hosting: GitHub

## Task 1

This task covers the setup of the Python development environment, Git and GitHub configuration, project structure, and a simple Hello World Python program.

### Hello World

The Hello World program is located in:

`Task-1-Fundamentals-Setup/hello_world.py`

It prints:

Hello, World!

# Task 2: Core Concepts and Skills

## Overview
This folder contains the Python programming exercises and practical implementations completed during Task 2 of the YuvaIntern Python Developer Internship.

The task focused on strengthening fundamental and intermediate Python programming skills through hands-on practice.

## Topics Covered

### 1. Python Basics
- Variables and Data Types
- Operators
- Conditional Statements
- Loops
- Collections
- Functions

### 2. Intermediate Python
- Exception Handling
- File Handling
- Modules and Packages
- List and Dictionary Comprehensions
- Object-Oriented Programming (OOP)

### 3. Practical Exercises
- Student Grade Manager
- File-Based Contact Book
- OOP Student Management System

## Tools and Technologies
- Python 3
- PyCharm
- Colorama
- Git and GitHub

## Key Learning Outcomes
Through this task, I gained practical experience in writing Python programs, organizing code, handling errors, working with files, using external packages, implementing classes and objects, validating user input, and debugging.


# Task 3: Practical Project

The Student Portal is a Flask web application for registering student profiles and viewing saved records. It uses MySQL through Flask-MySQLdb and accepts a student image upload with each registration.

The application provides a landing page (`/`), a registration form (`/portal_form`), a student list (`/index`), and a student details page (`/details/<record_id>`). Its database settings are read from environment variables. Keep the local `.env` file private and use Render's environment settings for production credentials.

The application folder includes a dedicated README with installation steps, the expected MySQL table schema, environment variable names, and Render commands: `Task-3-Practical-Project/README.md`.

The Render service has previously been available at [yuvaintern-python-developer.onrender.com](https://yuvaintern-python-developer.onrender.com/). The database-backed workflow requires a reachable MySQL server and matching production environment variables. Uploaded images are currently stored in the app's local `static/student_uploads/` folder, so durable hosted storage still needs to be configured.

## Features

- Landing page with a link to the student form
- Student registration form with image upload
- Student list page at `/index`
- Student details page at `/details/<record_id>`
- MySQL insert and select queries for student records
- Basic image extension checks for JPG, JPEG, PNG, GIF, and WEBP files

## Requirements

- Python 3.10 or newer
- MySQL server and a database user with permission to create and update records
- Packages listed in `requirements.txt`
# Task 4: Testing and Quality Assurance

This beginner-level project tests the OOP Student Management System from Task 2. The original program is preserved in `baseline/`. The Task 4 copy adds validation and automated tests while keeping the class, list, function, and menu structure easy to follow.

## Run the application

From this folder, run:

```bash
python student_management.py
```

## Run the tests

Run the unit, integration, and system tests with Python’s built-in `unittest`:

```bash
python -m unittest discover -s tests -v
```

The latest recorded run passed 13 tests. See `evidence/test_run.txt` for the output.

## Run the performance check

```bash
python performance_check.py
```

This measures repeated searches in a list of 10,000 student records. The timing is a small local measurement and may vary between computers.

## Project files

- `student_management.py` — Task 4 application.
- `baseline/` — preserved Task 2 program.
- `tests/` — unit, integration, and system tests.
- `test_cases/test_cases.csv` — test scenarios and recorded results.
- `evidence/` — test output, timing results, review notes, and screenshots.
- `Task4_Testing_QA_Report.docx` — final Task 4 report.

## Evidence note

The screenshots show actual PyCharm and program runs. The invalid-grade screenshot records the behavior before the nonnumeric input message was improved; the updated tests verify the fix. No peer review or test result is claimed unless it was actually performed.