
from sqlalchemy.orm import Session

from app.models.student import Students
from app.models.attendance import Attendance
from app.schemas.attendance import AttendanceCreate, AttendanceUpdate


# MARK ATTENDANCE
def create_attendance(db: Session, attendance: AttendanceCreate):

    # FIND STUDENT USING ROLL NUMBER, CLASS AND SECTION
    db_student = db.query(Students).filter(
        Students.roll_no == attendance.student_roll_no,
        Students.class_name == attendance.class_name,
        Students.section == attendance.section
    ).first()

    if db_student is None:
        return None

    # CHECK DUPLICATE ATTENDANCE
    existing_attendance = db.query(Attendance).filter(
        Attendance.student_roll_no == attendance.student_roll_no,
        Attendance.class_name == attendance.class_name,
        Attendance.section == attendance.section,
        Attendance.attendance_date == attendance.attendance_date
    ).first()

    if existing_attendance is not None:
        return None

    # CREATE ATTENDANCE RECORD
    db_attendance = Attendance(
        student_roll_no=attendance.student_roll_no,
        class_name=attendance.class_name,
        section=attendance.section,
        attendance_date=attendance.attendance_date,
        status=attendance.status
    )

    db.add(db_attendance)
    db.commit()
    db.refresh(db_attendance)

    return db_attendance


# GET ATTENDANCE BY STUDENT DETAILS
def get_attendance_by_student(
    db: Session,
    roll_no: int,
    class_name: str,
    section: str
):
    return db.query(Attendance).filter(
        Attendance.student_roll_no == roll_no,
        Attendance.class_name == class_name,
        Attendance.section == section
    ).all()


# GET ALL ATTENDANCE
def get_all_attendance(db: Session):
    return db.query(Attendance).all()


# UPDATE ATTENDANCE BY STUDENT DETAILS AND DATE
def update_attendance_by_student(
    db: Session,
    roll_no: int,
    class_name: str,
    section: str,
    attendance_date,
    attendance: AttendanceUpdate
):
    db_attendance = db.query(Attendance).filter(
        Attendance.student_roll_no == roll_no,
        Attendance.class_name == class_name,
        Attendance.section == section,
        Attendance.attendance_date == attendance_date
    ).first()

    if db_attendance is None:
        return None

    db_attendance.status = attendance.status

    db.commit()
    db.refresh(db_attendance)

    return db_attendance


# DELETE ATTENDANCE BY STUDENT DETAILS AND DATE
def delete_attendance_by_student(
    db: Session,
    roll_no: int,
    class_name: str,
    section: str,
    attendance_date
):
    db_attendance = db.query(Attendance).filter(
        Attendance.student_roll_no == roll_no,
        Attendance.class_name == class_name,
        Attendance.section == section,
        Attendance.attendance_date == attendance_date
    ).first()

    if db_attendance is None:
        return None

    db.delete(db_attendance)
    db.commit()

    return db_attendance
