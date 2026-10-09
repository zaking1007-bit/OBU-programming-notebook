"""Midterm prep: get to know the Kingsfield College Great Books Program data.

Fill in every function below. Each one takes `data` (the whole great_books.json,
as a dict) as its first parameter. Pull every answer OUT OF `data`; don't
type answers in. The last test changes the data to check this.

Run the tests with:            pytest
Run one group of tests with:   pytest -k find_seminar
Try your functions by hand:    python explore.py
"""
import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "data" / "great_books.json"


def load_data():
    """Read data/great_books.json and return it as a Python dict. (Provided.)"""
    with open(DATA_FILE) as f:
        return json.load(f)


# ---------------------------------------------------------------------------
# Level 1: one lookup at a time
# ---------------------------------------------------------------------------

def college_name(data):
    """Return the name of the college, e.g. "Kingsfield College Great Books Program"."""
    return None


def house_names(data):
    """Return a list of every house's name, in the order they appear."""
    return None


def find_house(data, code):
    """Return the house dict with this code (case-insensitive: "aug" works), or None."""
    # Hint: "houses" is a LIST, so you have to loop to find one.
    return None


def dean_study(data, code):
    """Return the house dean's study as a string like "East Wing, Room 104".

    Return None if the house does not exist.
    """
    # Hint: reuse find_house(). The study is inside the dean.
    return None


def student_name(data, student_id):
    """Return the student's name, or None if there is no such student."""
    # Hint: "students" is a DICT keyed by id, so no loop is needed.
    #       dict.get(key) returns None instead of raising KeyError.
    return None


# ---------------------------------------------------------------------------
# Level 2: building and parsing ids
# ---------------------------------------------------------------------------

def seminar_ids(data, code):
    """Return the ids of every seminar at one house, like ["AUG 201", "AUG 301", ...].

    Return an empty list if the house does not exist.
    """
    # Hint: an id is not stored anywhere. Build it: house code + " " + seminar number.
    return None


def find_seminar(data, seminar_id):
    """Given an id like "BEN 310", return that seminar's dict, or None.

    Careful: "number" is an int in the data, but the id is a string.
    Return None for ids that aren't two words, like "NWS310".
    """
    return None


def table_days(data, seminar_id, table_id):
    """Return the list of days a table meets, e.g. table_days(data, "AUG 201", "T2") -> ["T", "R"].

    Return None if the seminar or table does not exist.
    """
    return None


def seats_left(table):
    """Given ONE table dict, return how many open seats it has."""
    return None


# ---------------------------------------------------------------------------
# Level 3: loops inside loops
# ---------------------------------------------------------------------------

def student_stars(data, student_id, seminar_id):
    """Return the stars a student gave a seminar in their history, or None.

    None if the student does not exist or never rated that seminar.
    """
    return None


def total_seats(data, code):
    """Return the total seats in every table at one house (0 if the house does not exist)."""
    # Hint: two nested loops: seminars -> tables.
    return None


def student_table_count(data, student_id):
    """Return how many tables (at any house) a student is registered for."""
    # Hint: three nested loops: houses -> seminars -> tables.
    return None


def leader_names(data):
    """Return every table leader's name, each name once, sorted alphabetically."""
    return None


def tables_on_day(data, day):
    """Return every table that meets on one day, formatted like "AUG 201 T1".

    Keep the order they appear in the data.
    """
    return None


def average_stars(data, seminar_id):
    """Return the average stars students gave a seminar, rounded to 1 decimal place.

    Stars live in each student's "history". Return None if nobody rated it.
    """
    # Hint: loop over data["students"].values().
    return None


if __name__ == "__main__":
    data = load_data()
    print("college_name:", college_name(data))
    print("house_names:", house_names(data))
    print("dean_study AUG:", dean_study(data, "AUG"))
    print("seminar_ids AUG:", seminar_ids(data, "AUG"))
    print("table_days AUG 201 T2:", table_days(data, "AUG 201", "T2"))
    print("total_seats BEN:", total_seats(data, "BEN"))
    print("leader_names:", leader_names(data))
    print("tables_on_day T:", tables_on_day(data, "T"))
    print("average_stars BEN 210:", average_stars(data, "BEN 210"))
