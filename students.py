from database import get_connection


def add_student():
    name = input("Enter student name: ").strip()
    age = int(input("Enter age: "))
    email = input("Enter email: ").strip()
    course = input("Enter course: ").strip()
    marks = float(input("Enter marks: "))

    if not name or not course:
        print("Name and course cannot be empty.")
        return

    if not 1 <= age <= 120:
        print("Age must be between 1 and 120.")
        return

    if not 0 <= marks <= 100:
        print("Marks must be between 0 and 100.")
        return

    if "@" not in email:
        print("Invalid email address.")
        return

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO students (name, age, email, course, marks)
            VALUES (?, ?, ?, ?, ?)
        """, (name, age, email, course, marks))

        connection.commit()
        print("Student added successfully!")

    except Exception as error:
        print("Error:", error)

    finally:
        connection.close()


def view_students():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if not students:
        print("No student records found.")

    for student in students:
        print(student)

    connection.close()


def search_student():
    keyword = input("Enter student name: ").strip()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE name LIKE ?",
        ('%' + keyword + '%',)
    )

    results = cursor.fetchall()

    if results:
        for student in results:
            print(student)
    else:
        print("Student not found.")

    connection.close()


def update_student():
    student_id = int(input("Enter student ID: "))

    name = input("Enter new name: ").strip()
    age = int(input("Enter new age: "))
    email = input("Enter new email: ").strip()
    course = input("Enter new course: ").strip()
    marks = float(input("Enter new marks: "))

    if not name or not course or not 1 <= age <= 120 or not 0 <= marks <= 100 or "@" not in email:
        print("Invalid student information.")
        return

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            UPDATE students
            SET name=?, age=?, email=?, course=?, marks=?
            WHERE id=?
        """, (name, age, email, course, marks, student_id))

        connection.commit()

        if cursor.rowcount > 0:
            print("Student updated successfully!")
        else:
            print("Student ID not found.")

    except Exception as error:
        print("Error:", error)

    finally:
        connection.close()


def delete_student():
    student_id = int(input("Enter student ID: "))

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (student_id,)
    )

    connection.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student ID not found.")

    connection.close()