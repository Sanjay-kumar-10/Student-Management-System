# Student Management System

## About the Project

The Student Management System is a Python-based application designed to manage student records. It allows users to add, view, search, update, and delete student information.

The project uses Object-Oriented Programming (OOP) and JSON file handling to store student records permanently, even after the application is closed.

## Features

### Implemented
- Add new student records.
- View all student records.
- Search students using Student ID.
- Update student information.
- Delete student records.
- Prevent duplicate Student IDs.
- Store student records in a JSON file.
- Automatically load previously saved records when the application starts.
- Maintain data even after restarting the application.
- Exception handling and input validation.

### Technologies Used
- Python
- Object-Oriented Programming (OOP)
- JSON
- File Handling
- Exception Handling

## Project Structure

```text
Student Management System/
│
├── main.py
│
├── models/
│   ├── __init__.py
│   └── student.py
│
├── operations/
│   ├── __init__.py
│   └── student_operations.py
│
├── file_handler/
│   ├── __init__.py
│   └── file_operations.py
│
├── data/
│   └── students.json
│
├── exceptions/
│   ├── __init__.py
│   └── student_exceptions.py
│
└── README.md
```

## How to Run

1. Clone this repository.
2. Open the project folder in VS Code.
3. Open the terminal in the project root directory.
4. Run:

```bash
python main.py
```

## Learning Objectives

This project is being developed to strengthen practical knowledge of:

- Python fundamentals
- Classes and objects
- Modular programming
- CRUD operations
- File handling
- JSON serialization and deserialization
- Exception handling and input validation.

## Future Improvements

- MySQL database integration.
- Student academic performance management.
- Data analysis using Pandas and NumPy.
- Web-based dashboard using Flask and responsive frontend technologies.

---

**Project Status:** Under Development
