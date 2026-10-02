import pytest
from fastapi.testclient import TestClient

from app import main

client = TestClient(main.app)


@pytest.fixture(autouse=True)
def fresh_data(monkeypatch):
    """Give every test a fresh copy of the data so POSTs don't leak between tests."""
    monkeypatch.setattr(main, "campus", main.load_campus())


# ---- Examples ----------------------------------------------------------------

def test_root():
    assert client.get("/").json() == {"university": "Bison University", "term": "Fall 2026"}


def test_list_departments():
    body = client.get("/departments").json()
    assert body["count"] == 3
    assert {"code": "MUS", "name": "Music"} in body["departments"]


# ---- 2.1 GET /departments/{code}/chair ---------------------------------------

def test_chair():
    response = client.get("/departments/MATH/chair")
    assert response.status_code == 200
    assert response.json() == {
        "department": "MATH",
        "name": "Ravi Osei",
        "email": "rosei@example.edu",
        "building": "Ford Hall",
        "room": 108,
    }


def test_chair_unknown_department():
    assert client.get("/departments/ART/chair").status_code == 404


# ---- 2.2 GET /departments/{code}/courses -------------------------------------

def test_courses():
    response = client.get("/departments/CIS/courses")
    assert response.status_code == 200
    body = response.json()
    assert body["department"] == "CIS"
    assert len(body["courses"]) == 3
    assert body["courses"][0] == {"id": "CIS 1713", "title": "Programming I", "credits": 3, "sections": 2}


def test_courses_unknown_department():
    assert client.get("/departments/ART/courses").status_code == 404


# ---- 2.3 GET /students/{student_id}/schedule ---------------------------------

def test_schedule():
    response = client.get("/students/S102/schedule")
    assert response.status_code == 200
    body = response.json()
    assert body["student_id"] == "S102"
    assert body["name"] == "Casey Nguyen"
    assert body["total_credits"] == 9
    courses = [c["course"] for c in body["classes"]]
    assert sorted(courses) == ["CIS 1713", "MATH 2215", "MUS 1101"]
    calc = next(c for c in body["classes"] if c["course"] == "MATH 2215")
    assert calc == {
        "course": "MATH 2215",
        "title": "Calculus I",
        "section": "01",
        "days": ["M", "T", "W", "R", "F"],
        "time": "10:00",
    }


def test_schedule_unknown_student():
    assert client.get("/students/S999/schedule").status_code == 404


# ---- 2.4 POST /sections/search -----------------------------------------------

def test_search_by_days():
    body = client.post("/sections/search", json={"days": ["T", "R"]}).json()
    assert body["count"] == 4
    assert len(body["results"]) == 4


def test_search_open_only():
    body = client.post("/sections/search", json={"days": ["T", "R"], "open_only": True}).json()
    found = [(r["course"], r["section"]) for r in body["results"]]
    assert body["count"] == 3
    assert ("CIS 1713", "02") not in found  # that section is full


def test_search_by_department():
    body = client.post("/sections/search", json={"days": ["T", "R"], "department": "MATH"}).json()
    assert body["count"] == 1
    assert body["results"][0] == {
        "course": "MATH 2215",
        "title": "Calculus I",
        "section": "02",
        "instructor": "Ravi Osei",
        "days": ["T", "R"],
        "time": "14:00",
        "seats_left": 3,
    }


def test_search_requires_days_list():
    assert client.post("/sections/search", json={}).status_code == 400
    assert client.post("/sections/search", json={"days": "TR"}).status_code == 400


# ---- 2.5 find_course() and POST /enroll --------------------------------------

def test_find_course():
    assert main.find_course("CIS 2713")["title"] == "Programming II"
    assert main.find_course("CIS 9999") is None
    assert main.find_course("ART 1000") is None


def test_enroll():
    response = client.post("/enroll", json={"student_id": "S105", "course": "MATH 2215", "section": "02"})
    assert response.status_code == 201
    assert response.json() == {"student_id": "S105", "course": "MATH 2215", "section": "02", "seats_left": 2}
    assert "S105" in main.find_course("MATH 2215")["sections"][1]["enrolled"]


def test_enroll_missing_field():
    response = client.post("/enroll", json={"student_id": "S105", "course": "MATH 2215"})
    assert response.status_code == 400


@pytest.mark.parametrize("request_body", [
    {"student_id": "S999", "course": "MATH 2215", "section": "02"},
    {"student_id": "S105", "course": "MATH 9999", "section": "02"},
    {"student_id": "S105", "course": "MATH 2215", "section": "07"},
])
def test_enroll_not_found(request_body):
    assert client.post("/enroll", json=request_body).status_code == 404


def test_enroll_already_enrolled():
    response = client.post("/enroll", json={"student_id": "S101", "course": "CIS 1713", "section": "01"})
    assert response.status_code == 409


def test_enroll_full_section():
    response = client.post("/enroll", json={"student_id": "S101", "course": "CIS 1713", "section": "02"})
    assert response.status_code == 409


# ---- 3.1 POST /students ------------------------------------------------------

NEW_STUDENT = {
    "student_id": "S200",
    "name": "Jamie Cruz",
    "major": "MATH",
    "year": 2,
    "completed": [{"course": "MATH 1513", "grade": "A"}],
}


def test_add_student():
    response = client.post("/students", json=NEW_STUDENT)
    assert response.status_code == 201
    assert response.json() == {
        "student_id": "S200",
        "student": {
            "name": "Jamie Cruz",
            "major": "MATH",
            "year": 2,
            "completed": [{"course": "MATH 1513", "grade": "A"}],
        },
    }
    assert main.campus["students"]["S200"]["name"] == "Jamie Cruz"


def test_add_student_completed_defaults_to_empty():
    body = {k: v for k, v in NEW_STUDENT.items() if k != "completed"}
    response = client.post("/students", json=body)
    assert response.status_code == 201
    assert response.json()["student"]["completed"] == []


def test_add_student_missing_field():
    body = {k: v for k, v in NEW_STUDENT.items() if k != "major"}
    assert client.post("/students", json=body).status_code == 400


def test_add_student_unknown_major():
    assert client.post("/students", json={**NEW_STUDENT, "major": "ART"}).status_code == 400


def test_add_student_bad_completed_entry():
    bad = {**NEW_STUDENT, "completed": [{"course": "MATH 1513"}]}
    assert client.post("/students", json=bad).status_code == 400


def test_add_student_duplicate_id():
    assert client.post("/students", json={**NEW_STUDENT, "student_id": "S101"}).status_code == 409


# ---- 3.2 GET /instructors ----------------------------------------------------

def test_instructors():
    response = client.get("/instructors")
    assert response.status_code == 200
    body = response.json()
    assert body["count"] == 5
    names = [i["name"] for i in body["instructors"]]
    assert names == ["Ada Park", "Lee Grant", "Mia Chen", "Ravi Osei", "Sam Rivera"]
    assert body["instructors"][0] == {
        "name": "Ada Park",
        "sections": [
            {"course": "CIS 1713", "section": "01"},
            {"course": "CIS 3623", "section": "01"},
        ],
        "total_students": 3,
    }


# ---- 3.3 POST /reports/departments -------------------------------------------

def test_department_report():
    response = client.post("/reports/departments", json={"codes": ["CIS", "MUS", "ART"]})
    assert response.status_code == 200
    assert response.json() == {
        "report": {
            "CIS": {"courses": 3, "seats": 12, "enrolled": 6, "fill_rate": 0.5},
            "MUS": {"courses": 1, "seats": 40, "enrolled": 2, "fill_rate": 0.05},
        },
        "unknown": ["ART"],
    }


def test_department_report_requires_codes_list():
    assert client.post("/reports/departments", json={"codes": "CIS"}).status_code == 400


# ---- Bonus: prerequisites (run with: pytest -m bonus) ------------------------

@pytest.mark.bonus
def test_enroll_missing_prerequisite():
    response = client.post("/enroll", json={"student_id": "S101", "course": "CIS 2713", "section": "01"})
    assert response.status_code == 409
    assert response.json()["detail"]["missing"] == ["CIS 1713"]


@pytest.mark.bonus
def test_enroll_prerequisites_other_students():
    response = client.post("/enroll", json={"student_id": "S106", "course": "CIS 3623", "section": "01"})
    assert response.status_code == 409
    assert response.json()["detail"]["missing"] == ["CIS 2713"]
    response = client.post("/enroll", json={"student_id": "S105", "course": "MATH 2215", "section": "02"})
    assert response.status_code == 201
