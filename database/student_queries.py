import mysql.connector
from database.connection import get_connection

def add_student(student):
    connection=get_connection()
    if connection is None:
        return False
    cursor=None
    try:
        cursor=connection.cursor()
        insert="""INSERT INTO students (student_id,name,age,department)
                VALUES(%s,%s,%s,%s)"""
        values=(
                student.student_id,
                student.name,
                student.age,
                student.department
            )
        cursor.execute(insert,values)
        connection.commit()
        return True
    except mysql.connector.Error as e:
        print("DataBase Insertion Error: ",e)
        return False
    finally:
        if cursor is not None:
            cursor.close()
        if connection.is_connected():
            connection.close()

def view_students():
    connection=get_connection()
    if connection is None:
        return None
    cursor=None
    try:
        cursor=connection.cursor()
        select="""SELECT * FROM students"""
        cursor.execute(select)
        result=cursor.fetchall()
        return result
    except mysql.connector.Error as e:
        print("Database retrieval Error: ",e)
        return None
    finally:
        if cursor is not None:
            cursor.close()
        if connection.is_connected():
            connection.close()

def search_student(student_id):
    connection=get_connection()
    if connection is None:
        return None
    cursor=None
    try:
        cursor=connection.cursor()
        search="""SELECT * FROM students WHERE student_id=%s"""
        cursor.execute(search,(student_id,))
        result=cursor.fetchone()
        return result
    except mysql.connector.Error as e:
        print("DataBase Searching Error: ",e)
        return None
    finally:
        if cursor is not None:
            cursor.close()
        if connection.is_connected():
            connection.close()

def update_student(student):
    connection=get_connection()
    if connection is None:
        return False
    cursor=None
    try:
        cursor=connection.cursor()
        update="""UPDATE students SET name=%s,age=%s,department=%s WHERE student_id=%s"""
        values=(student.name,student.age,student.department,student.student_id)
        cursor.execute(update,values)
        if cursor.rowcount==0:
            return False
        connection.commit()
        return True
    except mysql.connector.Error as e:
            print("DataBase Update Error: ",e)
            return False
    finally:
        if cursor is not None:
            cursor.close()
        if connection.is_connected():
            connection.close()

def delete_student(student_id):
    connection=get_connection()
    if connection is None:
        return False
    cursor=None
    try:
        cursor=connection.cursor()
        delete="""DELETE FROM students WHERE student_id=%s"""
        cursor.execute(delete,(student_id,))
        if cursor.rowcount==0:
            return False
        connection.commit()
        return True
    except mysql.connector.Error as e:
        print("Database Deletion Error: ",e)
        return False
    finally:
        if cursor is not None:
            cursor.close()
        if connection.is_connected():
            connection.close()