

from sqlalchemy.orm import Session

from app.schemas.student import StudentCreate, StudentUpdate,StudentResponse
from app.repositories import studenr_repository

from app.repositories.studenr_repository import (create_student,get_student,get_all_students,update_student,delete_student)

# CREATE STUDENT
def create_student(db: Session, student: StudentCreate):
    return studenr_repository.create_student(db, student)


# GET STUDENT BY ID
def get_student(db: Session, student_roll_no: int):
    return studenr_repository.get_student(db, student_roll_no)


# GET ALL STUDENTS
def get_all_students(db: Session):
    return studenr_repository.get_all_students(db)


# UPDATE STUDENT
def update_student(
    db: Session,student_roll_no: int,student: StudentUpdate):
    return studenr_repository.update_student(db, student_roll_no, student)


# DELETE STUDENT
def delete_student(db: Session, student_roll_no: int):
    return studenr_repository.delete_student(db, student_roll_no)

