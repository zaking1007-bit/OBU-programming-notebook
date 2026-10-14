import json
from pathlib import Path

from fastapi import FastAPI, HTTPException, Response

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "school.json"


def load_school():
    """Read data/school.json and return it as a Python dict."""
    with open(DATA_FILE) as f:
        return json.load(f)


app = FastAPI()

# All of the academy's data lives in this one nested dict. Always read and write
# through `school` directly -- don't copy pieces of it into other globals.
school = load_school()


# ===========================================================================
# Helpers (provided)
# ===========================================================================

def find_campus(code):
    """Return the campus dict whose "code" matches (case-insensitive), or None.

    Also None when code isn't a string (for example, null in a JSON body).
    """
    if not isinstance(code, str):
        return None
    for campus in school["campuses"]:
        if campus["code"] == code.upper():
            return campus
    return None


def subject_id(campus, subject):
    """Build the id string for a subject, e.g. "NOR 110"."""
    return f"{campus['code']} {subject['number']}"


def seats_left(cls):
    """Return how many open spots one section has."""
    return cls["capacity"] - len(cls["enrolled"])


def is_whole_number(value, low, high=None):
    """True when value is a whole number from low to high (no upper limit if high is None).

    JSON true and false arrive as Python True and False, which Python also counts
    as ints. This returns False for them.
    """
    if isinstance(value, bool) or not isinstance(value, int):
        return False
    return value >= low and (high is None or value <= high)

# ===========================================================================
# Examples (provided)
# ===========================================================================

@app.get("/")
def read_root():
    return {"academy": school["academy"], "season": school["season"]}


@app.get("/campuses")
def list_campuses():
    campuses = []
    for campus in school["campuses"]:
        campuses.append({"code": campus["code"], "name": campus["name"]})
    return {"count": len(campuses), "campuses": campuses}


@app.post("/echo")
def echo(body: dict):
    """Returns whatever JSON body you send. Use it to experiment with curl."""
    return {"you_sent": body, "keys": list(body.keys())}


# ===========================================================================
# PART 1 -- IN CLASS (50 minutes, 40 points)
#
# Upload this file to Canvas before you leave class. Part 1 is graded from
# that upload.
# ===========================================================================

# ---- A1 (8 points) --------------------------------------------------------
@app.get("/campuses/{code}")
def get_campus(code: str):
    """Summarize one campus.

    GET /campuses/NOR ->
        {"code": "NOR", "name": "Norman", "headmaster": "Dana Whitfield",
         "phone": "405-555-0141", "office": "Floor 2, Suite B",
         "subjects": 3, "sections": 4}

    "subjects" is how many subjects the campus has.
    "sections" is how many sections there are across ALL of its subjects.
    404 if the campus does not exist.
    """
    for campus in school["campuses"]:
        if campus["code"].lower() == code.lower():

            total_subjects = len(campus["subjects"])
            total_sections = 0

            for subject in campus["subjects"]:
                total_sections += len(subject["sections"])

            return {
                "code": campus["code"],
                "name": campus["name"],
                "headmaster": campus["headmaster"]["name"],
                "phone": campus["headmaster"]["phone"],
                "office": f"Floor {campus['headmaster']['office']['floor']}, Suite {campus['headmaster']['office']['suite']}",
                "subjects": total_subjects,
                "sections": total_sections
            }

    raise HTTPException(status_code=404, detail="Campus does not exist")
    

# ---- A2 (8 points) --------------------------------------------------------
@app.get("/campuses/{code}/subjects/{number}")
def get_subject(code: str, number: int):
    """Show one subject and its sections.

    GET /campuses/NOR/subjects/110 ->
        {"id": "NOR 110", "title": "Latin I", "fee": 20, "requires": [],
         "sections": [
            {"section": "A", "tutor": "Kai Morales", "days": ["M", "W"],
             "time": "08:00", "seats_left": 0},
            ...
         ]}

    404 if the campus does not exist, or the campus has no subject with that number.
    (Notice that `number` is typed as int. What does FastAPI do with /subjects/latin?)
    """
    for campus in school["campuses"]:
        if campus["code"].lower() == code.lower():
            for subject in campus["subjects"]:
                if subject["number"] == number:
                    section_list = []
                    for section in subject["sections"]:
                        capacity = section["capacity"]
                        enrolled = section["enrolled"]
                        seats_left = capacity - len(enrolled)

                        section_info = {
                            "section": section["section"],
                            "tutor": section["tutor"],
                            "days": section["schedule"]["days"],
                            "time": section["schedule"]["time"],
                            "seats_left": seats_left
                        }
                        section_list.append(section_info)

                    return {
                        "id": campus["code"] + " " + str(subject["number"]),
                        "title": subject["title"],
                        "fee": subject["fee"],
                        "requires": subject["requires"],
                        "sections": section_list
                    }

            raise HTTPException(status_code=404, detail="Subject not found")

    raise HTTPException(status_code=404, detail="Campus not found")



# ---- A3 (12 points) -------------------------------------------------------
@app.get("/pupils/{pupil_id}/sections")
def get_pupil_sections(pupil_id: str):
    """Find every section a pupil is enrolled for, at any campus.

    GET /pupils/P105/sections ->
        {"pupil_id": "P105", "name": "Emerson Lee", "total_fees": 73,
         "sections": [
            {"subject": "NOR 210", "title": "Latin II", "section": "A",
             "days": ["M", "W", "F"], "time": "10:00"},
            ...
         ]}

    "total_fees" is the sum of the subject fee for each section.
    404 if the pupil does not exist.
    """
    if pupil_id not in school["pupils"]:
        raise HTTPException(status_code=404, detail="Pupil does not exist")

    pupil = school["pupils"][pupil_id]

    total_fees = 0
    section_list = []

    for campus in school["campuses"]:
        for subject in campus["subjects"]:
            for section in subject["sections"]:

                if pupil_id in section["enrolled"]:
                    total_fees += subject["fee"]

                    section_info = {
                        "subject": campus["code"] + " " + str(subject["number"]),
                        "title": subject["title"],
                        "section": section["section"],
                        "days": section["schedule"]["days"],
                        "time": section["schedule"]["time"]
                    }

                    section_list.append(section_info)

    return {
        "pupil_id": pupil_id,
        "name": pupil["name"],
        "total_fees": total_fees,
        "sections": section_list
    }


# ---- A4 (12 points) -------------------------------------------------------
def find_sections(criteria: dict):
    """Search every section using filters sent in the JSON body.

    Body:
        {"day": "T",            # required: one of "M", "T", "W", "R", "F"
         "max_fee": 25,         # optional: skip subjects whose fee is higher
         "open_only": true,     # optional, default false: skip full sections
         "campus": "NOR"}          # optional, default: all campuses

    A section matches when it meets on "day" (and passes every optional filter).
    Keep the results in the order they appear in the data.

    Response:
        {"count": 1,
         "results": [
            {"subject": "SHW 130", "title": "Rhetoric", "section": "B",
             "tutor": "Priya Shah", "time": "15:00", "fee": 18, "seats_left": 6}
         ]}

    400 if "day" is missing or is not one of the five day letters.
    """
    if "day" not in criteria:
        raise HTTPException(status_code=400, detail="Invalid day")

    day = criteria["day"]

    if day not in ["M", "T", "W", "R", "F"]:
        raise HTTPException(status_code=400, detail="Invalid day")

    max_fee = criteria.get("max_fee")
    open_only = criteria.get("open_only", False)
    campus_filter = criteria.get("campus")

    results = []

    for campus in school["campuses"]:

        if campus_filter is not None:
            if campus["code"].lower() != campus_filter.lower():
                continue

        for subject in campus["subjects"]:

            if max_fee is not None:
                if subject["fee"] > max_fee:
                    continue

            for section in subject["sections"]:

                if day not in section["schedule"]["days"]:
                    continue

                seats_left = section["capacity"] - len(section["enrolled"])

                if open_only == True:
                    if seats_left <= 0:
                        continue

                section_info = {
                    "subject": campus["code"] + " " + str(subject["number"]),
                    "title": subject["title"],
                    "section": section["section"],
                    "tutor": section["tutor"],
                    "time": section["schedule"]["time"],
                    "fee": subject["fee"],
                    "seats_left": seats_left
                }

                results.append(section_info)

    return {
        "count": len(results),
        "results": results
    }


# ===========================================================================
# PART 2 -- TAKE-HOME (60 points). See the README for every spec.
# ===========================================================================

# ---- B1 (10 points) -------------------------------------------------------
def find_subject(pid):
    """Given an id like "EDM 320", return that subject's dict, or None.

    The campus code part is case-insensitive ("edm 320" works).
    Return None for ids that aren't strings, or aren't two words, like "EDM320".
    """
    if not isinstance(pid, str):
        return None

    parts = pid.split()

    if len(parts) != 2:
        return None

    campus_code = parts[0]
    number_text = parts[1]

    try:
        subject_number = int(number_text)
    except ValueError:
        return None

    for campus in school["campuses"]:
         if campus["code"].lower() == campus_code.lower():
             for subject in campus["subjects"]:
                 if subject["number"] == subject_number:
                     return subject
    return None


# ---- Write these at the bottom of this file (specs in the README) ----------
#
#   B2  POST /pupils                                     (10 points)
#   B3  GET  /tutors                                    ( 8 points)
#   B4  POST /reports/subjects                            ( 8 points)
#   C1  GET  /sections           query parameters + find_sections()   ( 8 points)
#   C2  waitlist in /enrollments + DELETE .../enrollments/{pupil_id}       (10 points)
#   C3  your own tests in tests/test_mine.py                        ( 6 points)
# ===========================================================================


# B2
@app.post("/pupils", status_code=201)
def add_pupil(body: dict):

    for field in ["pupil_id", "name", "home_campus", "status"]:
        if field not in body or body[field] is None or body[field] == "":
            raise HTTPException(status_code=400, detail="missing " + field)

    pupil_id = body["pupil_id"]
    name = body["name"]
    home_campus = str(body["home_campus"]).upper()
    status = body["status"]

    found_campus = False
    for campus in school["campuses"]:
        if campus["code"] == home_campus:
            found_campus = True

    if found_campus == False:
        raise HTTPException(status_code=400, detail="invalid home_campus")

    if status != "part-time" and status != "full-time":
        raise HTTPException(status_code=400, detail="invalid status")

    if "history" in body and body["history"] is not None:
        history = body["history"]
    else:
        history = []

    if type(history) != list:
        raise HTTPException(status_code=400, detail="history must be a list")

    for item in history:
        if type(item) != dict:
            raise HTTPException(status_code=400, detail="invalid history item")
        if "subject" not in item or "mark" not in item:
            raise HTTPException(status_code=400, detail="invalid history item")

        mark = item["mark"]
        if is_whole_number(mark, 1, 5) == False:
            raise HTTPException(status_code=400, detail="invalid mark")
        
    if pupil_id in school["pupils"]:
        raise HTTPException(status_code=409, detail="pupil_id already exists")

    pupil = {
        "name": name,
        "home_campus": home_campus,
        "status": status,
        "history": history
    }
    school["pupils"][pupil_id] = pupil

    return {"pupil_id": pupil_id, "pupil": pupil}

# B3 
@app.get("/tutors")
def get_tutors():
    tutors = []

    for campus in school["campuses"]:
        for subject in campus["subjects"]:
            for section in subject["sections"]:
                name = section["tutor"]

                tutor = None
                for t in tutors:
                    if t["name"] == name:
                        tutor = t

                if tutor == None:
                    tutor = {
                        "name": name,
                        "campuses": [],
                        "sections": [],
                        "total_enrolled": 0
                    }
                    tutors.append(tutor)

                if campus["code"] not in tutor["campuses"]:
                    tutor["campuses"].append(campus["code"])

                subject_id = campus["code"] + " " + str(subject["number"])
                tutor["sections"].append({
                    "subject": subject_id,
                    "section": section["section"]
                })

                tutor["total_enrolled"] = tutor["total_enrolled"] + len(section["enrolled"])

    for tutor in tutors:
        tutor["campuses"].sort()

    tutors.sort(key=lambda t: t["name"])

    return {"count": len(tutors), "tutors": tutors}

# B4
@app.post("/reports/subjects")
def subject_report(body: dict):

    if "subjects" not in body:
        raise HTTPException(status_code=400, detail="missing subjects")
    if type(body["subjects"]) != list:
        raise HTTPException(status_code=400, detail="subjects must be a list")

    wanted = body["subjects"]
    report = {}
    unknown = []

    for subject_id in wanted:
        found = None
        for campus in school["campuses"]:
            for subject in campus["subjects"]:
                full_id = campus["code"] + " " + str(subject["number"])
                if full_id == subject_id:
                    found = subject

        if found == None:
            unknown.append(subject_id)
            continue

        sections = 0
        capacity = 0
        enrolled = 0

        for section in found["sections"]:
            sections = sections + 1
            capacity = capacity + section["capacity"]
            enrolled = enrolled + len(section["enrolled"])

        revenue = enrolled * found["fee"]

        total_marks = 0
        how_many = 0

        for pupil_id in school["pupils"]:
            pupil = school["pupils"][pupil_id]
            for item in pupil["history"]:
                if item["subject"] == subject_id:
                    total_marks = total_marks + item["mark"]
                    how_many = how_many + 1

        if how_many == 0:
            average_mark = None
        else:
            average_mark = round(total_marks / how_many, 1)

        report[subject_id] = {
            "sections": sections,
            "capacity": capacity,
            "enrolled": enrolled,
            "revenue": revenue,
            "average_mark": average_mark
        }

    return {"report": report, "unknown": unknown}

# C1
@app.post("/sections/search")
def search_sections(criteria: dict):
    """Search every section using filters sent in the JSON body."""

    return find_sections(criteria)


@app.get("/sections")
def list_sections(
    day: str,
    max_fee: int | None = None,
    open_only: bool = False,
    campus: str | None = None,
):
    """Search every section using filters sent as query parameters."""

    return find_sections({
        "day": day,
        "max_fee": max_fee,
        "open_only": open_only,
        "campus": campus,
    })

#C2
@app.post("/enrollments", status_code=201)
def add_enrollment(request: dict, response: Response):

    for field in ("pupil_id", "subject", "section"):
        if field not in request:
            raise HTTPException(status_code=400, detail="Missing field")

    want_waitlist = request.get("waitlist", False)
    pupil_id = request["pupil_id"]
    
    pupil = school["pupils"].get(request["pupil_id"])
    subject = find_subject(request["subject"])
    if pupil is None or subject is None:
        raise HTTPException(status_code=404, detail="Pupil or subject not found")
    
    section = None
    for s in subject["sections"]:
        if s["section"] == request["section"]:
            section = s
    if section is None:
        raise HTTPException(status_code=404, detail="Section not found")
    
    campus_code = request["subject"].split()[0].upper()

    if pupil["status"] == "part-time" and campus_code != pupil["home_campus"]:
        raise HTTPException(status_code=403, detail="Not at home campus")
    
    if pupil_id in section["enrolled"]:
        raise HTTPException(status_code=409, detail="Already enrolled")
    
    waitlist = section.get("waitlist", [])
    if request["pupil_id"] in waitlist:
        raise HTTPException(status_code=409, detail="Already on the waitlist")

    missing = []
    for required in subject["requires"]:
        passed = False
        for item in pupil["history"]:
            if item["subject"] == required:
                passed = True

        if passed is False:
            missing.append(required)
        
    if len(missing) > 0:
        raise HTTPException(status_code=409, detail={"missing": missing})
    
    if seats_left(section) <= 0:
        if want_waitlist is True:
            waitlist.append(pupil_id)
            section["waitlist"] = waitlist
            response.status_code = 202
            return {
                "pupil_id": pupil_id,
                "subject": f"{campus_code} {subject['number']}",
                "section": section["section"],
                "waitlist_position": len(waitlist),
            }
        else:
            raise HTTPException(status_code=409, detail="Section is full")
    
    section["enrolled"].append(request["pupil_id"])
    return {
        "pupil_id": request["pupil_id"],
        "subject": f"{campus_code} {subject['number']}",
        "section": section["section"],
        "seats_left": seats_left(section),
    }

@app.delete("/campuses/{code}/subjects/{number}/sections/{section_id}/enrollments/{pupil_id}")
def cancel_enrollment(code: str, number: int, section_id: str, pupil_id: str):

    subject = find_subject(code + " " + str(number))
    if subject is None:
        raise HTTPException(status_code=404, detail="Unknown campus or subject")

    section = None
    for s in subject["sections"]:
        if s["section"] == section_id:
            section = s
    if section is None:
        raise HTTPException(status_code=404, detail="Unknown section")

    waitlist = section.get("waitlist", [])
    promoted = None

    if pupil_id in section["enrolled"]:
        section["enrolled"].remove(pupil_id)

        if len(waitlist) > 0:
            promoted = waitlist.pop(0)
            section["enrolled"].append(promoted)

    elif pupil_id in waitlist:
        waitlist.remove(pupil_id)

    else:
        raise HTTPException(status_code=404, detail="Pupil not enrolled or waitlisted")

    section["waitlist"] = waitlist

    return {
        "removed": pupil_id,
        "promoted": promoted,
        "seats_left": seats_left(section),
        "waitlist": waitlist,
    }