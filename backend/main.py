from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from typing import List

try:
    from .models import Student, StudentCreate
    from .database import create_student, list_students
except ImportError:  # pragma: no cover - supports running as a script
    from models import Student, StudentCreate
    from database import create_student, list_students

app = FastAPI()

# Allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Student Management API"}


@app.get("/students", response_model=List[Student])
def get_students():
    return list_students()


@app.post("/students")
def add_student(student: StudentCreate):
    created_student = create_student(student=student)
    return {
        "message": "Student Added Successfully",
        "student": created_student
    }
