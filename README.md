# Student Management and Performance Analytics System

A Python-based Student Management System developed to manage student information through CRUD operations. The project initially uses JSON file handling for data persistence and later integrates MySQL as a relational database.

This project is being developed step by step to strengthen my Python programming, database management, backend development, and data analytics skills.

## Project Objectives

- Understand and implement Object-Oriented Programming using Python.
- Build a structured application using Python modules and packages.
- Implement CRUD operations for student management.
- Handle user inputs and exceptions effectively.
- Understand file handling and JSON serialization.
- Integrate Python with a MySQL database.
- Retrieve, insert, update, and delete records using SQL queries.
- Apply data analytics using NumPy and Pandas in the upcoming development stages.

## Technologies Used

| Technology             | Purpose                         |
| ---------------------- | ------------------------------- |
| Python                 | Application development         |
| MySQL                  | Relational database management  |
| MySQL Connector/Python | Python–MySQL connectivity       |
| JSON                   | Initial data persistence        |
| python-dotenv          | Environment variable management |
| Git                    | Version control                 |
| GitHub                 | Source code management          |

## Features Implemented

### 1. Student Management

- Add new student records.
- View all student records.
- Search students using Student ID.
- Update existing student information.
- Delete student records.

### 2. Input Validation

- Validate menu choices.
- Prevent empty student IDs.
- Validate student age.
- Handle invalid numerical inputs.
- Prevent duplicate student IDs.

### 3. Exception Handling

- Handle invalid user inputs.
- Implement custom exceptions.
- Handle file-related errors during the initial JSON implementation.
- Handle database connection and query errors.

### 4. Database Integration

- Establish a connection between Python and MySQL.
- Execute parameterized SQL queries.
- Implement database CRUD operations.
- Retrieve records using `fetchone()` and `fetchall()`.
- Manage database transactions using `commit()`.
- Manage database resources using `finally`.
- Verify data persistence after restarting the application.

### 5. Credential Management

- Store database credentials in a local `.env` file.
- Load environment variables using `python-dotenv`.
- Use `.gitignore` to prevent private credentials from being pushed to GitHub.
- Provide `.env.example` as a configuration template.

## Project Structure

```text
Student Management System/
│
├── database/
│   ├── __init__.py
│   ├── connection.py
│   └── student_queries.py
│
├── models/
│   ├── __init__.py
│   └── student.py
│
├── operations/
│   ├── __init__.py
│   └── student_operations.py
│
├── exceptions/
│   ├── __init__.py
│   └── student_exceptions.py
│
├── file_handler/
│   ├── __init__.py
│   └── file_operations.py
│
├── data/
│   └── students.json
│
├── .env.example
├── .gitignore
├── main.py
└── README.md
```

**Note:** The `file_handler` and `data` directories belong to the initial JSON-based implementation. MySQL is now used for the application's primary student data persistence. These legacy modules can be removed after confirming that no active code depends on them.

## Database Configuration

This project uses MySQL as its primary database.

### 1. Create the Database

```sql
CREATE DATABASE student_management;
```

### 2. Create the Students Table

```sql
USE student_management;

CREATE TABLE students (
    student_id VARCHAR(20) PRIMARY KEY,
    name VARCHAR(50),
    age INT,
    department VARCHAR(100)
);
```

### 3. Configure Environment Variables

Create a `.env` file in the project root directory.

```env
DB_HOST=localhost
DB_USER=your_database_username
DB_PASSWORD=your_database_password
DB_NAME=student_management
```

Replace the placeholder values with your own MySQL credentials.

The `.env` file should never be uploaded to GitHub.

The `.env.example` file provides a template:

```env
DB_HOST=your_database_host
DB_USER=your_database_username
DB_PASSWORD=your_database_password
DB_NAME=your_database_name
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Sanjay-kumar-10/Student-Management-System
```

### 2. Navigate to the Project Directory

```bash
cd "Student Management System"
```

### 3. Install Required Packages

```bash
pip install mysql-connector-python python-dotenv
```

### 4. Configure MySQL

- Install and start MySQL Server.
- Create the `student_management` database.
- Create the `students` table.
- Configure your local `.env` file.

### 5. Run the Application

```bash
python main.py
```

## Development Journey

The project is developed incrementally, with each stage focusing on understanding and implementing a particular set of concepts.

| Development Stage | Concepts Implemented                                 | Status    |
| ----------------- | ---------------------------------------------------- | --------- |
| Day 1–2           | Python fundamentals, OOP and project structure       | Completed |
| Day 3–4           | Student CRUD operations and JSON file handling       | Completed |
| Day 5             | Input validation and exception handling              | Completed |
| Day 6             | MySQL fundamentals and Python connectivity           | Completed |
| Day 7             | MySQL CRUD integration with the existing application | Completed |
| Day 8–9           | NumPy, Pandas and student performance analytics      | Upcoming  |
| Day 10–11         | Flask web application                                | Upcoming  |
| Day 12–13         | Dashboard, visualizations and security improvements  | Upcoming  |
| Day 14            | Testing, documentation and portfolio preparation     | Upcoming  |

### Migration from JSON to MySQL

The application was initially developed using Python file handling and JSON to store student information.

As the project evolved, MySQL was introduced as the primary persistence layer.

This development process provided practical experience with both file-based storage and relational database management.

## Learning Outcomes (Up to Day 7)

Through this project, I have gained practical experience in:

- Python Object-Oriented Programming.
- Functions, modules and packages.
- File handling and JSON serialization.
- Input validation and custom exception handling.
- CRUD application development.
- SQL queries and relational databases.
- Python–MySQL integration.
- Parameterized queries and database transactions.
- Database connection and resource management.
- Environment variables and credential protection.
- Git and GitHub version control.

## Future Enhancements

The project is still under development. Planned improvements include:

- Student performance analysis using NumPy and Pandas.
- Calculation of average marks and performance indicators.
- Flask-based web application.
- Interactive student management interface.
- Performance dashboard with charts and visualizations.
- Improved database security and application testing.

## Project Status

**Current Progress: Day 7 Completed**

The Python application is integrated with MySQL and supports student CRUD operations with persistent database storage.

Further development will focus on student performance analytics and web-based application development.

---

**Developed as a learning project using Python and MySQL.**
