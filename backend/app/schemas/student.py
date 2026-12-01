from pydantic import BaseModel


# CREATE STUDENT
class StudentCreate(BaseModel):
    roll_no: int
    name: str
    class_name: str
    section: str
    age: int


# UPDATE STUDENT
class StudentUpdate(BaseModel):
    roll_no: int
    name: str
    class_name: str
    section: str
    age: int


# STUDENT RESPONSE
class StudentResponse(BaseModel):
    id: int
    roll_no: int
    name: str
    class_name: str
    section: str
    age: int

    class Config:
        from_attributes = True