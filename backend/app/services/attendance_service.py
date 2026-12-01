
from sqlalchemy.orm import Session

from app.repositories import attendance_repository
from app.schemas.attendance import AttendanceCreate, AttendanceUpdate
from datetime import date


# MARK ATTENDANCE
def mark_attendance(db: Session, attendance: AttendanceCreate):
    return attendance_repository.create_attendance(db, attendance)


# GET ATTENDANCE BY STUDENT DETAILS
def get_attendance_by_student(
    db: Session,
    roll_no: int,
    class_name: str,
    section: str
):
    return attendance_repository.get_attendance_by_student(
        db, roll_no, class_name, section
    )


# GET ALL ATTENDANCE
def get_all_attendance(db: Session):
    return attendance_repository.get_all_attendance(db)


# UPDATE ATTENDANCE
def update_attendance_by_student(
    db: Session,
    roll_no: int,
    class_name: str,
    section: str,
    attendance_date: date,
    attendance: AttendanceUpdate
):
    return attendance_repository.update_attendance_by_student(
        db, roll_no, class_name, section, attendance_date, attendance
    )


# DELETE ATTENDANCE
def delete_attendance_by_student(
    db: Session,
    roll_no: int,
    class_name: str,
    section: str,
    attendance_date: date
):
    return attendance_repository.delete_attendance_by_student(
        db, roll_no, class_name, section, attendance_date
    )
