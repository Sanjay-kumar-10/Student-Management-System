from models.student import Student
from file_handler.file_operations import save_students,load_students

students = load_students()

def add_student():
    student_id = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    age = int(input("Enter Student Age: "))
    department = input("Enter department: ")

    for student in students:
        if(student.student_id==student_id):
            print("student already exists.")
            return
    
    student_details=Student(student_id,name,age,department)
    students.append(student_details)
    print("Student added successfully.")

    save_students(students)

def view_student():
    if not students:
        print("No student data found.")
        return
    
    for i in students:
        i.display_details()

def search_student(student_id):
    for i in students:
        if i.student_id == student_id:
            return i
    return None

def update_student(student_id,name,age,department):
    student=search_student(student_id)

    if student is not None:
        student.name=name
        student.age=age
        student.department=department

        save_students(students)
        print("Student data updated SuccessFully.")
    else:
        print("Student not Found.")

def delete_student(student_id):
    student =search_student(student_id)
    if student is not None:
        students.remove(student)
        save_students(students)
        print("Student deleted successfully.")
    else:
        print("No student found.")