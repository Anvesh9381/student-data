import os
import sys
import tempfile
import unittest

from contextlib import closing
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from database import create_student, get_connection, init_db, list_students
from models import StudentCreate


class DatabaseTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = os.path.join(self.temp_dir.name, "students.db")
        init_db(self.db_path)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_create_and_list_students(self):
        created = create_student(
            self.db_path,
            StudentCreate(name="Alice", age=20, course="Computer Science"),
        )

        self.assertEqual(created.name, "Alice")
        students = list_students(self.db_path)

        self.assertEqual(len(students), 1)
        self.assertEqual(students[0].name, "Alice")
        self.assertEqual(students[0].course, "Computer Science")

    def test_init_db_creates_students_table(self):
        with closing(get_connection(self.db_path)) as connection:
            cursor = connection.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name='students'"
            )
            self.assertIsNotNone(cursor.fetchone())


if __name__ == "__main__":
    unittest.main()
