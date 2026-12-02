from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, EmailStr

class Student(BaseModel):
    id: int = Field(gt=0)
    name: str 
    age: int = Field(ge=0)
    department: str 
    city: str 
    email : EmailStr

app = FastAPI()

student_id =[
{
    "id": 1,
    "name": "Priya",
    "age": 22,
    "department": "Computer Science",
    "city": "Coimbatore",
},
{
    "id": 2,
    "name": "Arun",
    "age": 23,
    "department": "Information Technology",
    "city": "Chennai",
},
{
    "id": 3,
    "name": "Karthik",
    "age": 21,
    "department": "Computer Applications",
    "city": "Tirupur",
}]

# Get all the students
@app.get("/students")
def get_students():
    return student_id

# Get a student by ID
@app.get("/students/{id}")
def get_student_by_id(id: int):
    for student in student_id:
        if student["id"] == id:
            return student
    raise HTTPException(status_code=404, detail="Student not found")

@app.post("/students", status_code=201)
def add_student(student: Student):
    student_id.append(student.dict())
    return {"message": "Student added successfully"}

@app.put("/students/{id}")
def update_student(id:int, updated_student:student):
    for student in student_id:
        if student["id"] == id:
            student.update(updated_student)
            return {"message": "Student updated successfully"}
    raise HTTPException(status_code=404, detail="Student not found")

@app.delete("/students/{id}")
def delete_student(id:int):
    for student in student_id:
        if student["id"] == id:
            student_id.remove(student)
            return {"message": "Student deleted successfully"}
    raise HTTPException(status_code=404, detail="Student not found")