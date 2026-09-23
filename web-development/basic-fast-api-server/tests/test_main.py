from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, World!"}


def test_get_time_valid_timezone():
    response = client.get("/time/America/New_York")
    assert response.status_code == 200
    body = response.json()
    assert body["timezone"] == "America/New_York"
    assert "time" in body


def test_get_time_invalid_timezone():
    response = client.get("/time/Not_A_Real_Zone")
    assert response.status_code == 404


def test_add_student():
    response = client.post("/add-student", json={"name": "Sally", "major": "CS"})
    assert response.status_code == 201
    body = response.json()
    assert body["added"] == {"name": "Sally", "major": "CS"}

    roster = client.get("/get-student-roster").json()["the_roster"]
    assert {"name": "Sally", "major": "CS"} in roster


def test_add_student_missing_field():
    response = client.post("/add-student", json={"name": "Sally"})
    assert response.status_code == 400
