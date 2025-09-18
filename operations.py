from db import get_connection

def add_student():
    # Create cursor and assign to variable
    connectionTODB = get_connection()
    cur = connectionTODB.cursor() ##object which helps you to communicate in better with db from py file
    stu_id = input("enter stu id :--")
    stu_name = input("enter stu name :--")
    stu_grade = input("enter stu grade :--")
    stu_dept = input("enter stu dept:--")
    stu_loc = input("enter stu loc:--")

    # Execute insert query
    cur.execute(
        "INSERT INTO students (stu_id, stu_name, stu_grade, stu_dept, stu_loc) VALUES (%s, %s, %s, %s, %s)",
        (stu_id, stu_name, stu_grade, stu_dept, stu_loc)
    )
    connectionTODB.commit()
    connectionTODB.close()
    print(f"{stu_id} added student successfully...")

def view_student():
    connectionTODB = get_connection()
    cur = connectionTODB.cursor()
    cur.execute("select*from students")
    data=cur.fetchall()
    for i in data:
        print(i[1])
            
    connectionTODB.close()
    print(f"student data fetched successfully...")

def update_student():
    connectionTODB = get_connection()
    cur = connectionTODB.cursor()
    stu_id = input("Enter student ID to update: ")
    new_grade = input("Enter new grade: ")

    cur.execute("UPDATE students SET stu_grade = %s WHERE stu_id = %s", (new_grade, stu_id))
    connectionTODB.commit()

    print(f"✅ Student {stu_id} updated successfully")

    cur.close()
    connectionTODB.close()
def delete_student():
    connectionTODB = get_connection()
    cur = connectionTODB.cursor()
    stu_id = input("Enter student ID to delete: ")
    cur.execute("DELETE FROM students WHERE stu_id = %s", (stu_id,))
    connectionTODB.commit()
    print(f"Student {stu_id} deleted successfully") 
    cur.close()
    connectionTODB.close()