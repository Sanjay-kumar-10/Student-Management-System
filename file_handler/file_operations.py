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
    try:
        with open("data/students.json",'w') as file:
            json.dump(data,file,indent=4)
        return True
    except PermissionError:
        print("Permission denied. Cannot save student data.")
        return False
    except OSError:
        print("An error occured while saving the student record inside the json file.")
        return False

def load_students():
    students=[]
    try:
        with open("data/students.json",'r') as file:
            data=json.load(file)
    except FileNotFoundError:
        print("file does not exists.")
        return []
    except json.JSONDecodeError:
        print("JSON file contains invalid data or invalid syntax,update it.")
        return []
    if not data:
        return []
    
    for student_data in data:
        if not isinstance(student_data,dict):
            print("Invalid student record inserted ,so modify the json file,but still you can retrieve only correct data.")
            continue
        try:
            student=Student(student_data["Student ID"],
                            student_data["Name"],
                            student_data["Age"],
                            student_data["Department"])
            students.append(student)
        except KeyError:
            print("Student Record contains a missing value")

    return students