import copy

import pytest

import explore


@pytest.fixture
def data():
    """A fresh copy of school.json for every test."""
    return explore.load_data()


# ---- Level 1 -----------------------------------------------------------------

def test_academy_name(data):
    assert explore.academy_name(data) == "Redbud Classical Academy"


def test_campus_names(data):
    assert explore.campus_names(data) == ["Norman", "Edmond", "Shawnee"]


def test_find_campus(data):
    assert explore.find_campus(data, "EDM")["name"] == "Edmond"
    assert explore.find_campus(data, "shw")["name"] == "Shawnee"
    assert explore.find_campus(data, "OKC") is None


def test_headmaster_office(data):
    assert explore.headmaster_office(data, "NOR") == "Floor 2, Suite B"
    assert explore.headmaster_office(data, "SHW") == "Floor 3, Suite C"
    assert explore.headmaster_office(data, "OKC") is None


def test_pupil_name(data):
    assert explore.pupil_name(data, "P105") == "Emerson Lee"
    assert explore.pupil_name(data, "P999") is None


# ---- Level 2 -----------------------------------------------------------------

def test_subject_ids(data):
    assert explore.subject_ids(data, "NOR") == ["NOR 110", "NOR 210", "NOR 150"]
    assert explore.subject_ids(data, "SHW") == ["SHW 130"]
    assert explore.subject_ids(data, "OKC") == []


def test_find_subject(data):
    assert explore.find_subject(data, "EDM 320")["title"] == "Classical Astronomy"
    assert explore.find_subject(data, "NOR 150")["fee"] == 15
    assert explore.find_subject(data, "NOR 999") is None
    assert explore.find_subject(data, "OKC 110") is None
    assert explore.find_subject(data, "NOR110") is None


def test_section_days(data):
    assert explore.section_days(data, "NOR 110", "B") == ["T", "R"]
    assert explore.section_days(data, "SHW 130", "B") == ["W"]
    assert explore.section_days(data, "NOR 110", "Z") is None
    assert explore.section_days(data, "NOR 999", "A") is None


def test_seats_left(data):
    nor_110 = data["campuses"][0]["subjects"][0]
    assert explore.seats_left(nor_110["sections"][0]) == 0
    assert explore.seats_left(nor_110["sections"][1]) == 3


# ---- Level 3 -----------------------------------------------------------------

def test_pupil_mark(data):
    assert explore.pupil_mark(data, "P105", "EDM 120") == 3
    assert explore.pupil_mark(data, "P105", "SHW 130") == 4
    assert explore.pupil_mark(data, "P101", "NOR 110") is None
    assert explore.pupil_mark(data, "P999", "NOR 110") is None


def test_total_capacity(data):
    assert explore.total_capacity(data, "NOR") == 15
    assert explore.total_capacity(data, "EDM") == 8
    assert explore.total_capacity(data, "OKC") == 0


def test_pupil_section_count(data):
    assert explore.pupil_section_count(data, "P105") == 3
    assert explore.pupil_section_count(data, "P102") == 2
    assert explore.pupil_section_count(data, "P999") == 0


def test_tutor_names(data):
    assert explore.tutor_names(data) == [
        "Dana Whitfield", "Grace Okafor", "Jo Bennett",
        "Kai Morales", "Luis Herrera", "Priya Shah",
    ]


def test_sections_on_day(data):
    assert explore.sections_on_day(data, "T") == ["NOR 110 B", "NOR 150 A", "EDM 120 B", "EDM 320 A"]
    assert explore.sections_on_day(data, "W") == ["NOR 110 A", "NOR 210 A", "EDM 120 A", "SHW 130 A", "SHW 130 B"]


def test_average_mark(data):
    assert explore.average_mark(data, "NOR 110") == 4.5
    assert explore.average_mark(data, "EDM 120") == 3.5
    assert explore.average_mark(data, "EDM 320") is None


# ---- Your code must read the data, not hard-code the answers -----------------

def test_answers_follow_the_data(data):
    changed = copy.deepcopy(data)
    changed["academy"] = "Bison Academy"
    changed["campuses"][0]["headmaster"]["office"] = {"floor": 7, "suite": "Z"}
    changed["campuses"][1]["subjects"][0]["sections"][0]["capacity"] = 10
    changed["campuses"][2]["subjects"][0]["sections"][1]["tutor"] = "Aaron Abel"
    changed["pupils"]["P101"]["history"].append({"subject": "EDM 320", "mark": 2})

    assert explore.academy_name(changed) == "Bison Academy"
    assert explore.headmaster_office(changed, "NOR") == "Floor 7, Suite Z"
    assert explore.total_capacity(changed, "EDM") == 14
    assert explore.tutor_names(changed)[0] == "Aaron Abel"
    assert explore.pupil_mark(changed, "P101", "EDM 320") == 2
    assert explore.average_mark(changed, "EDM 320") == 2.0
