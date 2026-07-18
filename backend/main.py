from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# Allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Temporary storage (later we'll use a database)
students = []

# Student model
class Student(BaseModel):
    name: str
    age: int
    course: str


@app.get("/")
def home():
    return {"message": "Student Management API"}


@app.get("/students")
def get_students():
    return students


@app.post("/students")
def add_student(student: Student):
    students.append(student)
    return {
        "message": "Student Added Successfully",
        "student": student
    }