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
    # Top-level JSON key: "college" stores the school name as a string.
    return data["college"]


def house_names(data):
    """Return a list of every house's name, in the order they appear."""
    # "houses" is a list of house dictionaries, so we pull the "name" field from each one.
    return [house["name"] for house in data["houses"]]


def find_house(data, code):
    """Return the house dict with this code (case-insensitive: "aug" works), or None."""
    # Hint: "houses" is a LIST, so you have to loop to find one.
    # Check each house's code against the requested code, ignoring case differences.
    for house in data["houses"]:
        if house["code"].lower() == code.lower():
            return house
    return None


def dean_study(data, code):
    """Return the house dean's study as a string like "East Wing, Room 104".

    Return None if the house does not exist.
    """
    # Hint: reuse find_house(). The study is inside the dean.
    # Find the matching house first; if it is missing, return None immediately.
    house = find_house(data, code)
    if house is None:
        return None

    # The dean's office location is nested under: house -> dean -> study.
    study = house["dean"]["study"]
    return f"{study['wing']} Wing, Room {study['room']}"


def student_name(data, student_id):
    """Return the student's name, or None if there is no such student."""
    # Hint: "students" is a DICT keyed by id, so no loop is needed.
    #       dict.get(key) returns None instead of raising KeyError.
    # Access the student dict by its unique ID; if it is not there, return None.
    student = data["students"].get(student_id)
    if student is None:
        return None
    return student["name"]


# ---------------------------------------------------------------------------
# Level 2: building and parsing ids
# ---------------------------------------------------------------------------

def seminar_ids(data, code):
    """Return the ids of every seminar at one house, like ["AUG 201", "AUG 301", ...].

    Return an empty list if the house does not exist.
    """
    # Hint: an id is not stored anywhere. Build it: house code + " " + seminar number.
    # Find the house first; if it does not exist, return an empty list.
    house = find_house(data, code)
    if house is None:
        return []

    # Each seminar ID is built from the house code and the seminar number.
    ids = []
    for seminar in house["seminars"]:
        ids.append(f"{house['code']} {seminar['number']}")
    return ids


def find_seminar(data, seminar_id):
    """Given an id like "BEN 310", return that seminar's dict, or None.

    Careful: "number" is an int in the data, but the id is a string.
    Return None for ids that aren't two words, like "NWS310".
    """
    # Split the seminar ID into the house code and seminar number.
    parts = seminar_id.split()
    if len(parts) != 2:
        return None

    # Look through every house and every seminar to match the requested course ID.
    for house in data["houses"]:
        if house["code"] == parts[0]:
            for seminar in house["seminars"]:
                if seminar["number"] == int(parts[1]):
                    return seminar
    return None


def table_days(data, seminar_id, table_id):
    """Return the list of days a table meets, e.g. table_days(data, "AUG 201", "T2") -> ["T", "R"].

    Return None if the seminar or table does not exist.
    """
    # Get the seminar by its ID, then scan its tables for the right table label.
    seminar = find_seminar(data, seminar_id)
    if seminar is None:
        return None

    for table in seminar["tables"]:
        if table["table"] == table_id:
            # The schedule is nested under: table -> meets -> days.
            return table["meets"]["days"]
    return None


def seats_left(table):
    """Given ONE table dict, return how many open seats it has."""
    # The number of open seats is total seat capacity minus the number of registered students.
    return table["seats"] - len(table["registered"])


# ---------------------------------------------------------------------------
# Level 3: loops inside loops
# ---------------------------------------------------------------------------

def student_stars(data, student_id, seminar_id):
    """Return the stars a student gave a seminar in their history, or None.

    None if the student does not exist or never rated that seminar.
    """
    # Look up the student and then scan their history for the requested seminar.
    student = data["students"].get(student_id)
    if student is None:
        return None

    for record in student["history"]:
        if record["seminar"] == seminar_id:
            return record["stars"]

    return None


def total_seats(data, code):
    """Return the total seats in every table at one house (0 if the house does not exist)."""
    # Hint: two nested loops: seminars -> tables.
    # Find the house first, then add the seat count for every table in every seminar.
    house = find_house(data, code)
    if house is None:
        return 0

    total = 0
    for seminar in house["seminars"]:
        for table in seminar["tables"]:
            total += table["seats"]
    return total


def student_table_count(data, student_id):
    """Return how many tables (at any house) a student is registered for."""
    # Hint: three nested loops: houses -> seminars -> tables.
    # Walk the full dataset and count each table where the student appears in "registered".
    count = 0
    for house in data["houses"]:
        for seminar in house["seminars"]:
            for table in seminar["tables"]:
                if student_id in table["registered"]:
                    count += 1
    return count


def leader_names(data):
    """Return every table leader's name, each name once, sorted alphabetically."""
    # Use a set to deduplicate names, then sort the final unique list.
    names = set()
    for house in data["houses"]:
        for seminar in house["seminars"]:
            for table in seminar["tables"]:
                names.add(table["leader"])
    return sorted(names)


def tables_on_day(data, day):
    """Return every table that meets on one day, formatted like "AUG 201 T1".

    Keep the order they appear in the data.
    """
    # Search every table and keep the ones whose days include the requested day.
    tables = []
    for house in data["houses"]:
        for seminar in house["seminars"]:
            for table in seminar["tables"]:
                if day in table["meets"]["days"]:
                    tables.append(f'{house["code"]} {seminar["number"]} {table["table"]}')
    return tables


def average_stars(data, seminar_id):
    """Return the average stars students gave a seminar, rounded to 1 decimal place.

    Stars live in each student's "history". Return None if nobody rated it.
    """
    # Hint: loop over data["students"].values().
    # Sum all star ratings for the requested seminar, then divide by the number of ratings.
    total = 0
    count = 0

    for student in data["students"].values():
        for record in student.get("history", []):
            if record.get("seminar") == seminar_id:
                total += record["stars"]
                count += 1

    if count == 0:
        return None

    return round(total / count, 1)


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
