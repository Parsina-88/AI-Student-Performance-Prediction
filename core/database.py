import sqlite3

from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"

DB_PATH = DATA_DIR / "students.db"


def get_connection():

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    return sqlite3.connect(DB_PATH)


def initialize_database():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""

        CREATE TABLE IF NOT EXISTS students (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            attendance REAL NOT NULL,

            study_hours REAL NOT NULL,

            previous_score REAL NOT NULL,

            assignments REAL NOT NULL,

            sleep_hours REAL NOT NULL,

            predicted_score REAL NOT NULL,

            category TEXT NOT NULL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )

    """)

    connection.commit()

    connection.close()


def add_student(data, predicted_score, category):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""

        INSERT INTO students (

            name,

            attendance,

            study_hours,

            previous_score,

            assignments,

            sleep_hours,

            predicted_score,

            category

        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?)

    """, (

        data["name"],

        data["attendance"],

        data["study_hours"],

        data["previous_score"],

        data["assignments"],

        data["sleep_hours"],

        predicted_score,

        category

    ))

    connection.commit()

    student_id = cursor.lastrowid

    connection.close()

    return student_id


def get_all_students():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""

        SELECT

            id,

            name,

            predicted_score,

            category,

            created_at

        FROM students

        ORDER BY id DESC

    """)

    results = cursor.fetchall()

    connection.close()

    return results


def search_students(keyword):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""

        SELECT

            id,

            name,

            predicted_score,

            category,

            created_at

        FROM students

        WHERE name LIKE ?

        ORDER BY id DESC

    """, (f"%{keyword}%",))

    results = cursor.fetchall()

    connection.close()

    return results


def delete_student(student_id):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(

        "DELETE FROM students WHERE id = ?",

        (student_id,)

    )

    connection.commit()

    connection.close()