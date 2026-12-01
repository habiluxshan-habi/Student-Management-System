
import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create student table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    course TEXT NOT NULL,
    email TEXT NOT NULL
)
""")

conn.commit()


# 1. Add Student
def add_student():
    print("\n--- Add New Student ---")

    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    course = input("Enter course name: ")
    email = input("Enter email: ")

    cursor.execute(
        "INSERT INTO students (name, age, course, email) VALUES (?, ?, ?, ?)",
        (name, age, course, email)
    )

    conn.commit()
    print("Student added successfully!")


# 2. View All Students
def view_students():
    print("\n--- Student Records ---")

    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    if not records:
        print("No student records found.")
    else:
        for student in records:
            print(student)


# 3. Search Student
def search_student():
    print("\n--- Search Student ---")

    student_id = input("Enter student ID: ")

    cursor.execute(
        "SELECT * FROM students WHERE student_id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        print("Student Found:", student)
    else:
        print("Student not found.")


# 4. Update Student
def update_student():
    print("\n--- Update Student ---")

    student_id = input("Enter student ID: ")

    cursor.execute(
        "SELECT * FROM students WHERE student_id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        name = input("Enter new name: ")
        age = int(input("Enter new age: "))
        course = input("Enter new course: ")
        email = input("Enter new email: ")

        cursor.execute("""
            UPDATE students
            SET name = ?, age = ?, course = ?, email = ?
            WHERE student_id = ?
        """, (name, age, course, email, student_id))

        conn.commit()
        print("Student updated successfully!")
    else:
        print("Student not found.")


# 5. Delete Student
def delete_student():
    print("\n--- Delete Student ---")

    student_id = input("Enter student ID: ")

    cursor.execute(
        "SELECT * FROM students WHERE student_id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        confirm = input("Are you sure? (yes/no): ")

        if confirm.lower() == "yes":
            cursor.execute(
                "DELETE FROM students WHERE student_id = ?",
                (student_id,)
            )
            conn.commit()
            print("Student deleted successfully!")
        else:
            print("Deletion cancelled.")
    else:
        print("Student not found.")


# Main Menu
def main():
    while True:
        print("\n================================")
        print("   STUDENT MANAGEMENT SYSTEM")
        print("================================")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Thank you for using Student Management System!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    try:
        main()
    except ValueError:
        print("Invalid input. Please enter a valid number.")
    finally:
        conn.close()
