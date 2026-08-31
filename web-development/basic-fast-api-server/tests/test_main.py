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
