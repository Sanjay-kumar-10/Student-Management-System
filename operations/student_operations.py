from models.student import Student
from exceptions.student_exceptions import InvalidAgeError
from database.student_queries import add_student as insert_student,view_students,search_student as search,update_student as update,delete_student as delete

def add_student():
    student_id = get_valid_student_id()
    name = input("Enter Student Name: ")
    age=get_valid_age()
    department = input("Enter department: ")

    student_details=Student(student_id,name,age,department)

    saved=insert_student(student_details)
    if saved:
        print("Student added successfully.")
    else:
        print("Unable to save Student data.")

def view_student():
    students=view_students()
    if not students:
        print("No student data found.")
        return
    for student_id,name,age,department in students:
        student=Student(student_id,name,age,department)
        student.display_details()

def search_student(student_id):
    student=search(student_id)
    if not student:
        return None
    return student

def update_student(student_id):
    search=search_student(student_id)
    if not search:
        print("Student not found.")
        return
    name=input("Enter student name: ")
    age=get_valid_age()
    department=input("Enter department: ")
    student=Student(student_id,name,age,department)
    saved=update(student)
    if saved:
        print("Student data updated SuccessFully.")
    else:
        print("Student data is not updated.Restored old values.")

def delete_student(student_id):
    saved=delete(student_id)
    if saved:
        print("Student deleted successfully.")
    else:
        print("Student data deletion failed.")

def get_valid_age():
    while True:
        try:
            age = int(input("Enter Student Age: "))
            if(age<=0):
                raise InvalidAgeError("Age cannot be less than 1.")
            return age
        except ValueError:
            print("Invalid Age! Please enter a number.")
        except InvalidAgeError as e:
            print(e)

def get_valid_student_id():
    while True:
        student_id=input("Enter the student ID: ").strip()

        if not student_id:
            print("student ID cannot be empty ,Enter Student ID")
            continue

        return student_id
