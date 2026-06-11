import sqlite3
import sys

def connect_db():
    """Establishes a connection to the SQLite database file."""
    # This creates 'students.db' if it doesn't exist, or opens it if it does.
    conn = sqlite3.connect("students.db")
    return conn

def create_table():
    """Creates the students table if it doesn't already exist."""
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            grade TEXT
        )
    """)
    conn.commit()
    conn.close()

def add_student():
    """CREATE: Adds a new student record to the database."""
    print("\n--- Add New Student ---")
    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty!")
        return
        
    try:
        age = int(input("Enter student age: "))
    except ValueError:
        print("Invalid age! Please enter a number.")
        return
        
    grade = input("Enter student grade (e.g., A, B, C): ").strip().upper()

    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO students (name, age, grade) VALUES (?, ?, ?)", 
        (name, age, grade)
    )
    conn.commit()
    conn.close()
    print(f"Successfully added {name} to the database!")

def view_students():
    """READ: Displays all student records."""
    print("\n--- Student Registry ---")
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        print("No student records found.")
        return

    # Print headers formatted nicely
    print(f"{'ID':<5} | {'Name':<20} | {'Age':<5} | {'Grade':<5}")
    print("-" * 45)
    for row in rows:
        print(f"{row[0]:<5} | {row[1]:<20} | {row[2]:<5} | {row[3]:<5}")

def update_student():
    """UPDATE: Modifies an existing student's grade based on their ID."""
    print("\n--- Update Student Grade ---")
    try:
        student_id = int(input("Enter the ID of the student to update: "))
    except ValueError:
        print("Invalid ID format.")
        return

    new_grade = input("Enter the new grade: ").strip().upper()

    conn = connect_db()
    cursor = conn.cursor()
    
    # Check if student exists
    cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
    if not cursor.fetchone():
        print(f"No student found with ID {student_id}.")
        conn.close()
        return

    cursor.execute(
        "UPDATE students SET grade = ? WHERE id = ?", 
        (new_grade, student_id)
    )
    conn.commit()
    conn.close()
    print(f"Successfully updated student ID {student_id}'s grade to {new_grade}!")

def delete_student():
    """DELETE: Removes a student record from the database."""
    print("\n--- Delete Student Record ---")
    try:
        student_id = int(input("Enter the ID of the student to remove: "))
    except ValueError:
        print("Invalid ID format.")
        return

    conn = connect_db()
    cursor = conn.cursor()
    
    # Check if student exists
    cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
    if not cursor.fetchone():
        print(f"No student found with ID {student_id}.")
        conn.close()
        return

    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    conn.close()
    print(f"Successfully deleted student ID {student_id}.")

def main_menu():
    """Displays the main interface menu to the user."""
    create_table()  # Ensure the table is ready when the app starts
    
    while True:
        print("\n=========================")
        print("  DATABASE CLI INTERFACE  ")
        print("=========================")
        print("1. View All Students")
        print("2. Add New Student")
        print("3. Update Student Grade")
        print("4. Delete Student Record")
        print("5. Exit Application")
        
        choice = input("\nSelect an option (1-5): ").strip()
        
        if choice == "1":
            view_students()
        elif choice == "2":
            add_student()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("\nClosing connection. Goodbye!")
            sys.exit()
        else:
            print("Invalid selection! Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main_menu()
