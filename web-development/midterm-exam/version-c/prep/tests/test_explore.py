import copy

import pytest

import explore


@pytest.fixture
def data():
    """A fresh copy of languages.json for every test."""
    return explore.load_data()


# ---- Level 1 -----------------------------------------------------------------

def test_institute_name(data):
    assert explore.institute_name(data) == "St. Jerome Institute of Ancient Languages"


def test_department_names(data):
    assert explore.department_names(data) == ["Latin", "Greek", "Hebrew"]


def test_find_department(data):
    assert explore.find_department(data, "GRK")["name"] == "Greek"
    assert explore.find_department(data, "heb")["name"] == "Hebrew"
    assert explore.find_department(data, "OKC") is None


def test_chair_office(data):
    assert explore.chair_office(data, "LAT") == "Old Library, Room 3"
    assert explore.chair_office(data, "HEB") == "Scriptorium, Room 2"
    assert explore.chair_office(data, "OKC") is None


def test_scholar_name(data):
    assert explore.scholar_name(data, "S205") == "Sofia Bianchi"
    assert explore.scholar_name(data, "S999") is None


# ---- Level 2 -----------------------------------------------------------------

def test_course_ids(data):
    assert explore.course_ids(data, "LAT") == ["LAT 140", "LAT 240"]
    assert explore.course_ids(data, "heb") == ["HEB 150", "HEB 250"]
    assert explore.course_ids(data, "OKC") == []


def test_find_course(data):
    assert explore.find_course(data, "HEB 250")["title"] == "Reading the Psalms"
    assert explore.find_course(data, "GRK 210")["tuition"] == 120
    assert explore.find_course(data, "LAT 999") is None
    assert explore.find_course(data, "OKC 140") is None
    assert explore.find_course(data, "KLN140") is None


def test_section_days(data):
    assert explore.section_days(data, "LAT 140", "01") == ["T", "R"]
    assert explore.section_days(data, "HEB 150", "02") == ["F"]
    assert explore.section_days(data, "LAT 140", "1") is None      # section ids are strings like "01"
    assert explore.section_days(data, "LAT 999", "01") is None


def test_openings(data):
    kln_140 = data["departments"][0]["courses"][0]
    assert explore.openings(kln_140["sections"][0]) == 0
    assert explore.openings(kln_140["sections"][1]) == 4


# ---- Level 3 -----------------------------------------------------------------

def test_scholar_score(data):
    assert explore.scholar_score(data, "S205", "GRK 110") == 76
    assert explore.scholar_score(data, "S206", "LAT 140") == 70
    assert explore.scholar_score(data, "S201", "LAT 140") is None
    assert explore.scholar_score(data, "S999", "LAT 140") is None


def test_department_capacity(data):
    assert explore.department_capacity(data, "LAT") == 11
    assert explore.department_capacity(data, "HEB") == 8
    assert explore.department_capacity(data, "OKC") == 0


def test_scholar_section_count(data):
    assert explore.scholar_section_count(data, "S202") == 3
    assert explore.scholar_section_count(data, "S201") == 2
    assert explore.scholar_section_count(data, "S999") == 0


def test_instructor_names(data):
    assert explore.instructor_names(data) == [
        "Lena Park", "Nora Quinn", "Paul Mendes", "Sam Ito", "Victor Hale",
    ]


def test_sections_on_day(data):
    assert explore.sections_on_day(data, "T") == ["LAT 140 01", "GRK 210 01", "HEB 250 01"]
    assert explore.sections_on_day(data, "F") == ["GRK 110 02", "HEB 150 01", "HEB 150 02"]


def test_average_score(data):
    assert explore.average_score(data, "GRK 110") == 83.5
    assert explore.average_score(data, "LAT 140") == 79.0
    assert explore.average_score(data, "HEB 250") is None


# ---- Your code must read the data, not hard-code the answers -----------------

def test_answers_follow_the_data(data):
    changed = copy.deepcopy(data)
    changed["institute"] = "Bison Institute"
    changed["departments"][0]["chair"]["office"] = {"building": "Cloister", "room": 99}
    changed["departments"][2]["courses"][0]["sections"][0]["max"] = 10
    changed["departments"][1]["courses"][0]["sections"][1]["instructor"] = "Aaron Abel"
    changed["scholars"]["S201"]["transcript"].append({"course": "HEB 250", "score": 64})

    assert explore.institute_name(changed) == "Bison Institute"
    assert explore.chair_office(changed, "LAT") == "Cloister, Room 99"
    assert explore.department_capacity(changed, "HEB") == 15
    assert explore.instructor_names(changed)[0] == "Aaron Abel"
    assert explore.scholar_score(changed, "S201", "HEB 250") == 64
    assert explore.average_score(changed, "HEB 250") == 64.0
