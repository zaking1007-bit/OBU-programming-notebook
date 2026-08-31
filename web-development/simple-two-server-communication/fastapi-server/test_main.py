"""Unit/regression tests for the Kitchen service.

Run with: pytest

These tests call the FastAPI app directly in-process (no server needs to be
running) using FastAPI's TestClient, which is the standard way to unit test
a single service in isolation.
"""
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_root_reports_ready():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"service": "kitchen", "status": "ready to cook"}


def test_prepare_accepts_a_known_pizza_and_size():
    response = client.post("/prepare", json={"pizza": "pepperoni", "size": "large"})
    assert response.status_code == 200

    body = response.json()
    assert body["pizza"] == "pepperoni"
    assert body["size"] == "large"
    assert body["status"] == "in the oven"
    assert body["prepTimeMinutes"] == 12
    assert body["preparedBy"] == "kitchen-service"


def test_prepare_is_case_insensitive():
    response = client.post("/prepare", json={"pizza": "PEPPERONI", "size": "Large"})
    assert response.status_code == 200
    assert response.json()["pizza"] == "pepperoni"
    assert response.json()["size"] == "large"


def test_prepare_rejects_unknown_pizza():
    response = client.post("/prepare", json={"pizza": "anchovy-surprise", "size": "large"})
    assert response.status_code == 400
    assert "anchovy-surprise" in response.json()["detail"]


def test_prepare_rejects_unknown_size():
    response = client.post("/prepare", json={"pizza": "cheese", "size": "extra-large"})
    assert response.status_code == 400
    assert "extra-large" in response.json()["detail"]


def test_prepare_rejects_missing_fields():
    response = client.post("/prepare", json={"pizza": "cheese"})
    assert response.status_code == 422  # FastAPI/Pydantic validation error


# --- Regression test: prep time table should never silently change ---
def test_prep_time_matches_known_values_for_each_size():
    expected_prep_times = {"small": 8, "medium": 10, "large": 12}

    for size, expected_minutes in expected_prep_times.items():
        response = client.post("/prepare", json={"pizza": "cheese", "size": size})
        assert response.json()["prepTimeMinutes"] == expected_minutes
