import json
from pathlib import Path

from fastapi import FastAPI, HTTPException

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "campus.json"


def load_campus():
    """Read data/campus.json and return it as a Python dict."""
    with open(DATA_FILE) as f:
        return json.load(f)


app = FastAPI()

# The whole catalog lives in this one nested dict. Always read and write
# through `campus` directly -- don't copy pieces of it into other globals.
campus = load_campus()


# ===========================================================================
# Helpers (provided)
# ===========================================================================

def find_department(code):
    """Return the department dict whose "code" matches (case-insensitive), or None."""
    for dept in campus["departments"]:
        if dept["code"] == code.upper():
            return dept
    return None


def course_id(dept, course):
    """Build the id string for a course, e.g. "CIS 1713"."""
    return f"{dept['code']} {course['number']}"


# ===========================================================================
# Examples (provided -- read these first)
# ===========================================================================

@app.get("/")
def read_root():
    return {"university": campus["university"], "term": campus["term"]}


@app.get("/departments")
def list_departments():
    departments = []
    for dept in campus["departments"]:
        departments.append({"code": dept["code"], "name": dept["name"]})
    return {"count": len(departments), "departments": departments}


@app.post("/echo")
def echo(body: dict):
    """Returns whatever JSON body you send. Use it to experiment with curl."""
    return {"you_sent": body, "keys": list(body.keys())}


# ===========================================================================
# Part 2 -- finish these stubs
# ===========================================================================

# ---- 2.1 -------------------------------------------------------------------
@app.get("/departments/{code}/chair")
def get_chair(code: str):
    """Return the department chair's contact info flattened into ONE level.

    GET /departments/MATH/chair ->
        {"department": "MATH", "name": "Ravi Osei", "email": "rosei@example.edu",
         "building": "Ford Hall", "room": 108}

    404 if the department does not exist.
    """
    department = find_department(code)

    if department is None:
        raise HTTPException(status_code=404, detail="Department code not found")

    chair = department["chair"]
    office = department["office"]

    return{
        "department": department["code"], "name": chair["name"], "email": chair["email"], "building": office["building"], "room": office["room"]
    }

# ---- 2.2 -------------------------------------------------------------------
@app.get("/departments/{code}/courses")
def list_courses(code: str):
    """List a department's courses.

    GET /departments/CIS/courses ->
        {"department": "CIS",
         "courses": [
            {"id": "CIS 1713", "title": "Programming I", "credits": 3, "sections": 2},
            ...
         ]}

    "sections" is how many sections the course has (a number, not the list).
    404 if the department does not exist.
    """
    department = find_department(code)

    if department is None:
        raise HTTPException(status_code=404, detail="Department not found")

    result_courses = []

    for course in department["courses"]:
        result_courses.append({
            "id": course_id(department, course),
            "title": course["title"],
            "credits": course["credits"],
            "sections": len(course["sections"])
        })

    return {
        "department": department["code"],
        "courses": result_courses
    }

# ---- 2.3 -------------------------------------------------------------------
@app.get("/students/{student_id}/schedule")
def get_schedule(student_id: str):
    """Find every section a student is enrolled in.

    GET /students/S105/schedule ->
        {"student_id": "S105", "name": "Taylor Brooks", "total_credits": 4,
         "classes": [
            {"course": "CIS 3623", "title": "Web Programming", "section": "01",
             "days": ["T", "R"], "time": "10:00"},
            ...
         ]}

    404 if the student does not exist.
    """
    # Hint: campus["students"] is a dict keyed by student id -- no loop needed
    #       to find the student. Finding their classes DOES need nested loops:
    #       departments -> courses -> sections -> is student_id in "enrolled"?
    
    if student_id not in campus["students"]:
        raise HTTPException(status_code=404, detail="Student not found")

    student = campus["courses"][student_id] # get the student id from the dictionary

    classes = [] # empty list, but will be filled as we find the student
    total_credits = 0 # a counter that will also go up based on how many credits the student has

    for department in campus["departments"]: # look through the departments on the campus for a department 
        for course in department["courses"]: # look through the courses in this department
            for section in course["sections"]: # look through the sections of the course
                if student_id in section["enrolled"]: # if the desired student id is in this section: 
                    classes.append({ # adding an entry to the classes list 
                        "course": f"{department['code']} {course['number']}",
                        "title": course["title"],
                        "section": section["section"],
                        "days": section["meets"]["days"],
                        "time": section["meets"]["time"]
                    })

                    total_credits += course["credits"] # this is where the course credits are added to the credit counter 

    return { # once done with the loop, return all of this information 
        "student_id": student_id,
        "name": student["name"],
        "total_credits": total_credits,
        "classes": classes
    }

# ---- 2.4 -------------------------------------------------------------------
@app.post("/sections/search")
def search_sections(criteria: dict):
    """Search every section using filters sent in the JSON body.

    Body:
        {"days": ["T", "R"],        # required: a list of allowed days
         "open_only": true,         # optional, default false
         "department": "MATH"}      # optional, default: all departments

    A section matches when EVERY day it meets is in the "days" list.
    If open_only is true, skip sections with no seats left.

    Response:
        {"count": 1,
         "results": [
            {"course": "MATH 2215", "title": "Calculus I", "section": "02",
             "instructor": "Ravi Osei", "days": ["T", "R"], "time": "14:00",
             "seats_left": 3}
         ]}

    400 if "days" is missing or is not a list.
    """
    # criteria is just the incoming JSON data 

    if "days" not in criteria or not isinstance(criteria["days"], list): # If "days" is not in the incoming JSON Data (criteria). Then checks if the "days" (from the incoming JSON) is a List
        raise HTTPException(status_code=400, detail="Days must be a list.")

    


    # TODO 1: validate criteria["days"]  (isinstance(x, list) is handy)
    # TODO 2: read the optional keys with criteria.get(key, default)
    # TODO 3: nested loops over departments -> courses -> sections
    # TODO 4: seats_left = capacity - len(enrolled)
    # TODO 5: apply the three filters, append matching results
    raise HTTPException(status_code=501, detail="Not implemented yet")


# ---- 2.5 -------------------------------------------------------------------
def find_course(cid):
    """Given an id like "CIS 2713", return that course's dict, or None.

    Watch out: in the JSON, "number" is an int (2713) but the id is a string.
    """
    # TODO: split cid into code and number, use find_department(), then
    #       search that department's courses for a matching number.
    return None


@app.post("/enroll", status_code=201)
def enroll(request: dict):
    """Enroll a student in a section.

    Body:     {"student_id": "S105", "course": "MATH 2215", "section": "02"}
    Response: {"student_id": "S105", "course": "MATH 2215", "section": "02",
               "seats_left": 2}

    Check in this order:
        400  any of the three fields is missing
        404  student, course, or section not found
        409  student is already in that section
        409  section is full
    Otherwise append the student id to the section's "enrolled" list.
    """
    raise HTTPException(status_code=501, detail="Not implemented yet")


# ===========================================================================
# Part 3 -- write these routes from scratch (see README for the specs)
#
#   3.1  POST /students
#   3.2  GET  /instructors
#   3.3  POST /reports/departments
# ===========================================================================
