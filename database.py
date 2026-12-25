
import sqlite3
import os

DATABASE_NAME = os.environ.get("DATABASE_PATH", "students.db")

def get_connection():
    return sqlite3.connect(DATABASE_NAME)


def create_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            grade INTEGER NOT NULL,
            status TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()

def add_student(name, grade, status):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO students (name, grade, status) VALUES (?, ?, ?)",
        (name, grade, status)
    )

    connection.commit()
    student_id = cursor.lastrowid
    connection.close()

    return student_id

def get_all_students():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    connection.close()
    return students

def update_student(student_id, name, grade, status):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE students SET name = ?, grade = ?, status = ? WHERE id = ?",
        (name, grade, status, student_id)
    )

    connection.commit()
    connection.close()

def delete_student(student_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    connection.commit()
    deleted = cursor.rowcount

    connection.close()
    return deleted
