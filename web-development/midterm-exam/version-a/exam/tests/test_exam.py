import pytest
from fastapi.testclient import TestClient

from app import main

client = TestClient(main.app)


@pytest.fixture(autouse=True)
def fresh_data(monkeypatch):
    """Give every test a fresh copy of the data so POSTs don't leak between tests."""
    monkeypatch.setattr(main, "school", main.load_school())


# ---- Examples (provided) -----------------------------------------------------

def test_examples_root():
    assert client.get("/").json() == {"academy": "Redbud Classical Academy", "season": "Fall 2026"}


def test_examples_list_campuses():
    body = client.get("/campuses").json()
    assert body["count"] == 3
    assert {"code": "SHW", "name": "Shawnee"} in body["campuses"]


# ---- A1 GET /campuses/{code} -----------------------------------------------------

def test_a1_campus():
    response = client.get("/campuses/NOR")
    assert response.status_code == 200
    assert response.json() == {
        "code": "NOR",
        "name": "Norman",
        "headmaster": "Dana Whitfield",
        "phone": "405-555-0141",
        "office": "Floor 2, Suite B",
        "subjects": 3,
        "sections": 4,
    }


def test_a1_campus_lowercase_code():
    body = client.get("/campuses/edm").json()
    assert body["code"] == "EDM"
    assert body["office"] == "Floor 1, Suite A"
    assert body["sections"] == 3


def test_a1_campus_unknown():
    assert client.get("/campuses/OKC").status_code == 404


# ---- A2 GET /campuses/{code}/subjects/{number} -----------------------------------

def test_a2_subject():
    response = client.get("/campuses/NOR/subjects/110")
    assert response.status_code == 200
    assert response.json() == {
        "id": "NOR 110",
        "title": "Latin I",
        "fee": 20,
        "requires": [],
        "sections": [
            {"section": "A", "tutor": "Kai Morales", "days": ["M", "W"], "time": "08:00", "seats_left": 0},
            {"section": "B", "tutor": "Dana Whitfield", "days": ["T", "R"], "time": "13:30", "seats_left": 3},
        ],
    }


def test_a2_subject_with_requirement():
    body = client.get("/campuses/EDM/subjects/320").json()
    assert body["requires"] == ["EDM 120"]
    assert body["sections"][0]["seats_left"] == 1


def test_a2_subject_not_found():
    assert client.get("/campuses/OKC/subjects/110").status_code == 404
    assert client.get("/campuses/NOR/subjects/999").status_code == 404
    assert client.get("/campuses/NOR/subjects/120").status_code == 404   # 120 is at EDM, not NOR
    assert client.get("/campuses/NOR/subjects/latin").status_code == 422  # FastAPI rejects a non-int


# ---- A3 GET /pupils/{pupil_id}/sections -------------------------------------

def test_a3_pupil_sections():
    response = client.get("/pupils/P105/sections")
    assert response.status_code == 200
    body = response.json()
    assert body["pupil_id"] == "P105"
    assert body["name"] == "Emerson Lee"
    assert body["total_fees"] == 73
    assert sorted(c["subject"] for c in body["sections"]) == ["EDM 120", "NOR 210", "SHW 130"]
    euclid = next(c for c in body["sections"] if c["subject"] == "EDM 120")
    assert euclid == {
        "subject": "EDM 120",
        "title": "Euclid's Elements",
        "section": "B",
        "days": ["T", "R"],
        "time": "14:00",
    }


def test_a3_pupil_with_two_sections():
    body = client.get("/pupils/P102/sections").json()
    assert body["total_fees"] == 35
    assert len(body["sections"]) == 2


def test_a3_pupil_unknown():
    assert client.get("/pupils/P999/sections").status_code == 404


# ---- A4 POST /sections/search -------------------------------------------------

def test_a4_search_by_day():
    body = client.post("/sections/search", json={"day": "T"}).json()
    assert body["count"] == 4
    found = [(r["subject"], r["section"]) for r in body["results"]]
    assert found == [("NOR 110", "B"), ("NOR 150", "A"), ("EDM 120", "B"), ("EDM 320", "A")]


def test_a4_search_max_fee():
    body = client.post("/sections/search", json={"day": "T", "max_fee": 25}).json()
    assert body["count"] == 3
    assert all(r["fee"] <= 25 for r in body["results"])


def test_a4_search_open_only():
    body = client.post("/sections/search", json={"day": "M", "open_only": True}).json()
    found = [(r["subject"], r["section"]) for r in body["results"]]
    assert body["count"] == 3
    assert ("NOR 110", "A") not in found   # that section is full


def test_a4_search_by_campus():
    body = client.post("/sections/search", json={"day": "W", "campus": "shw"}).json()
    assert body["count"] == 2
    assert body["results"][1] == {
        "subject": "SHW 130",
        "title": "Rhetoric",
        "section": "B",
        "tutor": "Priya Shah",
        "time": "15:00",
        "fee": 18,
        "seats_left": 6,
    }


@pytest.mark.parametrize("criteria", [{}, {"day": "Monday"}, {"day": ["M"]}, {"day": "S"}],
                         ids=["missing", "word", "list", "saturday"])
def test_a4_search_requires_valid_day(criteria):
    assert client.post("/sections/search", json=criteria).status_code == 400


# ---- B1 find_subject() and POST /enrollments -------------------------------------

def test_b1_find_subject():
    assert main.find_subject("EDM 320")["title"] == "Classical Astronomy"
    assert main.find_subject("nor 150")["title"] == "Formal Logic"
    assert main.find_subject("NOR 999") is None
    assert main.find_subject("OKC 110") is None
    assert main.find_subject("NOR110") is None
    assert main.find_subject(110) is None             # not a string


def test_b1_enrollment():
    response = client.post("/enrollments", json={"pupil_id": "P103", "subject": "NOR 150", "section": "A"})
    assert response.status_code == 201
    assert response.json() == {"pupil_id": "P103", "subject": "NOR 150", "section": "A", "seats_left": 3}
    assert "P103" in main.find_subject("NOR 150")["sections"][0]["enrolled"]


def test_b1_enrollment_part_time_pupil_at_home_campus():
    response = client.post("/enrollments", json={"pupil_id": "P102", "subject": "NOR 110", "section": "B"})
    assert response.status_code == 201
    assert response.json()["seats_left"] == 2


def test_b1_enrollment_missing_field():
    response = client.post("/enrollments", json={"pupil_id": "P103", "subject": "NOR 150"})
    assert response.status_code == 400


@pytest.mark.parametrize("request_body", [
    {"pupil_id": "P999", "subject": "NOR 150", "section": "A"},
    {"pupil_id": "P103", "subject": "NOR 999", "section": "A"},
    {"pupil_id": "P103", "subject": "NOR 150", "section": "Z"},
], ids=["unknown-pupil", "unknown-subject", "unknown-section"])
def test_b1_enrollment_not_found(request_body):
    assert client.post("/enrollments", json=request_body).status_code == 404


def test_b1_enrollment_part_time_pupil_away_from_home():
    response = client.post("/enrollments", json={"pupil_id": "P102", "subject": "EDM 120", "section": "A"})
    assert response.status_code == 403
    assert "P102" not in main.find_subject("EDM 120")["sections"][0]["enrolled"]


def test_b1_enrollment_already_enrolled():
    response = client.post("/enrollments", json={"pupil_id": "P101", "subject": "NOR 110", "section": "A"})
    assert response.status_code == 409


def test_b1_enrollment_full_section():
    response = client.post("/enrollments", json={"pupil_id": "P105", "subject": "NOR 110", "section": "A"})
    assert response.status_code == 409


# ---- B2 POST /pupils --------------------------------------------------------

NEW_MEMBER = {
    "pupil_id": "P200",
    "name": "Jamie Cruz",
    "home_campus": "shw",
    "status": "part-time",
    "history": [{"subject": "SHW 130", "mark": 5}],
}


def test_b2_add_pupil():
    response = client.post("/pupils", json=NEW_MEMBER)
    assert response.status_code == 201
    assert response.json() == {
        "pupil_id": "P200",
        "pupil": {
            "name": "Jamie Cruz",
            "home_campus": "SHW",
            "status": "part-time",
            "history": [{"subject": "SHW 130", "mark": 5}],
        },
    }
    assert main.school["pupils"]["P200"]["name"] == "Jamie Cruz"
    assert "pupil_id" not in main.school["pupils"]["P200"]


def test_b2_add_pupil_history_defaults_to_empty():
    body = {k: v for k, v in NEW_MEMBER.items() if k != "history"}
    response = client.post("/pupils", json=body)
    assert response.status_code == 201
    assert response.json()["pupil"]["history"] == []


@pytest.mark.parametrize("field", ["pupil_id", "name", "home_campus", "status"])
def test_b2_add_pupil_missing_field(field):
    body = {k: v for k, v in NEW_MEMBER.items() if k != field}
    assert client.post("/pupils", json=body).status_code == 400


@pytest.mark.parametrize("changes", [
    {"home_campus": "OKC"},
    {"status": "gold"},
    {"history": "SHW 130"},
    {"history": [{"subject": "SHW 130"}]},
    {"history": [{"subject": "SHW 130", "mark": 9}]},
    {"history": [{"subject": "SHW 130", "mark": 0}]},
    {"home_campus": None},
    {"history": [{"subject": "SHW 130", "mark": True}]},
], ids=["unknown-campus", "bad-status", "history-not-a-list", "history-missing-mark",
        "mark-too-high", "mark-too-low", "home-null", "mark-boolean"])
def test_b2_add_pupil_bad_values(changes):
    response = client.post("/pupils", json={**NEW_MEMBER, **changes})
    assert response.status_code == 400
    assert "P200" not in main.school["pupils"]


def test_b2_add_pupil_duplicate_id():
    response = client.post("/pupils", json={**NEW_MEMBER, "pupil_id": "P101"})
    assert response.status_code == 409
    assert main.school["pupils"]["P101"]["name"] == "Alex Rivera"


# ---- B3 GET /tutors --------------------------------------------------------

def test_b3_tutors():
    response = client.get("/tutors")
    assert response.status_code == 200
    body = response.json()
    assert body["count"] == 6
    names = [t["name"] for t in body["tutors"]]
    assert names == ["Dana Whitfield", "Grace Okafor", "Jo Bennett", "Kai Morales", "Luis Herrera", "Priya Shah"]
    assert body["tutors"][5] == {
        "name": "Priya Shah",
        "campuses": ["NOR", "SHW"],
        "sections": [
            {"subject": "NOR 150", "section": "A"},
            {"subject": "SHW 130", "section": "B"},
        ],
        "total_enrolled": 1,
    }


def test_b3_tutors_campuses_listed_once():
    body = client.get("/tutors").json()
    kai = next(t for t in body["tutors"] if t["name"] == "Kai Morales")
    assert kai["campuses"] == ["NOR"]
    assert len(kai["sections"]) == 2
    assert kai["total_enrolled"] == 4


# ---- B4 POST /reports/subjects -----------------------------------------------

def test_b4_subject_report():
    response = client.post("/reports/subjects", json={"subjects": ["NOR 110", "EDM 320", "CHE 999"]})
    assert response.status_code == 200
    assert response.json() == {
        "report": {
            "NOR 110": {"sections": 2, "capacity": 7, "enrolled": 4, "revenue": 80, "average_mark": 4.5},
            "EDM 320": {"sections": 1, "capacity": 2, "enrolled": 1, "revenue": 40, "average_mark": None},
        },
        "unknown": ["CHE 999"],
    }


def test_b4_subject_report_requires_list():
    assert client.post("/reports/subjects", json={"subjects": "NOR 110"}).status_code == 400
    assert client.post("/reports/subjects", json={}).status_code == 400


# ---- Bonus: required subjects (run with: pytest -m bonus) --------------------

@pytest.mark.bonus
def test_bonus_enrollment_missing_requirement():
    response = client.post("/enrollments", json={"pupil_id": "P101", "subject": "NOR 210", "section": "A"})
    assert response.status_code == 409
    assert response.json()["detail"]["missing"] == ["NOR 110"]


@pytest.mark.bonus
def test_bonus_enrollment_requirements_other_pupils():
    response = client.post("/enrollments", json={"pupil_id": "P103", "subject": "EDM 320", "section": "A"})
    assert response.status_code == 409
    assert response.json()["detail"]["missing"] == ["EDM 120"]
    response = client.post("/enrollments", json={"pupil_id": "P103", "subject": "NOR 210", "section": "A"})
    assert response.status_code == 201
