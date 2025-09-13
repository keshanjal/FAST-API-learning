from fastapi import FastAPI,Path,Query
from typing import Optional
from pydantic import BaseModel

students = {
  1: {"name": "John", "age": 22, "year": "Senior"},
  2: {"name": "Jane", "age": 21, "year": "Junior"}
}


class Student(BaseModel):
  name: str
  age: int
  year: str



app = FastAPI()
@app.get("/")
def root():
  return {"message": "Hello FastAPI!"}


@app.get("/get-students/{student_id}")
def get_student(student_id: int = Path(...,description="The ID of the student to retrieve")):
  return students.get(student_id, {"error": "Student not found"})


@app.get("/get-by-name/{student_id}")
def get_student_by_name(student_id: int, name: Optional[str] = Query(..., description="The name of the student to retrieve")):
  if name is None:
    return {"error": "Name parameter is required"}
  
  for student_id in students:
    if students[student_id]["name"].lower() == name.lower():
      return students[student_id]
  return {"error": "Student not found"}


@app.post("/create-student/{student_id}")
def create_student(student_id: int, student: Student):
  if student_id in students:
    return {"error": "Student ID already exists"}
  
  students[student_id] = student.dict()
  return students[student_id]


