"""Midterm prep: get to know the Redbud Classical Academy data.

Fill in every function below. Each one takes `data` (the whole school.json,
as a dict) as its first parameter. Pull every answer OUT OF `data`; don't
type answers in. The last test changes the data to check this.

Run the tests with:            pytest
Run one group of tests with:   pytest -k find_subject
Try your functions by hand:    python explore.py
"""
import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "data" / "school.json"


def load_data():
    """Read data/school.json and return it as a Python dict. (Provided.)"""
    with open(DATA_FILE) as f:
        return json.load(f)


# ---------------------------------------------------------------------------
# Level 1: one lookup at a time
# ---------------------------------------------------------------------------

def academy_name(data):
    """Return the name of the academy, e.g. "Redbud Classical Academy"."""
    return None


def campus_names(data):
    """Return a list of every campus's name, in the order they appear."""
    return None


def find_campus(data, code):
    """Return the campus dict with this code (case-insensitive: "nor" works), or None."""
    # Hint: "campuses" is a LIST, so you have to loop to find one.
    return None


def headmaster_office(data, code):
    """Return the campus headmaster's office as a string like "Floor 2, Suite B".

    Return None if the campus does not exist.
    """
    # Hint: reuse find_campus(). The office is inside the headmaster.
    return None


def pupil_name(data, pupil_id):
    """Return the pupil's name, or None if there is no such pupil."""
    # Hint: "pupils" is a DICT keyed by id, so no loop is needed.
    #       dict.get(key) returns None instead of raising KeyError.
    return None


# ---------------------------------------------------------------------------
# Level 2: building and parsing ids
# ---------------------------------------------------------------------------

def subject_ids(data, code):
    """Return the ids of every subject at one campus, like ["NOR 110", "NOR 210", ...].

    Return an empty list if the campus does not exist.
    """
    # Hint: an id is not stored anywhere. Build it: campus code + " " + subject number.
    return None


def find_subject(data, subject_id):
    """Given an id like "EDM 320", return that subject's dict, or None.

    Careful: "number" is an int in the data, but the id is a string.
    Return None for ids that aren't two words, like "EDM320".
    """
    return None


def section_days(data, subject_id, section_id):
    """Return the list of days a section meets, e.g. section_days(data, "NOR 110", "B") -> ["T", "R"].

    Return None if the subject or section does not exist.
    """
    return None


def seats_left(cls):
    """Given ONE section dict, return how many open spots it has."""
    return None


# ---------------------------------------------------------------------------
# Level 3: loops inside loops
# ---------------------------------------------------------------------------

def pupil_mark(data, pupil_id, subject_id):
    """Return the mark a pupil earned in a subject (from their history), or None.

    None if the pupil does not exist or has no mark for that subject.
    """
    return None


def total_capacity(data, code):
    """Return the total capacity of every section at one campus (0 if the campus does not exist)."""
    # Hint: two nested loops: subjects -> sections.
    return None


def pupil_section_count(data, pupil_id):
    """Return how many sections (at any campus) a pupil is enrolled for."""
    # Hint: three nested loops: campuses -> subjects -> sections.
    return None


def tutor_names(data):
    """Return every tutor's name, each name once, sorted alphabetically."""
    return None


def sections_on_day(data, day):
    """Return every section that meets on one day, formatted like "NOR 110 A".

    Keep the order they appear in the data.
    """
    return None


def average_mark(data, subject_id):
    """Return the average mark pupils earned in a subject, rounded to 1 decimal place.

    Marks live in each pupil's "history". Return None if nobody has a mark for it.
    """
    # Hint: loop over data["pupils"].values().
    return None


if __name__ == "__main__":
    data = load_data()
    print("academy_name:", academy_name(data))
    print("campus_names:", campus_names(data))
    print("headmaster_office NOR:", headmaster_office(data, "NOR"))
    print("subject_ids NOR:", subject_ids(data, "NOR"))
    print("section_days NOR 110 B:", section_days(data, "NOR 110", "B"))
    print("total_capacity EDM:", total_capacity(data, "EDM"))
    print("tutor_names:", tutor_names(data))
    print("sections_on_day T:", sections_on_day(data, "T"))
    print("average_mark NOR 110:", average_mark(data, "NOR 110"))
