import copy

import pytest

import explore


@pytest.fixture
def data():
    """A fresh copy of great_books.json for every test."""
    return explore.load_data()


# ---- Level 1 -----------------------------------------------------------------

def test_college_name(data):
    assert explore.college_name(data) == "Kingsfield College Great Books Program"


def test_house_names(data):
    assert explore.house_names(data) == ["Augustine House", "Benedict House", "Macrina House"]


def test_find_house(data):
    assert explore.find_house(data, "BEN")["name"] == "Benedict House"
    assert explore.find_house(data, "mac")["name"] == "Macrina House"
    assert explore.find_house(data, "OKC") is None


def test_dean_study(data):
    assert explore.dean_study(data, "AUG") == "East Wing, Room 104"
    assert explore.dean_study(data, "MAC") == "West Wing, Room 7"
    assert explore.dean_study(data, "OKC") is None


def test_student_name(data):
    assert explore.student_name(data, "S306") == "Farah Ali"
    assert explore.student_name(data, "S999") is None


# ---- Level 2 -----------------------------------------------------------------

def test_seminar_ids(data):
    assert explore.seminar_ids(data, "AUG") == ["AUG 201", "AUG 301", "AUG 220"]
    assert explore.seminar_ids(data, "MAC") == ["MAC 230"]
    assert explore.seminar_ids(data, "OKC") == []


def test_find_seminar(data):
    assert explore.find_seminar(data, "BEN 310")["title"] == "Virgil's Aeneid"
    assert explore.find_seminar(data, "AUG 201")["cost"] == 0
    assert explore.find_seminar(data, "AUG 999") is None
    assert explore.find_seminar(data, "OKC 201") is None
    assert explore.find_seminar(data, "DTN201") is None


def test_table_days(data):
    assert explore.table_days(data, "AUG 201", "T2") == ["T", "R"]
    assert explore.table_days(data, "MAC 230", "T1") == ["W"]
    assert explore.table_days(data, "AUG 201", "T9") is None
    assert explore.table_days(data, "AUG 999", "T1") is None


def test_seats_left(data):
    dtn_201 = data["houses"][0]["seminars"][0]
    assert explore.seats_left(dtn_201["tables"][0]) == 0
    assert explore.seats_left(dtn_201["tables"][1]) == 3


# ---- Level 3 -----------------------------------------------------------------

def test_student_stars(data):
    assert explore.student_stars(data, "S305", "BEN 210") == 4
    assert explore.student_stars(data, "S304", "AUG 201") == 2
    assert explore.student_stars(data, "S301", "AUG 201") is None
    assert explore.student_stars(data, "S999", "AUG 201") is None


def test_total_seats(data):
    assert explore.total_seats(data, "AUG") == 12
    assert explore.total_seats(data, "BEN") == 8
    assert explore.total_seats(data, "OKC") == 0


def test_student_table_count(data):
    assert explore.student_table_count(data, "S306") == 3
    assert explore.student_table_count(data, "S302") == 2
    assert explore.student_table_count(data, "S999") == 0


def test_leader_names(data):
    assert explore.leader_names(data) == [
        "Grace Kim", "Hana Sato", "Ivy Chen",
        "Marcus Bell", "Omar Haddad", "Rosa Delgado",
    ]


def test_tables_on_day(data):
    assert explore.tables_on_day(data, "T") == ["AUG 201 T2", "AUG 220 T1", "BEN 310 T1"]
    assert explore.tables_on_day(data, "F") == ["AUG 301 T1", "BEN 210 T2", "MAC 230 T2"]


def test_average_stars(data):
    assert explore.average_stars(data, "BEN 210") == 4.0
    assert explore.average_stars(data, "AUG 201") == 3.5
    assert explore.average_stars(data, "AUG 220") is None


# ---- Your code must read the data, not hard-code the answers -----------------

def test_answers_follow_the_data(data):
    changed = copy.deepcopy(data)
    changed["college"] = "Bison Books"
    changed["houses"][0]["dean"]["study"] = {"wing": "South", "room": 9}
    changed["houses"][1]["seminars"][0]["tables"][0]["seats"] = 10
    changed["houses"][2]["seminars"][0]["tables"][1]["leader"] = "Aaron Abel"
    changed["students"]["S301"]["history"].append({"seminar": "AUG 220", "stars": 2})

    assert explore.college_name(changed) == "Bison Books"
    assert explore.dean_study(changed, "AUG") == "South Wing, Room 9"
    assert explore.total_seats(changed, "BEN") == 15
    assert explore.leader_names(changed)[0] == "Aaron Abel"
    assert explore.student_stars(changed, "S301", "AUG 220") == 2
    assert explore.average_stars(changed, "AUG 220") == 2.0
