import os
import sqlite3
from typing import List, Optional

try:
    from .models import Student, StudentCreate
except ImportError:  # pragma: no cover - supports running as a script
    from models import Student, StudentCreate


DEFAULT_DB_PATH = os.path.join(os.path.dirname(__file__), "students.db")


def get_connection(db_path: Optional[str] = None) -> sqlite3.Connection:
    path = db_path or os.getenv("STUDENT_DB_PATH", DEFAULT_DB_PATH)
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    return connection


def init_db(db_path: Optional[str] = None) -> None:
    connection = get_connection(db_path)
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            course TEXT NOT NULL
        )
        """
    )
    connection.commit()
    connection.close()


def create_student(db_path: Optional[str] = None, student: Optional[StudentCreate] = None, **kwargs) -> Student:
    init_db(db_path)

    if student is None:
        student = StudentCreate(**kwargs)

    connection = get_connection(db_path)
    cursor = connection.execute(
        "INSERT INTO students (name, age, course) VALUES (?, ?, ?)",
        (student.name, student.age, student.course),
    )
    connection.commit()
    connection.close()

    return Student(id=cursor.lastrowid, name=student.name, age=student.age, course=student.course)


def list_students(db_path: Optional[str] = None) -> List[Student]:
    init_db(db_path)

    connection = get_connection(db_path)
    rows = connection.execute(
        "SELECT id, name, age, course FROM students ORDER BY id"
    ).fetchall()
    connection.close()

    return [
        Student(id=row["id"], name=row["name"], age=row["age"], course=row["course"])
        for row in rows
    ]
