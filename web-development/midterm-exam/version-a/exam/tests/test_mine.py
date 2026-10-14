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

# C1

def test_c1_get_sections_matches_post_search():
    """The GET and the POST must produce identical output for the same filters."""
    filters = {"day": "T", "max_fee": 25}
    get_body = client.get("/sections", params=filters).json()
    post_body = client.post("/sections/search", json=filters).json()
    assert get_body == post_body


def test_c1_get_sections_filters_apply():
    body = client.get("/sections", params={"day": "M", "open_only": True}).json()
    found = [(r["subject"], r["section"]) for r in body["results"]]
    assert body["count"] == 3
    assert ("NOR 110", "A") not in found      # full, so open_only must drop it


def test_c1_get_sections_campus_is_case_insensitive():
    body = client.get("/sections", params={"day": "W", "campus": "shw"}).json()
    assert body["count"] == 2
    assert all(r["subject"].startswith("SHW") for r in body["results"])


def test_c1_get_sections_rejects_bad_day():
    response = client.get("/sections", params={"day": "S"})
    assert response.status_code in (400, 422)


# C2

FULL = {"pupil_id": "P105", "subject": "NOR 110", "section": "A"}


def test_c2_join_waitlist_returns_202():
    response = client.post("/enrollments", json={**FULL, "waitlist": True})
    assert response.status_code == 202
    body = response.json()
    assert body["pupil_id"] == "P105"
    assert body["subject"] == "NOR 110"
    assert body["section"] == "A"
    assert body["waitlist_position"] == 1


def test_c2_full_section_without_waitlist_flag_is_409():
    assert client.post("/enrollments", json=FULL).status_code == 409


def test_c2_joining_waitlist_twice_is_409():
    assert client.post("/enrollments", json={**FULL, "waitlist": True}).status_code == 202
    assert client.post("/enrollments", json={**FULL, "waitlist": True}).status_code == 409

CANCEL_URL = "/campuses/NOR/subjects/110/sections/A/enrollments/{pupil}"


def test_c2_cancel_promotes_first_on_waitlist():
    assert client.post("/enrollments", json={**FULL, "waitlist": True}).status_code == 202

    response = client.delete(CANCEL_URL.format(pupil="P101"))
    assert response.status_code == 200
    body = response.json()
    assert body["removed"] == "P101"
    assert body["promoted"] == "P105"
    assert body["seats_left"] == 0
    assert body["waitlist"] == []


def test_c2_promoted_pupil_really_holds_the_seat():
    """Data check: the promotion must show up in the pupil's own schedule."""
    client.post("/enrollments", json={**FULL, "waitlist": True})
    client.delete(CANCEL_URL.format(pupil="P101"))

    promoted = client.get("/pupils/P105/sections").json()
    assert "NOR 110" in [s["subject"] for s in promoted["sections"]]

    removed = client.get("/pupils/P101/sections").json()
    assert "NOR 110" not in [s["subject"] for s in removed["sections"]]


def test_c2_cancel_from_waitlist_promotes_nobody():
    assert client.post("/enrollments", json={**FULL, "waitlist": True}).status_code == 202

    response = client.delete(CANCEL_URL.format(pupil="P105"))
    assert response.status_code == 200
    body = response.json()
    assert body["removed"] == "P105"
    assert body["promoted"] is None
    assert body["waitlist"] == []


def test_c2_cancel_pupil_who_is_not_there_is_404():
    assert client.delete(CANCEL_URL.format(pupil="P999")).status_code == 404


def test_c2_cancel_unknown_section_is_404():
    url = "/campuses/NOR/subjects/110/sections/Z/enrollments/P101"
    assert client.delete(url).status_code == 404