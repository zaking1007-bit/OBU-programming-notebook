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


# ---- 2.1 -------------------------------------------------------------------
# Hint: look up the department by code, then flatten the nested chair + office
# data into a single response dict instead of returning the whole nested object.
@app.get("/departments/{code}/chair")
def get_chair(code: str):
    """Return the department chair's contact info flattened into ONE level."""
    department = find_department(code)
    if department is None:
        raise HTTPException(status_code=404, detail="Department code not found")

    chair = department["chair"]
    office = chair["office"]
    return {
        "department": department["code"],
        "name": chair["name"],
        "email": chair["email"],
        "building": office["building"],
        "room": office["room"],
    }


# ---- 2.2 -------------------------------------------------------------------
# Hint: each department has a list of courses. Loop through them and build a
# new list of course summaries using course_id(dept, course).
@app.get("/departments/{code}/courses")
def list_courses(code: str):
    """List a department's courses."""
    department = find_department(code)
    if department is None:
        raise HTTPException(status_code=404, detail="Department not found")

    result_courses = []
    for course in department["courses"]:
        result_courses.append({
            "id": course_id(department, course),
            "title": course["title"],
            "credits": course["credits"],
            "sections": len(course["sections"]),
        })

    return {"department": department["code"], "courses": result_courses}


# ---- 2.3 -------------------------------------------------------------------
# Hint: walk every department/course/section and check whether student_id is in
# each section['enrolled'] list. Summing credits and returning the sections is
# the main pattern here.
@app.get("/students/{student_id}/schedule")
def get_schedule(student_id: str):
    """Find every section a student is enrolled in."""
    if student_id not in campus["students"]:
        raise HTTPException(status_code=404, detail="Student not found")

    student = campus["students"][student_id]
    classes = []
    total_credits = 0

    for department in campus["departments"]:
        for course in department["courses"]:
            for section in course["sections"]:
                if student_id not in section["enrolled"]:
                    continue

                classes.append({
                    "course": f"{department['code']} {course['number']}",
                    "title": course["title"],
                    "section": section["section"],
                    "days": section["meets"]["days"],
                    "time": section["meets"]["time"],
                })
                total_credits += course["credits"]

    return {
        "student_id": student_id,
        "name": student["name"],
        "total_credits": total_credits,
        "classes": classes,
    }


# ---- 2.4 -------------------------------------------------------------------
# Hint: the request body is a dict. Require 'days' to be a list, then filter
# sections by matching day sets, department, and the optional open_only flag.
@app.post("/sections/search")
def search_sections(criteria: dict):
    """Search every section using filters sent in the JSON body."""
    if "days" not in criteria or not isinstance(criteria["days"], list):
        raise HTTPException(status_code=400, detail="Days must be a list.")

    target_days = set(criteria["days"])
    open_only = bool(criteria.get("open_only", False))
    department_filter = criteria.get("department")

    matching_sections = []
    for department in campus["departments"]:
        if department_filter is not None and department["code"].upper() != str(department_filter).upper():
            continue

        for course in department["courses"]:
            c_id = f"{department['code']} {course['number']}"
            for sec in course["sections"]:
                sec_days = set(sec["meets"]["days"])
                if not sec_days.issubset(target_days):
                    continue

                seats_left = sec["capacity"] - len(sec["enrolled"])
                if open_only and seats_left <= 0:
                    continue

                matching_sections.append({
                    "course": c_id,
                    "title": course["title"],
                    "section": sec["section"],
                    "instructor": sec["instructor"],
                    "days": sec["meets"]["days"],
                    "time": sec["meets"]["time"],
                    "seats_left": seats_left,
                })

    return {"count": len(matching_sections), "results": matching_sections}


# ---- 2.5 -------------------------------------------------------------------
# Hint: course IDs are built as "DEPT 1234". Split the string, uppercase the
# department code, convert the number to an int, and then find the matching
# course in that department.
def find_course(cid):
    """Return the matching course dict for an id like "CIS 2713", or None."""
    parts = cid.split()
    if len(parts) != 2:
        return None

    department = find_department(parts[0])
    if department is None:
        return None

    try:
        course_number = int(parts[1])
    except ValueError:
        return None

    for course in department["courses"]:
        if course["number"] == course_number:
            return course
    return None


def _missing_prerequisites(student_id: str, course: dict):
    """Return prerequisite entries the student has not yet completed."""
    student = campus["students"].get(student_id)
    if student is None:
        return []

    completed = {entry["course"] for entry in student.get("completed", [])}
    return [prereq for prereq in course.get("prerequisites", []) if prereq not in completed]


# Hint: validate the body, look up the student and course, find the right
# section, reject duplicates / full classes, check prerequisites, then append the
# student to the enrolled list.
@app.post("/enroll", status_code=201)
def enroll(request: dict):
    """Enroll a student in a section."""
    required_fields = ("student_id", "course", "section")
    for field in required_fields:
        if field not in request:
            raise HTTPException(status_code=400, detail=f"Missing required field: {field}")

    student_id = request["student_id"]
    course_id_value = request["course"]
    section_id = request["section"]

    student = campus["students"].get(student_id)
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    course = find_course(course_id_value)
    if course is None:
        raise HTTPException(status_code=404, detail="Course not found")

    section = None
    for department in campus["departments"]:
        for dept_course in department["courses"]:
            if dept_course is not course:
                continue
            for candidate in dept_course["sections"]:
                if candidate["section"] == section_id:
                    section = candidate
                    break
            if section is not None:
                break
        if section is not None:
            break

    if section is None:
        raise HTTPException(status_code=404, detail="Section not found")

    if student_id in section["enrolled"]:
        raise HTTPException(status_code=409, detail="Student already enrolled")

    if len(section["enrolled"]) >= section["capacity"]:
        raise HTTPException(status_code=409, detail="Section is full")

    missing = _missing_prerequisites(student_id, course)
    if missing:
        raise HTTPException(status_code=409, detail={"message": "Missing prerequisites", "missing": missing})

    section["enrolled"].append(student_id)
    return {
        "student_id": student_id,
        "course": course_id_value,
        "section": section_id,
        "seats_left": section["capacity"] - len(section["enrolled"]),
    }


# ---- 3.1 -------------------------------------------------------------------
# Hint: campus['students'] is a dict keyed by student_id. Validate the body,
# reject duplicates and bad departments, then store the student under that key.
@app.post("/students", status_code=201)
def add_student(request: dict):
    required_fields = ("student_id", "name", "major", "year")
    for field in required_fields:
        if field not in request:
            raise HTTPException(status_code=400, detail=f"Missing required field: {field}")

    student_id = request["student_id"]
    if student_id in campus["students"]:
        raise HTTPException(status_code=409, detail="Student ID already exists")

    major = request["major"]
    if find_department(major) is None:
        raise HTTPException(status_code=400, detail="Unknown department")

    completed = request.get("completed", [])
    if completed is None:
        completed = []
    for entry in completed:
        if "course" not in entry or "grade" not in entry:
            raise HTTPException(status_code=400, detail="Completed course entries must include course and grade")

    student = {
        "name": request["name"],
        "major": major,
        "year": request["year"],
        "completed": completed,
    }
    campus["students"][student_id] = student
    return {"student_id": student_id, "student": student}


# ---- 3.2 -------------------------------------------------------------------
# Hint: instructors are not stored separately, so build a dict keyed by name as
# you walk every section and sum the number of students enrolled in each one.
@app.get("/instructors")
def list_instructors():
    grouped = {}
    for department in campus["departments"]:
        for course in department["courses"]:
            course_key = f"{department['code']} {course['number']}"
            for section in course["sections"]:
                instructor = section["instructor"]
                entry = grouped.setdefault(instructor, {"name": instructor, "sections": [], "total_students": 0})
                entry["sections"].append({"course": course_key, "section": section["section"]})
                entry["total_students"] += len(section["enrolled"])

    instructors = sorted(grouped.values(), key=lambda item: item["name"])
    return {"count": len(instructors), "instructors": instructors}


# ---- 3.3 -------------------------------------------------------------------
# Hint: use the code strings from the request as the keys in the report, keep a
# list of unknown departments separately, and sum capacity/enrollment for each
# matching department.
@app.post("/reports/departments")
def department_report(payload: dict):
    if "codes" not in payload or not isinstance(payload["codes"], list):
        raise HTTPException(status_code=400, detail="codes must be a list")

    report = {}
    unknown = []
    for raw_code in payload["codes"]:
        code = str(raw_code).upper()
        department = find_department(code)
        if department is None:
            unknown.append(code)
            continue

        seats = 0
        enrolled = 0
        for course in department["courses"]:
            for section in course["sections"]:
                seats += section["capacity"]
                enrolled += len(section["enrolled"])

        fill_rate = round(enrolled / seats, 2) if seats else 0.0
        report[code] = {
            "courses": len(department["courses"]),
            "seats": seats,
            "enrolled": enrolled,
            "fill_rate": fill_rate,
        }

    return {"report": report, "unknown": unknown}
