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
    return data["academy"] # get the academy from the data (line 17)


def campus_names(data):
    """Return a list of every campus's name, in the order they appear."""

    names = []

    for campus in data["campuses"]:
        names.append(campus["name"])
    return names


def find_campus(data, code):
    """Return the campus dict with this code (case-insensitive: "nor" works), or None."""
    # Hint: "campuses" is a LIST, so you have to loop to find one
    for campus in data["campuses"]:
        if campus["code"].lower() == code.lower():
            return campus


def headmaster_office(data, code):
    """Return the campus headmaster's office as a string like "Floor 2, Suite B".

    Return None if the campus does not exist.
    """
    # Hint: reuse find_campus(). The office is inside the headmaster.
    
    for campus in data["campuses"]:
            if campus["code"].lower() == code.lower():
                office = campus["headmaster"]["office"]
                return (f"Floor {office['floor']}, Suite {office['suite']}")


def pupil_name(data, pupil_id):
    """Return the pupil's name, or None if there is no such pupil."""
    # Hint: "pupils" is a DICT keyed by id, so no loop is needed.
    #       dict.get(key) returns None instead of raising KeyError.
    pupil = data["pupils"].get(pupil_id)

    if pupil is None:
        return None 
    
    else: 
        return pupil["name"]
   

# ---------------------------------------------------------------------------
# Level 2: building and parsing ids
# ---------------------------------------------------------------------------

def subject_ids(data, code):
    """Return the ids of every subject at one campus, like ["NOR 110", "NOR 210", ...].

    Return an empty list if the campus does not exist.
    """
    # Hint: an id is not stored anywhere. Build it: campus code + " " + subject number.

    ids = [] # empty box to collect all the answers

    for campus in data["campuses"]: # campus is an temporary value  that lets us pick one campus from the list of campuses 
        if campus["code"] == code: # if the code of our specified campus matches the specified "code"
            for subject in campus["subjects"]: # get one specific subject from "subjects" (which are within the campus)
                ids.append(f"{campus['code']} {subject['number']}") # add the campus Code and subject numnber to the "ids" variable to collect the right things 
        
    return ids


def find_subject(data, subject_id):
    """Given an id like "EDM 320", return that subject's dict, or None.

    Careful: "number" is an int in the data, but the id is a string.
    Return None for ids that aren't two words, like "EDM320".
    """
    parts = subject_id.split() # splits the subject id in two so then we can check if the ID and Number match 

    if len(parts) != 2: # checks if the subject_id is in the correct format (line 101)
        return None

    for campus in data["campuses"]: # find one camput in the list of campuses. "campus" stores the one campus that we are in 
        if campus["code"] == parts[0]: # if the code in split sunject idea (first "part") is the same as the code we are looking for:
            for subject in campus["subjects"]: # find the subject in the desired campus 
                if subject["number"] == int(parts[1]): # make sure that the subject numbner is not a string because it is a number in the JSON 
                    return subject # subject is storing the value 


def section_days(data, subject_id, section_id):
    """Return the list of days a section meets, e.g. section_days(data, "NOR 110", "B") -> ["T", "R"].
    Return None if the subject or section does not exist.
    """
    subject = find_subject(data, subject_id) # calls the previous function so that I do not have to write all the code to split the subject_id again

    if subject is None: # if subject does not exist, return none 
        return None

    # we have already found the correct subject through the use of "find_subject"
    for section in subject["sections"]: # "section" is now one section dictionary
        if section["section"] == section_id: # if the one section matches the prompted section: 
            return section["schedule"]["days"] # days is within schedule in the JSON 
    return None


def seats_left(cls):
    """Given ONE section dict, return how many open spots it has."""
    open_spots = cls["capacity"] - len(cls["enrolled"]) # Class capacity vs the amount(len) of people already enrolled 
    return open_spots
    


# ---------------------------------------------------------------------------
# Level 3: loops inside loops
# ---------------------------------------------------------------------------

def pupil_mark(data, pupil_id, subject_id):
    """Return the mark a pupil earned in a subject (from their history), or None.

    None if the pupil does not exist or has no mark for that subject.
    """
    pupil = data["pupils"].get(pupil_id) # getting a specifc pupil_id as the main pupil

    if pupil is None: # if it does not exist, return None
        return None 

    for record in pupil["history"]: # gets the history from the pupil dictionary  
        if record["subject"] == subject_id: # Checks whether this history item's subject matches the subject we are searching for
            return record["mark"] #if it matched, return the mark stored in that history item.


def total_capacity(data, code):
    """Return the total capacity of every section at one campus (0 if the campus does not exist)."""
    # Hint: two nested loops: subjects -> sections.

    total = 0

    for campus in data["campuses"]: 
        if campus["code"] == code: # again, make sure that the code matches the desired campus code
            for subject in campus["subjects"]:
                for section in subject["sections"]:
                    total += section["capacity"] # add the capacity of the section to "total"

    if code is None:
        return 0 
    
    return total


def pupil_section_count(data, pupil_id):
    """Return how many sections (at any campus) a pupil is enrolled for."""
    # Hint: three nested loops: campuses -> subjects -> sections.

    total = 0 # gives a variable to add the number of enrolled students in to 

    for campus in data["campuses"]: 
        for subject in campus["subjects"]:
            for section in subject["sections"]:
                if pupil_id in section["enrolled"]: # if the pupil_id is the correct one, then see if it is enrolled in this section 
                     total += 1 # if it is, add this count to the total 
    return total 

def tutor_names(data):
    """Return every tutor's name, each name once, sorted alphabetically."""

    names = set() # sets are like lists that remove duplicates 
    # this is useful because we only want each name once (line 189)

    for campus in data["campuses"]: 
            for subject in campus["subjects"]:
                for section in subject["sections"]:
                    names.add(section["tutor"])

    alphabetic_names = sorted(names) # this must go after the function because "names" is empty until after the loop 
    return alphabetic_names # sorted just sorts alphabetically through a set 


def sections_on_day(data, day):
    """Return every section that meets on one day, formatted like "NOR 110 A".

    Keep the order they appear in the data.
    """

    meetings_on_day = []

    for campus in data["campuses"]:
        for subject in campus["subjects"]:
            for section in subject["sections"]:
                    if day in section["schedule"]["days"]:
                        meetings_on_day.append(f"{campus['code']} {subject['number']} {section['section']}")      
    return meetings_on_day


def average_mark(data, subject_id):
    """Return the average mark pupils earned in a subject, rounded to 1 decimal place.

    Marks live in each pupil's "history". Return None if nobody has a mark for it.
    """
    # Hint: loop over data["pupils"].values().
    total = 0
    count = 0

    for pupil in data["pupils"].values():
        for record in pupil["history"]:
            if record["subject"] == subject_id:
                total += record["mark"]
                count += 1

    if count == 0:
        return None

    return round(total / count, 1)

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
