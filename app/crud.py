from sqlalchemy.orm import Session
from .models import Student

def create_student(db: Session, student):
    db_student = Student(**student.dict())

    db.add(db_student)
    db.commit()
    db.refresh(db_student)

    return db_student

def get_students(db: Session):
    return db.query(Student).all()