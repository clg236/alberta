# Course Scheduling System API

A simple FastAPI backend for managing courses, instructors, students, and enrollments.

## What it does

This API connects to a Supabase PostgreSQL database and provides endpoints for:
- Managing instructors, courses, and students
- Enrolling students in courses
- Tracking course enrollments

## Database Tables

- **instructors** - Instructor information (name, email)
- **courses** - Course details (title, code, instructor)
- **students** - Student information (name, email)
- **enrollments** - Student course enrollments

---

## Setup

### Prerequisites
- Python 3.10+
- Supabase project with course scheduling schema

### Installation

**1. Create and activate virtual environment:**
```bash
# Create virtual environment
python -m venv venv

# Activate it (Mac/Linux)
source venv/bin/activate

# Activate it (Windows...unfortunately)
venv\Scripts\activate

**2. Run it**
`uvicorn main:app --reload`