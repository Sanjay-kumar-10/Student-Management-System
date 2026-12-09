from operations.student_operations import add_student,search_student,view_student,update_student,delete_student

while True:
    print("=====Student Management System======")
    print("1. Add student\n2. View Student\n3. Search Student\n4. Update Student\n5. Delete Student\n6. Exit")
    choice=int(input("Enter your choice: "))
    if choice==1:
        add_student()
    elif choice==2:
        view_student()
    elif choice==3:
        student_id=input("Enter student ID: ")
        student=search_student(student_id)
        if student is not None:
            print("student found.")
        else:
            print("student not found.")
    elif choice==4:
        student_id=input("Enter student ID: ")
        name=input("Enter student name: ")
        age=int(input("Enter student age: "))
        department=input("Enter department: ")
        update_student(student_id,name,age,department)
    elif choice==5:
        student_id=input("Enter Student ID: ")
        delete_student(student_id)
    elif choice==6:
        print("Thank You for using Student Management System.")
        break
    else:
        print("Invalid choice.Please try again.")