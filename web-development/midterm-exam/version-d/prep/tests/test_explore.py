import copy

import pytest

import explore


@pytest.fixture
def data():
    """A fresh copy of choir.json for every test."""
    return explore.load_data()


# ---- Level 1 -----------------------------------------------------------------

def test_school_name(data):
    assert explore.school_name(data) == "Magnificat Choir School"


def test_chapel_names(data):
    assert explore.chapel_names(data) == ["Cathedral", "St. Mark's", "Trinity"]


def test_find_chapel(data):
    assert explore.find_chapel(data, "MRK")["name"] == "St. Mark's"
    assert explore.find_chapel(data, "tri")["name"] == "Trinity"
    assert explore.find_chapel(data, "OKC") is None


def test_choirmaster_office(data):
    assert explore.choirmaster_office(data, "CAT") == "Song School, Door 4"
    assert explore.choirmaster_office(data, "TRI") == "Cloister, Door 7"
    assert explore.choirmaster_office(data, "OKC") is None


def test_chorister_guardian(data):
    assert explore.chorister_guardian(data, "C505") == "Sara Cohen"     # the guardian, not "Clara"
    assert explore.chorister_guardian(data, "C999") is None


# ---- Level 2 -----------------------------------------------------------------

def test_course_ids(data):
    assert explore.course_ids(data, "CAT") == ["CAT 100", "CAT 200"]
    assert explore.course_ids(data, "tri") == ["TRI 120", "TRI 220"]
    assert explore.course_ids(data, "OKC") == []


def test_find_course(data):
    assert explore.find_course(data, "MRK 250")["title"] == "Renaissance Polyphony"
    assert explore.find_course(data, "TRI 220")["price"] == 180
    assert explore.find_course(data, "CAT 999") is None
    assert explore.find_course(data, "OKC 100") is None
    assert explore.find_course(data, "YUK100") is None


def test_slot_days(data):
    assert explore.slot_days(data, "CAT 100", "PM") == ["T", "R"]
    assert explore.slot_days(data, "MRK 150", "SAT") == ["S"]
    assert explore.slot_days(data, "CAT 100", "EVE") is None
    assert explore.slot_days(data, "CAT 999", "AM") is None


def test_spots_left(data):
    yuk_100 = data["chapels"][0]["courses"][0]
    assert explore.spots_left(yuk_100["slots"][0]) == 0
    assert explore.spots_left(yuk_100["slots"][1]) == 3


# ---- Level 3 -----------------------------------------------------------------

def test_chorister_score(data):
    assert explore.chorister_score(data, "C505", "MRK 150") == 6
    assert explore.chorister_score(data, "C506", "TRI 120") == 9
    assert explore.chorister_score(data, "C501", "CAT 100") is None
    assert explore.chorister_score(data, "C999", "CAT 100") is None


def test_chapel_spots(data):
    assert explore.chapel_spots(data, "CAT") == 10
    assert explore.chapel_spots(data, "MRK") == 6
    assert explore.chapel_spots(data, "OKC") == 0


def test_chorister_slot_count(data):
    assert explore.chorister_slot_count(data, "C505") == 3
    assert explore.chorister_slot_count(data, "C501") == 2
    assert explore.chorister_slot_count(data, "C999") == 0


def test_director_names(data):
    assert explore.director_names(data) == [
        "Jada Price", "Leah Banks", "Owen Cruz", "Rex Holloway", "Tina Marsh",
    ]


def test_slots_on_day(data):
    assert explore.slots_on_day(data, "S") == ["CAT 100 AM", "MRK 150 SAT"]
    assert explore.slots_on_day(data, "W") == ["CAT 200 AM", "MRK 250 PM", "TRI 120 AM", "TRI 120 PM"]


def test_average_score(data):
    assert explore.average_score(data, "MRK 150") == 7.5
    assert explore.average_score(data, "TRI 120") == 8.0
    assert explore.average_score(data, "CAT 200") is None


# ---- Your code must read the data, not hard-code the answers -----------------

def test_answers_follow_the_data(data):
    changed = copy.deepcopy(data)
    changed["school"] = "Bison Choir"
    changed["chapels"][0]["choirmaster"]["office"] = {"building": "Vestry", "door": 12}
    changed["chapels"][1]["courses"][0]["slots"][0]["spots"] = 10
    changed["chapels"][2]["courses"][0]["slots"][1]["director"] = "Aaron Abel"
    changed["choristers"]["C501"]["history"].append({"course": "CAT 200", "score": 5})

    assert explore.school_name(changed) == "Bison Choir"
    assert explore.choirmaster_office(changed, "CAT") == "Vestry, Door 12"
    assert explore.chapel_spots(changed, "MRK") == 14
    assert explore.director_names(changed)[0] == "Aaron Abel"
    assert explore.chorister_score(changed, "C501", "CAT 200") == 5
    assert explore.average_score(changed, "CAT 200") == 5.0
