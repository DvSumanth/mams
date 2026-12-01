from fastapi import FastAPI 


from app.database import engine, Base
from app.models import student, attendance
from app.routers import student, attendance


# create database tables:-

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Attendance Management System",description ="API FOR MANAGING STUDENTS")



# Student router

app.include_router(student.router,prefix="/students")


# Attendance Router

app.include_router(attendance.router,prefix="/attendance")

@app.get("/")
def home():
    return {"messege":"Student Attendance API IS RUnning"}


