"""C3: write your own tests for C1 and C2 here.

There are no provided tests for C1 or C2. This file is where you prove your
routes work. See the README for what your tests must cover.

Run only these tests with:  pytest tests/test_mine.py -v
"""
import pytest
from fastapi.testclient import TestClient

from app import main

client = TestClient(main.app)


@pytest.fixture(autouse=True)
def fresh_data(monkeypatch):
    """Give every test a fresh copy of the data so changes don't leak between tests."""
    monkeypatch.setattr(main, "school", main.load_school())


# An example to copy. Replace it with your own tests.
def test_example_get_sections_on_tuesday():
    response = client.get("/sections", params={"day": "T"})
    assert response.status_code == 200
    assert response.json()["count"] == 4
