from fastapi import FastAPI, HTTPException
from supabase import create_client
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

supabase = create_client(
    os.getenv("SUPABASE_URL", "https://zieqqrhdfbtjuqhhbiub.supabase.co"),
    os.getenv("SUPABASE_KEY")
)


@app.get("/")
def root():
    return {"status": "healthy"}


# Instructors
@app.post("/instructors")
def create_instructor(data: dict):
    result = supabase.table("instructors").insert(data).execute()
    return result.data[0]


@app.get("/instructors")
def get_instructors():
    result = supabase.table("instructors").select("*").execute()
    return result.data


@app.get("/instructors/{instructor_id}")
def get_instructor(instructor_id: int):
    result = supabase.table("instructors").select("*").eq("id", instructor_id).execute()
    if not result.data:
        raise HTTPException(status_code=404, detail="Not found")
    return result.data[0]


# Courses
@app.post("/courses")
def create_course(data: dict):
    result = supabase.table("courses").insert(data).execute()
    return result.data[0]


@app.get("/courses")
def get_courses():
    result = supabase.table("courses").select("*").execute()
    return result.data


@app.get("/courses/{course_id}")
def get_course(course_id: int):
    result = supabase.table("courses").select("*").eq("id", course_id).execute()
    if not result.data:
        raise HTTPException(status_code=404, detail="Not found")
    return result.data[0]


@app.put("/courses/{course_id}")
def update_course(course_id: int, data: dict):
    result = supabase.table("courses").update(data).eq("id", course_id).execute()
    if not result.data:
        raise HTTPException(status_code=404, detail="Not found")
    return result.data[0]


@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    supabase.table("courses").delete().eq("id", course_id).execute()
    return {"message": "deleted"}


# Students
@app.post("/students")
def create_student(data: dict):
    result = supabase.table("students").insert(data).execute()
    return result.data[0]


@app.get("/students")
def get_students():
    result = supabase.table("students").select("*").execute()
    return result.data


@app.get("/students/{student_id}")
def get_student(student_id: int):
    result = supabase.table("students").select("*").eq("id", student_id).execute()
    if not result.data:
        raise HTTPException(status_code=404, detail="Not found")
    return result.data[0]


# Enrollments
@app.post("/enrollments")
def enroll_student(data: dict):
    result = supabase.table("enrollments").insert(data).execute()
    return result.data[0]


@app.get("/enrollments")
def get_enrollments():
    result = supabase.table("enrollments").select("*").execute()
    return result.data


@app.delete("/enrollments/{enrollment_id}")
def drop_enrollment(enrollment_id: int):
    supabase.table("enrollments").update({"status": "dropped"}).eq("id", enrollment_id).execute()
    return {"message": "dropped"}