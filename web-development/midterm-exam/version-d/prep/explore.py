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
    # The school name is stored at the top level of the JSON object.
    return data["school"]


def chapel_names(data):
    """Return a list of every chapel's name, in the order they appear."""
    # "chapels" is a list, so we collect the name from each item in order.
    return [chapel["name"] for chapel in data["chapels"]]


def find_chapel(data, code):
    """Return the chapel dict with this code (case-insensitive: "cat" works), or None."""
    # Hint: "chapels" is a LIST, so you have to loop to find one.
    for chapel in data["chapels"]:
        if chapel["code"].lower() == code.lower():
            return chapel
    return None


def choirmaster_office(data, code):
    """Return the choirmaster's office as a string like "Song School, Door 4".

    Return None if the chapel does not exist.
    """
    # Hint: reuse find_chapel(). The office is inside the choirmaster.
    chapel = find_chapel(data, code)
    if chapel is None:
        return None

    office = chapel["choirmaster"]["office"]
    return f"{office['building']}, Door {office['door']}"


def chorister_guardian(data, chorister_id):
    """Return the name of the chorister's GUARDIAN (not the chorister), or None if there is no such chorister."""
    # Hint: "choristers" is a DICT keyed by id, so no loop is needed.
    #       dict.get(key) returns None instead of raising KeyError.
    chorister = data["choristers"].get(chorister_id)
    if chorister is None:
        return None
    return chorister["guardian"]


# ---------------------------------------------------------------------------
# Level 2: building and parsing ids
# ---------------------------------------------------------------------------

def course_ids(data, code):
    """Return the ids of every course at one chapel, like ["CAT 100", "CAT 200"].

    Return an empty list if the chapel does not exist.
    """
    # Hint: an id is not stored anywhere. Build it: chapel code + " " + course number.
    chapel = find_chapel(data, code)
    if chapel is None:
        return []

    ids = []
    for course in chapel["courses"]:
        ids.append(f"{chapel['code']} {course['number']}")
    return ids


def find_course(data, course_id):
    """Given an id like "MRK 250", return that course's dict, or None.

    Careful: "number" is an int in the data, but the id is a string.
    Return None for ids that aren't two words, like "MOO250".
    """
    # Split the id into code and number, then match that data in the nested JSON.
    parts = course_id.split()
    if len(parts) != 2:
        return None

    for chapel in data["chapels"]:
        if chapel["code"] == parts[0]:
            for course in chapel["courses"]:
                if course["number"] == int(parts[1]):
                    return course
    return None


def slot_days(data, course_id, slot_id):
    """Return the list of days a slot meets, e.g. slot_days(data, "CAT 100", "PM") -> ["T", "R"].

    Return None if the course or slot does not exist.
    """
    # Find the course, then search for the matching slot within that course.
    course = find_course(data, course_id)
    if course is None:
        return None

    for slot in course["slots"]:
        if slot["slot"] == slot_id:
            return slot["schedule"]["days"]
    return None


def spots_left(slot):
    """Given ONE slot dict, return how many open spots it has."""
    # Open spots = total capacity minus how many choristers are already enrolled.
    return slot["spots"] - len(slot["choristers"])


# ---------------------------------------------------------------------------
# Level 3: loops inside loops
# ---------------------------------------------------------------------------

def chorister_score(data, chorister_id, course_id):
    """Return the score a chorister earned in a course (from their history), or None.

    None if the chorister does not exist or has no score for that course.
    """
    # Search the chorister's history for a transcript entry matching the course in question.
    chorister = data["choristers"].get(chorister_id)
    if chorister is None:
        return None

    for record in chorister["history"]:
        if record["course"] == course_id:
            return record["score"]
    return None


def chapel_spots(data, code):
    """Return the total spots in every slot at one chapel (0 if the chapel does not exist)."""
    # Hint: two nested loops: courses -> slots.
    chapel = find_chapel(data, code)
    if chapel is None:
        return 0

    total = 0
    for course in chapel["courses"]:
        for slot in course["slots"]:
            total += slot["spots"]
    return total


def chorister_slot_count(data, chorister_id):
    """Return how many slots (at any chapel) a chorister is in."""
    # Hint: three nested loops: chapels -> courses -> slots.
    count = 0
    for chapel in data["chapels"]:
        for course in chapel["courses"]:
            for slot in course["slots"]:
                if chorister_id in slot["choristers"]:
                    count += 1
    return count


def director_names(data):
    """Return every slot director's name, each name once, sorted alphabetically."""
    # Record the names in a set so duplicates are removed, then sort them.
    names = set()
    for chapel in data["chapels"]:
        for course in chapel["courses"]:
            for slot in course["slots"]:
                names.add(slot["director"])
    return sorted(names)


def slots_on_day(data, day):
    """Return every slot that meets on one day, formatted like "CAT 100 AM".

    Keep the order they appear in the data.
    """
    slots = []
    for chapel in data["chapels"]:
        for course in chapel["courses"]:
            for slot in course["slots"]:
                if day in slot["schedule"]["days"]:
                    slots.append(f'{chapel["code"]} {course["number"]} {slot["slot"]}')
    return slots


def average_score(data, course_id):
    """Return the average score choristers earned in a course, rounded to 1 decimal place.

    Scores live in each chorister's "history". Return None if no chorister has a score for it.
    """
    # Hint: loop over data["choristers"].values().
    total = 0
    count = 0

    for chorister in data["choristers"].values():
        for record in chorister.get("history", []):
            if record.get("course") == course_id:
                total += record["score"]
                count += 1

    if count == 0:
        return None
    return round(total / count, 1)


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
