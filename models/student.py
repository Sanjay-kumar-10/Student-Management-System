class Student:
    def __init__(self,student_id,name,age,department):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.department = department

    def display_details(self):
        print("Student ID: ",self.student_id)
        print("Name: ",self.name)
        print("Age: ",self.age)
        print("Department: ",self.department)
        print("\n")

