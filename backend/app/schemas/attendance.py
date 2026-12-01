
from pydantic import BaseModel
from datetime import date, datetime


# CREATE ATTENDANCE
class AttendanceCreate(BaseModel):
    student_roll_no: int
    class_name: str
    section: str
    attendance_date: date
    status: str


# UPDATE ATTENDANCE
class AttendanceUpdate(BaseModel):
    status: str


# ATTENDANCE RESPONSE
class AttendanceResponse(BaseModel):
    id: int
    student_roll_no: int
    class_name: str
    section: str
    attendance_date: date
    status: str
    recorded_stamp: datetime

    class Config:
        from_attributes = True
