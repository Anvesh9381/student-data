from pydantic import BaseModel, Field


class StudentBase(BaseModel):
    name: str = Field(min_length=1)
    age: int = Field(ge=1, le=120)
    course: str = Field(min_length=1)


class StudentCreate(StudentBase):
    pass


class Student(StudentBase):
    id: int
