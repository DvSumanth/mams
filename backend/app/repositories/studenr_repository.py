

from sqlalchemy.orm import Session
from app.models.student import Students
from app.schemas.student import StudentCreate, StudentUpdate


# CREATE STUDENT
def create_student(db: Session, student: StudentCreate):
    db_student = Students(roll_no=student.roll_no,name=student.name,class_name=student.class_name,section=student.section,age=student.age)

    db.add(db_student)
    db.commit()
    db.refresh(db_student)

    return db_student


# GET STUDENT BY ID
def get_student(db: Session, student_roll_no: int):
    return db.query(Students).filter(Students.roll_no == student_roll_no).first()


# GET ALL STUDENTS
def get_all_students(db: Session):
    return db.query(Students).all()


# UPDATE STUDENT
def update_student(db: Session,student_roll_no: int,student: StudentUpdate):
    db_student = db.query(Students).filter(Students.roll_no == student_roll_no).first()

    if db_student is None:
        return None

    db_student.roll_no = student.roll_no
    db_student.name = student.name
    db_student.class_name = student.class_name
    db_student.section = student.section
    db_student.age = student.age

    db.commit()
    db.refresh(db_student)

    return db_student


# DELETE STUDENT BY Roll_Number
def delete_student(db: Session, student_roll_no: int):
    db_student = db.query(Students).filter(Students.roll_no == student_roll_no).first()
    if db_student is None:
        return None

    db.delete(db_student)
    db.commit()

    return db_student

