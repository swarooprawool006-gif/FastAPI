from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class Student(BaseModel):
    roll_no: int
    name: str
    std: str
    marks: float


students: list[Student] = []

@app.post("/students/")
async def create_student(student: Student):
    for existing in students:
        if existing.roll_no == student.roll_no:
            raise HTTPException(status_code=400, detail="Student with this roll number already exists")
    students.append(student)
    return {"message": "Student added successfully", "student": student}


@app.get("/students/")
async def get_all_students():
    if not students:
        raise HTTPException(status_code=404, detail="No students found")
    return {"students": students}


@app.get("/students/{roll_no}")
async def get_student(roll_no: int):
    for student in students:
        if student.roll_no == roll_no:
            return {"student": student}
    raise HTTPException(status_code=404, detail="Student not found")


@app.put("/students/{roll_no}")
async def update_student(roll_no: int, updated_student: Student):
    for index, student in enumerate(students):
        if student.roll_no == roll_no:
            students[index] = updated_student
            return {"message": "Student updated successfully", "student": updated_student}
    raise HTTPException(status_code=404, detail="Student not found")


@app.delete("/students/{roll_no}")
async def delete_student(roll_no: int):
    for index, student in enumerate(students):
        if student.roll_no == roll_no:
            removed = students.pop(index)
            return {"message": "Student deleted successfully", "student": removed}
    raise HTTPException(status_code=404, detail="Student not found")