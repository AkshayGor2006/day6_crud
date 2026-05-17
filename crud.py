import json
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

FILE_NAME = "students.json"

def load_students():
    try:
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    except:
        return []
    
def save_students(data):
    with open(FILE_NAME, "w")as f:
        json.dump(data, f, indent=4)

students = load_students()

class Student(BaseModel):
    name : str = Field(min_length=2, max_length=30)
    marks : int = Field(ge=0, le=100)

@app.post("/students")
def add_student(student: Student):
    new_student = {
        "id" : len(students) + 1,
        "name" : student.name,
        "marks" : student.marks
    }
    students.append(new_student)
    save_students(students)

    return {
        "message" : "student added",
        "data" : new_student
    }

@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):

    for student in students:

        if student["id"] == student_id:

            student["name"] = updated_student.name
            student["marks"] = updated_student.marks

            save_students(students)

            return {
                "message": "student updated",
                "data": student
            }

    return {
        "message": "student not found"
    }

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            save_students(students)

            return {
                "message" : "student deleted"
            }
    return {
        "message" : "student not found"
    }

