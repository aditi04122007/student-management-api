from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from .database import Base, engine, SessionLocal
from .models import Student
from .schemas import StudentCreate, StudentResponse
from .crud import create_student, get_students

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home():
    return {"message": "Student Management API"}

@app.post("/students", response_model=StudentResponse)
def add_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):
    return create_student(db, student)

@app.get("/students")
def read_students(
    db: Session = Depends(get_db)
):
    return get_students(db)