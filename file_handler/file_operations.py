import json
from models.student import Student

def save_students(students):
    data=[]
    for student in students:
        data.append({"Student ID":student.student_id,
                     "Name":student.name,
                     "Age":student.age,
                     "Department":student.department
                     })
    with open("data/students.json",'w') as file:
        json.dump(data,file,indent=4)

def load_students():
    students=[]
    with open("data/students.json",'r') as file:
        data=json.load(file)
        if not data:
            return []
        for student_data in data:
            student=Student(student_data["Student ID"],
                            student_data["Name"],
                            student_data["Age"],
                            student_data["Department"])
            students.append(student)
    return students