import pytest
from fastapi.testclient import TestClient
from unittest.mock import Mock, patch, MagicMock
from main import app

# Create test client
client = TestClient(app)


# ===== Fixtures =====

@pytest.fixture
def mock_supabase():
    """Mock Supabase client"""
    with patch('main.supabase') as mock:
        yield mock


@pytest.fixture
def sample_instructor():
    return {
        "id": 1,
        "name": "Dr. Jane Smith",
        "email": "jane.smith@university.edu",
        "department": "Computer Science",
        "created_at": "2025-01-01T00:00:00Z"
    }


@pytest.fixture
def sample_course():
    return {
        "id": 1,
        "title": "Introduction to Python",
        "code": "CS100",
        "description": "Learn Python programming",
        "credits": 3,
        "instructor_id": 1,
        "max_enrollment": 30,
        "created_at": "2025-01-01T00:00:00Z"
    }


@pytest.fixture
def sample_student():
    return {
        "id": 1,
        "name": "John Doe",
        "email": "john.doe@student.edu",
        "student_id": "S12345",
        "major": "Computer Science",
        "created_at": "2025-01-01T00:00:00Z"
    }


@pytest.fixture
def sample_enrollment():
    return {
        "id": 1,
        "student_id": 1,
        "course_id": 1,
        "enrolled_at": "2025-01-01T00:00:00Z",
        "status": "active",
        "grade": None
    }


# ===== Test Root Endpoint =====

def test_root():
    """Test the health check endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


# ===== Test Instructor Routes =====

def test_create_instructor(mock_supabase, sample_instructor):
    """Test creating a new instructor"""
    # Mock the Supabase response
    mock_result = Mock()
    mock_result.data = [sample_instructor]
    mock_supabase.table.return_value.insert.return_value.execute.return_value = mock_result

    # Make the request
    response = client.post("/instructors", json={
        "name": "Dr. Jane Smith",
        "email": "jane.smith@university.edu",
        "department": "Computer Science"
    })

    assert response.status_code == 201
    assert response.json()["name"] == "Dr. Jane Smith"
    assert response.json()["email"] == "jane.smith@university.edu"


def test_get_instructors(mock_supabase, sample_instructor):
    """Test getting all instructors"""
    mock_result = Mock()
    mock_result.data = [sample_instructor]
    mock_supabase.table.return_value.select.return_value.execute.return_value = mock_result

    response = client.get("/instructors")
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Dr. Jane Smith"


def test_get_instructor_by_id(mock_supabase, sample_instructor):
    """Test getting a specific instructor"""
    mock_result = Mock()
    mock_result.data = [sample_instructor]
    mock_supabase.table.return_value.select.return_value.eq.return_value.execute.return_value = mock_result

    response = client.get("/instructors/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_get_instructor_not_found(mock_supabase):
    """Test getting a non-existent instructor"""
    mock_result = Mock()
    mock_result.data = []
    mock_supabase.table.return_value.select.return_value.eq.return_value.execute.return_value = mock_result

    response = client.get("/instructors/999")
    assert response.status_code == 404


# ===== Test Course Routes =====

def test_create_course(mock_supabase, sample_course):
    """Test creating a new course"""
    mock_result = Mock()
    mock_result.data = [sample_course]
    mock_supabase.table.return_value.insert.return_value.execute.return_value = mock_result

    response = client.post("/courses", json={
        "title": "Introduction to Python",
        "code": "CS100",
        "description": "Learn Python programming",
        "credits": 3,
        "instructor_id": 1,
        "max_enrollment": 30
    })

    assert response.status_code == 201
    assert response.json()["title"] == "Introduction to Python"
    assert response.json()["code"] == "CS100"


def test_get_courses(mock_supabase, sample_course):
    """Test getting all courses"""
    mock_result = Mock()
    mock_result.data = [sample_course]
    mock_supabase.table.return_value.select.return_value.execute.return_value = mock_result

    response = client.get("/courses")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_courses_by_instructor(mock_supabase, sample_course):
    """Test filtering courses by instructor"""
    mock_result = Mock()
    mock_result.data = [sample_course]
    mock_supabase.table.return_value.select.return_value.eq.return_value.execute.return_value = mock_result

    response = client.get("/courses?instructor_id=1")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_course_by_id(mock_supabase, sample_course):
    """Test getting a specific course"""
    mock_result = Mock()
    mock_result.data = [sample_course]
    mock_supabase.table.return_value.select.return_value.eq.return_value.execute.return_value = mock_result

    response = client.get("/courses/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_update_course(mock_supabase, sample_course):
    """Test updating a course"""
    mock_result = Mock()
    mock_result.data = [sample_course]
    mock_supabase.table.return_value.update.return_value.eq.return_value.execute.return_value = mock_result

    response = client.put("/courses/1", json={
        "title": "Updated Python Course",
        "code": "CS100",
        "description": "Updated description",
        "credits": 3,
        "instructor_id": 1,
        "max_enrollment": 30
    })

    assert response.status_code == 200


def test_delete_course(mock_supabase, sample_course):
    """Test deleting a course"""
    mock_result = Mock()
    mock_result.data = [sample_course]
    mock_supabase.table.return_value.delete.return_value.eq.return_value.execute.return_value = mock_result

    response = client.delete("/courses/1")
    assert response.status_code == 204


# ===== Test Student Routes =====

def test_create_student(mock_supabase, sample_student):
    """Test creating a new student"""
    mock_result = Mock()
    mock_result.data = [sample_student]
    mock_supabase.table.return_value.insert.return_value.execute.return_value = mock_result

    response = client.post("/students", json={
        "name": "John Doe",
        "email": "john.doe@student.edu",
        "student_id": "S12345",
        "major": "Computer Science"
    })

    assert response.status_code == 201
    assert response.json()["name"] == "John Doe"


def test_get_students(mock_supabase, sample_student):
    """Test getting all students"""
    mock_result = Mock()
    mock_result.data = [sample_student]
    mock_supabase.table.return_value.select.return_value.execute.return_value = mock_result

    response = client.get("/students")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_student_by_id(mock_supabase, sample_student):
    """Test getting a specific student"""
    mock_result = Mock()
    mock_result.data = [sample_student]
    mock_supabase.table.return_value.select.return_value.eq.return_value.execute.return_value = mock_result

    response = client.get("/students/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1


# ===== Test Enrollment Routes =====

def test_enroll_student(mock_supabase, sample_enrollment, sample_course):
    """Test enrolling a student in a course"""
    # Mock course lookup for capacity check
    course_result = Mock()
    course_result.data = [sample_course]

    # Mock enrollment count check
    count_result = Mock()
    count_result.count = 10  # Less than max_enrollment (30)

    # Mock enrollment creation
    enrollment_result = Mock()
    enrollment_result.data = [sample_enrollment]

    # Set up the mock chain
    mock_supabase.table.return_value.select.return_value.eq.return_value.execute.return_value = course_result
    mock_supabase.table.return_value.select.return_value.eq.return_value.eq.return_value.execute.return_value = count_result
    mock_supabase.table.return_value.insert.return_value.execute.return_value = enrollment_result

    response = client.post("/enrollments", json={
        "student_id": 1,
        "course_id": 1
    })

    assert response.status_code == 201
    assert response.json()["student_id"] == 1
    assert response.json()["course_id"] == 1


def test_enroll_student_course_full(mock_supabase, sample_course):
    """Test enrolling a student when the course is full"""
    # Mock course lookup
    course_result = Mock()
    course_result.data = [sample_course]

    # Mock enrollment count showing course is full
    count_result = Mock()
    count_result.count = 30  # Equal to max_enrollment

    mock_supabase.table.return_value.select.return_value.eq.return_value.execute.return_value = course_result
    mock_supabase.table.return_value.select.return_value.eq.return_value.eq.return_value.execute.return_value = count_result

    response = client.post("/enrollments", json={
        "student_id": 1,
        "course_id": 1
    })

    assert response.status_code == 400
    assert "full" in response.json()["detail"].lower()


def test_get_enrollments(mock_supabase, sample_enrollment):
    """Test getting all enrollments"""
    mock_result = Mock()
    mock_result.data = [sample_enrollment]
    mock_supabase.table.return_value.select.return_value.execute.return_value = mock_result

    response = client.get("/enrollments")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_student_enrollments(mock_supabase, sample_enrollment):
    """Test getting enrollments for a specific student"""
    mock_result = Mock()
    mock_result.data = [sample_enrollment]
    mock_supabase.table.return_value.select.return_value.eq.return_value.execute.return_value = mock_result

    response = client.get("/students/1/enrollments")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_drop_enrollment(mock_supabase, sample_enrollment):
    """Test dropping an enrollment"""
    dropped_enrollment = sample_enrollment.copy()
    dropped_enrollment["status"] = "dropped"

    mock_result = Mock()
    mock_result.data = [dropped_enrollment]
    mock_supabase.table.return_value.update.return_value.eq.return_value.execute.return_value = mock_result

    response = client.delete("/enrollments/1")
    assert response.status_code == 204


# ===== Test Schedule Routes =====

def test_create_schedule(mock_supabase):
    """Test creating a course schedule"""
    sample_schedule = {
        "id": 1,
        "course_id": 1,
        "day_of_week": "Monday",
        "start_time": "10:00:00",
        "end_time": "11:30:00",
        "room": "Room 101",
        "semester": "Spring 2025",
        "created_at": "2025-01-01T00:00:00Z"
    }

    mock_result = Mock()
    mock_result.data = [sample_schedule]
    mock_supabase.table.return_value.insert.return_value.execute.return_value = mock_result

    response = client.post("/schedules", json={
        "course_id": 1,
        "day_of_week": "Monday",
        "start_time": "10:00:00",
        "end_time": "11:30:00",
        "room": "Room 101",
        "semester": "Spring 2025"
    })

    assert response.status_code == 201
    assert response.json()["day_of_week"] == "Monday"


def test_get_course_schedule(mock_supabase):
    """Test getting schedule for a course"""
    sample_schedules = [
        {
            "id": 1,
            "course_id": 1,
            "day_of_week": "Monday",
            "start_time": "10:00:00",
            "end_time": "11:30:00",
            "room": "Room 101",
            "semester": "Spring 2025",
            "created_at": "2025-01-01T00:00:00Z"
        }
    ]

    mock_result = Mock()
    mock_result.data = sample_schedules
    mock_supabase.table.return_value.select.return_value.eq.return_value.execute.return_value = mock_result

    response = client.get("/courses/1/schedule")
    assert response.status_code == 200
    assert len(response.json()) == 1


# ===== Test Validation =====

def test_create_course_invalid_credits(mock_supabase):
    """Test creating a course with invalid credit hours"""
    response = client.post("/courses", json={
        "title": "Invalid Course",
        "code": "CS999",
        "credits": 10,  # Invalid: greater than 6
        "instructor_id": 1,
        "max_enrollment": 30
    })

    assert response.status_code == 422


def test_create_schedule_invalid_day(mock_supabase):
    """Test creating a schedule with invalid day of week"""
    response = client.post("/schedules", json={
        "course_id": 1,
        "day_of_week": "Funday",  # Invalid day
        "start_time": "10:00:00",
        "end_time": "11:30:00",
        "room": "Room 101",
        "semester": "Spring 2025"
    })

    assert response.status_code == 422


# Run tests with: pytest test_main.py -v
# Run with coverage: pytest test_main.py -v --cov=main --cov-report=html
