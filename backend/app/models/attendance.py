from sqlalchemy import (Column,Integer,String,Date,DateTime,UniqueConstraint,func)

from app.database import Base

class Attendance(Base):
    __tablename__ = "attendance"

    __table_args__ = (
        UniqueConstraint( "student_roll_no","class_name", "section", "attendance_date",name="uq_student_attendance_date" ),)

    id = Column(Integer, primary_key=True, index=True)
    student_roll_no = Column(Integer, nullable=False, index=True)
    class_name = Column(String, nullable=False)
    section = Column(String, nullable=False)

    attendance_date = Column(Date, nullable=False)
    status = Column(String(20), nullable=False)

    recorded_stamp = Column(DateTime, server_default=func.now())