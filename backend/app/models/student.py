
from sqlalchemy import Column, Integer, String, UniqueConstraint

from app.database import Base


class Students(Base):
    __tablename__ = "students"

    __table_args__ = (UniqueConstraint("roll_no","class_name","section",name="unique_student_roll_per_class_section"),)
    id = Column(Integer, primary_key=True, index=True)
    roll_no = Column(Integer, nullable=False, index=True)
    name = Column(String, index=True)
    class_name = Column(String, index=True)
    section = Column(String, index=True)
    age = Column(Integer, index=True)
