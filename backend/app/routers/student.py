from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.services import student_service
from app.schemas.student import StudentCreate,StudentResponse,StudentUpdate
from app.services.student_service import (create_student,get_student,get_all_students,update_student,delete_student)


router = APIRouter(prefix="/students",tags=["Students"])

# CREATE STUDENT
@router.post("/", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    try:
        return student_service.create_student(db, student)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="Student with this roll number, class and section already exists")


# GET STUDENT BY ID
@router.get("/{student_roll_no}", response_model=StudentResponse)
def get_student(student_roll_no: int, db: Session = Depends(get_db)):

    db_student = student_service.get_student(db, student_roll_no)

    if db_student is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Student not found")
    return db_student


# GET ALL STUDENTS
@router.get("/", response_model=list[StudentResponse])
def get_all_students(db: Session = Depends(get_db)):

    return student_service.get_all_students(db)


# UPDATE STUDENT
@router.put("/{student_roll_no}", response_model=StudentResponse)
def update_student(student_roll_no: int,student: StudentUpdate,db: Session = Depends(get_db)):
    try:
        db_student = student_service.update_student(db, student_roll_no, student)
        if db_student is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Student not found")
        return db_student
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="Another student already has this roll number in this class and section")

# DELETE STUDENT
@router.delete("/{student_roll_no}", response_model=StudentResponse)
def delete_student(student_roll_no: int, db: Session = Depends(get_db)):
    try:
        db_student = student_service.delete_student(db, student_roll_no)
        if db_student is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Student not found")
        return db_student
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="Cannot delete this student because attendance records exist")






