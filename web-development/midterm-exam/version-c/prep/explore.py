"""Midterm prep: get to know the St. Jerome Institute of Ancient Languages data.

Fill in every function below. Each one takes `data` (the whole languages.json,
as a dict) as its first parameter. Pull every answer OUT OF `data`; don't
type answers in. The last test changes the data to check this.

Run the tests with:            pytest
Run one section of tests with:   pytest -k find_course
Try your functions by hand:    python explore.py
"""
import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "data" / "languages.json"


def load_data():
    """Read data/languages.json and return it as a Python dict. (Provided.)"""
    with open(DATA_FILE) as f:
        return json.load(f)


# ---------------------------------------------------------------------------
# Level 1: one lookup at a time
# ---------------------------------------------------------------------------

def institute_name(data):
    """Return the name of the institute, e.g. "St. Jerome Institute of Ancient Languages"."""
    # The institute name is stored directly at the top level of the JSON dict.
    return data["institute"]


def department_names(data):
    """Return a list of every department's name, in the order they appear."""
    # "departments" is a list, so we gather each department's "name" in order.
    return [department["name"] for department in data["departments"]]


def find_department(data, code):
    """Return the department dict with this code (case-insensitive: "lat" works), or None."""
    # Hint: "departments" is a LIST, so you have to loop to find one.
    # Compare case-insensitively so both "LAT" and "lat" work.
    for department in data["departments"]:
        if department["code"].lower() == code.lower():
            return department
    return None


def chair_office(data, code):
    """Return the department chair's office as a string like "Old Library, Room 3".

    Return None if the department does not exist.
    """
    # Hint: reuse find_department(). The office is inside the chair.
    department = find_department(data, code)
    if department is None:
        return None

    office = department["chair"]["office"]
    return f"{office['building']}, Room {office['room']}"


def scholar_name(data, scholar_id):
    """Return the scholar's name, or None if there is no such scholar."""
    # Hint: "scholars" is a DICT keyed by id, so no loop is needed.
    #       dict.get(key) returns None instead of raising KeyError.
    scholar = data["scholars"].get(scholar_id)
    if scholar is None:
        return None
    return scholar["name"]


# ---------------------------------------------------------------------------
# Level 2: building and parsing ids
# ---------------------------------------------------------------------------

def course_ids(data, code):
    """Return the ids of every course at one department, like ["LAT 140", "LAT 240"].

    Return an empty list if the department does not exist.
    """
    # Hint: an id is not stored anywhere. Build it: department code + " " + course number.
    department = find_department(data, code)
    if department is None:
        return []

    ids = []
    for course in department["courses"]:
        ids.append(f"{department['code']} {course['number']}")
    return ids


def find_course(data, course_id):
    """Given an id like "HEB 250", return that course's dict, or None.

    Careful: "number" is an int in the data, but the id is a string.
    Return None for ids that aren't two words, like "GLS250".
    """
    # Split the id into its department code and number, then compare to the JSON data.
    parts = course_id.split()
    if len(parts) != 2:
        return None

    for department in data["departments"]:
        if department["code"] == parts[0]:
            for course in department["courses"]:
                if course["number"] == int(parts[1]):
                    return course
    return None


def section_days(data, course_id, section_id):
    """Return the list of days a section meets, e.g. section_days(data, "LAT 140", "01") -> ["T", "R"].

    Return None if the course or section does not exist.
    """
    # Find the course first, then look through that course's sections for the matching ID.
    course = find_course(data, course_id)
    if course is None:
        return None

    for section in course["sections"]:
        if section["section"] == section_id:
            return section["meets"]["days"]
    return None


def openings(section):
    """Given ONE section dict, return how many open spots it has."""
    # Open seats = total seats "max" minus the number currently enrolled.
    return section["max"] - len(section["enrolled"])


# ---------------------------------------------------------------------------
# Level 3: loops inside loops
# ---------------------------------------------------------------------------

def scholar_score(data, scholar_id, course_id):
    """Return the score a scholar earned in a course (from their transcript), or None.

    None if the scholar does not exist or has no score for that course.
    """
    # Look up the scholar, then scan their transcript for the matching course.
    scholar = data["scholars"].get(scholar_id)
    if scholar is None:
        return None

    for record in scholar["transcript"]:
        if record["course"] == course_id:
            return record["score"]
    return None


def department_capacity(data, code):
    """Return the total "max" of every section at one department (0 if the department does not exist)."""
    # Hint: two nested loops: courses -> sections.
    department = find_department(data, code)
    if department is None:
        return 0

    total = 0
    for course in department["courses"]:
        for section in course["sections"]:
            total += section["max"]
    return total


def scholar_section_count(data, scholar_id):
    """Return how many sections (at any department) a scholar is enrolled in."""
    # Hint: three nested loops: departments -> courses -> sections.
    count = 0
    for department in data["departments"]:
        for course in department["courses"]:
            for section in course["sections"]:
                if scholar_id in section["enrolled"]:
                    count += 1
    return count


def instructor_names(data):
    """Return every instructor's name, each name once, sorted alphabetically."""
    # Collect names in a set to avoid duplicates, then sort the final list.
    names = set()
    for department in data["departments"]:
        for course in department["courses"]:
            for section in course["sections"]:
                names.add(section["instructor"])
    return sorted(names)


def sections_on_day(data, day):
    """Return every section that meets on one day, formatted like "LAT 140 01".

    Keep the order they appear in the data.
    """
    sections = []
    for department in data["departments"]:
        for course in department["courses"]:
            for section in course["sections"]:
                if day in section["meets"]["days"]:
                    sections.append(f'{department["code"]} {course["number"]} {section["section"]}')
    return sections


def average_score(data, course_id):
    """Return the average score scholars earned in a course, rounded to 1 decimal place.

    Scores live in each scholar's "transcript". Return None if nobody has a score for it.
    """
    # Hint: loop over data["scholars"].values().
    total = 0
    count = 0

    for scholar in data["scholars"].values():
        for record in scholar.get("transcript", []):
            if record.get("course") == course_id:
                total += record["score"]
                count += 1

    if count == 0:
        return None
    return round(total / count, 1)


if __name__ == "__main__":
    data = load_data()
    print("institute_name:", institute_name(data))
    print("department_names:", department_names(data))
    print("chair_office LAT:", chair_office(data, "LAT"))
    print("course_ids GRK:", course_ids(data, "GRK"))
    print("section_days LAT 140 01:", section_days(data, "LAT 140", "01"))
    print("department_capacity HEB:", department_capacity(data, "HEB"))
    print("instructor_names:", instructor_names(data))
    print("sections_on_day F:", sections_on_day(data, "F"))
    print("average_score GRK 110:", average_score(data, "GRK 110"))
