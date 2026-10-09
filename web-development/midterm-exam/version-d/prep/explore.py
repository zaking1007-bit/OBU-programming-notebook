"""Midterm prep: get to know the Magnificat Choir School data.

Fill in every function below. Each one takes `data` (the whole choir.json,
as a dict) as its first parameter. Pull every answer OUT OF `data`; don't
type answers in. The last test changes the data to check this.

Run the tests with:            pytest
Run one group of tests with:   pytest -k find_course
Try your functions by hand:    python explore.py
"""
import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "data" / "choir.json"


def load_data():
    """Read data/choir.json and return it as a Python dict. (Provided.)"""
    with open(DATA_FILE) as f:
        return json.load(f)


# ---------------------------------------------------------------------------
# Level 1: one lookup at a time
# ---------------------------------------------------------------------------

def school_name(data):
    """Return the name of the school, e.g. "Magnificat Choir School"."""
    return None


def chapel_names(data):
    """Return a list of every chapel's name, in the order they appear."""
    return None


def find_chapel(data, code):
    """Return the chapel dict with this code (case-insensitive: "cat" works), or None."""
    # Hint: "chapels" is a LIST, so you have to loop to find one.
    return None


def choirmaster_office(data, code):
    """Return the choirmaster's office as a string like "Song School, Door 4".

    Return None if the chapel does not exist.
    """
    # Hint: reuse find_chapel(). The office is inside the choirmaster.
    return None


def chorister_guardian(data, chorister_id):
    """Return the name of the chorister's GUARDIAN (not the chorister), or None if there is no such chorister."""
    # Hint: "choristers" is a DICT keyed by id, so no loop is needed.
    #       dict.get(key) returns None instead of raising KeyError.
    return None


# ---------------------------------------------------------------------------
# Level 2: building and parsing ids
# ---------------------------------------------------------------------------

def course_ids(data, code):
    """Return the ids of every course at one chapel, like ["CAT 100", "CAT 200"].

    Return an empty list if the chapel does not exist.
    """
    # Hint: an id is not stored anywhere. Build it: chapel code + " " + course number.
    return None


def find_course(data, course_id):
    """Given an id like "MRK 250", return that course's dict, or None.

    Careful: "number" is an int in the data, but the id is a string.
    Return None for ids that aren't two words, like "MOO250".
    """
    return None


def slot_days(data, course_id, slot_id):
    """Return the list of days a slot meets, e.g. slot_days(data, "CAT 100", "PM") -> ["T", "R"].

    Return None if the course or slot does not exist.
    """
    return None


def spots_left(slot):
    """Given ONE slot dict, return how many open spots it has."""
    return None


# ---------------------------------------------------------------------------
# Level 3: loops inside loops
# ---------------------------------------------------------------------------

def chorister_score(data, chorister_id, course_id):
    """Return the score a chorister earned in a course (from their history), or None.

    None if the chorister does not exist or has no score for that course.
    """
    return None


def chapel_spots(data, code):
    """Return the total spots in every slot at one chapel (0 if the chapel does not exist)."""
    # Hint: two nested loops: courses -> slots.
    return None


def chorister_slot_count(data, chorister_id):
    """Return how many slots (at any chapel) a chorister is in."""
    # Hint: three nested loops: chapels -> courses -> slots.
    return None


def director_names(data):
    """Return every slot director's name, each name once, sorted alphabetically."""
    return None


def slots_on_day(data, day):
    """Return every slot that meets on one day, formatted like "CAT 100 AM".

    Keep the order they appear in the data.
    """
    return None


def average_score(data, course_id):
    """Return the average score choristers earned in a course, rounded to 1 decimal place.

    Scores live in each chorister's "history". Return None if no chorister has a score for it.
    """
    # Hint: loop over data["choristers"].values().
    return None


if __name__ == "__main__":
    data = load_data()
    print("school_name:", school_name(data))
    print("chapel_names:", chapel_names(data))
    print("choirmaster_office CAT:", choirmaster_office(data, "CAT"))
    print("course_ids MRK:", course_ids(data, "MRK"))
    print("slot_days CAT 100 PM:", slot_days(data, "CAT 100", "PM"))
    print("chapel_spots TRI:", chapel_spots(data, "TRI"))
    print("director_names:", director_names(data))
    print("slots_on_day S:", slots_on_day(data, "S"))
    print("average_score MRK 150:", average_score(data, "MRK 150"))
