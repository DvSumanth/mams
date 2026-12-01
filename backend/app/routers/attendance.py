
from datetime import date

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.schemas.attendance import (
    AttendanceCreate,
    AttendanceUpdate,
    AttendanceResponse
)
from app.services import attendance_service


router = APIRouter(
    prefix="/attendance",
    tags=["Attendance"]
)


# MARK ATTENDANCE
@router.post("/", response_model=AttendanceResponse,status_code=status.HTTP_201_CREATED)
def mark_attendance( attendance: AttendanceCreate,db: Session = Depends(get_db)):
    try:
        db_attendance = attendance_service.mark_attendance( db, attendance)

        if db_attendance is None:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Student not found or attendance already marked for this date")

        return db_attendance

    except IntegrityError:
        db.rollback()
        raise HTTPException( status_code=status.HTTP_409_CONFLICT,detail="Attendance already exists for this student on this date")


# GET ATTENDANCE BY STUDENT DETAILS
@router.get( "/{roll_no}/{class_name}/{section}",response_model=list[AttendanceResponse])
def get_attendance_by_student(roll_no: int,class_name: str,section: str,db: Session = Depends(get_db)):
    db_attendance = attendance_service.get_attendance_by_student(db, roll_no, class_name, section)

    if not db_attendance:raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Attendance records not found" )

    return db_attendance


# GET ALL ATTENDANCE
@router.get("/",response_model=list[AttendanceResponse])
def get_all_attendance(db: Session = Depends(get_db)):
    return attendance_service.get_all_attendance(db)


# UPDATE ATTENDANCE
@router.put("/{roll_no}/{class_name}/{section}/{attendance_date}",response_model=AttendanceResponse)
def update_attendance_by_student(
    roll_no: int,
    class_name: str,section: str,attendance_date: date,attendance: AttendanceUpdate,db: Session = Depends(get_db)):
    db_attendance = attendance_service.update_attendance_by_student(db,roll_no, class_name,section,attendance_date,attendance)

    if db_attendance is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Attendance record not found")
    return db_attendance


# DELETE ATTENDANCE
@router.delete( "/{roll_no}/{class_name}/{section}/{attendance_date}",response_model=AttendanceResponse)
def delete_attendance_by_student(
 roll_no: int, class_name: str, section: str,attendance_date: date, db: Session = Depends(get_db)):
    db_attendance = attendance_service.delete_attendance_by_student(
        db,roll_no,class_name,section, attendance_date)

    if db_attendance is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Attendance record not found")
    return db_attendance
