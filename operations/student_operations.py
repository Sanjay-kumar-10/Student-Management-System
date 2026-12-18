from models.student import Student
from file_handler.file_operations import save_students,load_students
from exceptions.student_exceptions import InvalidAgeError

students = load_students()

def add_student():
    student_id = get_new_student_id()
    name = input("Enter Student Name: ")
    age=get_valid_age()
    department = input("Enter department: ")

    student_details=Student(student_id,name,age,department)
    students.append(student_details)
    
    saved=save_students(students)
    if saved:
        print("Student added successfully.")
    else:
        students.remove(student_details)
        print("Unable to save Student data.")

def view_student():
    if not students:
        print("No student data found.")
        return
    
    for i in students:
        i.display_details()

def search_student(student_id):
    for i,student in enumerate(students):
        if student.student_id == student_id:
            return i,student
    return None,None

def update_student(student_id):
    student=search_student(student_id)[1]
    if not student:
        print("Student not found.")
        return
    old_name=student.name
    old_age=student.age
    old_dept=student.department

    name=input("Enter student name: ")
    age=get_valid_age()
    department=input("Enter department: ")
    student.name=name
    student.age=age
    student.department=department
    saved=save_students(students)
    if saved:
        print("Student data updated SuccessFully.")
    else:
        student.name=old_name
        student.age=old_age
        student.department=old_dept
        print("Student data is not updated.Restored old values.")

def delete_student(student_id):
    index,student=search_student(student_id)
    if student is None:
        print("No student found.")
        return 
    students.remove(student)
    saved=save_students(students)
    if saved:
        print("Student deleted successfully.")
    else:
        students.insert(index,student)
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

def get_new_student_id():
    while True:
        student_id=get_valid_student_id()
        duplicate=False
        for student in students:
            if(student.student_id==student_id):
                duplicate=True
                print("student already exists.")
                break
        if not duplicate:
            return student_id

def get_valid_student_id():
    while True:
        student_id=input("Enter the student ID: ").strip()

        if not student_id:
            print("student ID cannot be empty ,Enter Student ID")
            continue

        return student_id
