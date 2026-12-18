from operations.student_operations import add_student,search_student,view_student,update_student,delete_student,get_valid_age,get_valid_student_id

while True:
    print("=====Student Management System======")
    print("1. Add student\n2. View Student\n3. Search Student\n4. Update Student\n5. Delete Student\n6. Exit")
    while True:
        try:
            choice=int(input("Enter your choice: "))
            if 1<=choice<=6:
                break
            else:
                print("Enter a Valid Choice from 1-6.")
        except ValueError:
            print("Enter a number from 1-6.")
    if choice==1:
        add_student()
    elif choice==2:
        view_student()
    elif choice==3:
        student_id=get_valid_student_id()
        i,student=search_student(student_id)
        if student is not None:
            print("student found.")
        else:
            print("student not found.")
    elif choice==4:
        student_id=get_valid_student_id()
        update_student(student_id)
    elif choice==5:
        student_id=get_valid_student_id()
        delete_student(student_id)
    elif choice==6:
        print("Thank You for using Student Management System.")
        break