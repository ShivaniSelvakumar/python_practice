from fastapi import FastAPI, status,HTTPException
from pydantic import BaseModel

app = FastAPI()

class Students(BaseModel):
    name: str
    age: int
    department: str
    email: str


Student = {}

@app.post("/students", status_code=status.HTTP_201_CREATED)
def add_student(student: Students):

    student_id = len(Student) + 1

    Student[student_id] = student.model_dump()

    return {
        "message": "Student added successfully",
        "student_id": student_id,
        "student_details": Student[student_id]
    }

@app.get("/students")
def get_students():
    return Student

@app.get("/students/{student_id}")
def get_stu_details(student_id:int):

    if student_id not in Student:
        raise HTTPException(
            status_code =404,
            detail= " student not found"
        )
    return {
        "message" :"student found",
        "student_id" : student_id,
        "student_details" :Student[student_id]
    }

@app.put("/students/{student_id}")
def update_student(student_id:int,stu:Students):
    if student_id not in Student:
        raise HTTPException(
            status_code =404,
            detail= " student not found"
            )
    
    Student[student_id] = stu.model_dump()
    
    return {
        "message" :"student found",
        "student_id" : student_id,
        "student_details" :Student[student_id]
        }

@app.delete("/students/{student_id}")
def delete_student(student_id:int):
    if student_id not in Student:
        raise HTTPException(
            status_code =404,
            detail= " student not found"
            )
    
    deleted_student = Student.pop(student_id)
    
    return {
        "message": "Student deleted successfully",
        "deleted_student": deleted_student
        }
        