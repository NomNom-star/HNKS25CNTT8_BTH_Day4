from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, EmailStr, Field

app = FastAPI(title="Student API")

students = [
    {
        "student_code": "SV001",
        "full_name": "Nguyen Van A",
        "email": "a@gmail.com",
        "age": 20,
        "is_active": True
    },
    {
        "student_code": "SV002",
        "full_name": "Tran Thi B",
        "email": "b@gmail.com",
        "age": 22,
        "is_active": True
    }
]


# Request Body
class Student(BaseModel):
    student_code: str = Field(..., min_length=1)
    full_name: str = Field(..., min_length=1)
    email: EmailStr
    age: int = Field(..., ge=18, le=60)
    is_active: bool


@app.get("/")
def home():
    return {"message": "Student API"}


@app.get("/students")
def get_students():
    return students


@app.post("/students", status_code=status.HTTP_201_CREATED)
def create_student(student: Student):

    # Kiểm tra trùng mã sinh viên
    for s in students:
        if s["student_code"].lower() == student.student_code.lower():
            raise HTTPException(
                status_code=400,
                detail="Student code already exists"
            )

    # Kiểm tra trùng email
    for s in students:
        if s["email"].lower() == student.email.lower():
            raise HTTPException(
                status_code=400,
                detail="Email already exists"
            )

    students.append(student.model_dump())

    return {
        "message": "Student created successfully",
        "data": student
    }