"""Part 1: practice navigating the campus data before writing any routes.

Replace each None with an expression (or a few lines of code) that pulls
the answer out of `campus`. Do not type the answer in directly.

Run with:  python explore.py
"""
import json
from pathlib import Path

with open(Path(__file__).parent / "data" / "campus.json") as f:
    campus = json.load(f) 

# 1. The name of the university.
q1 = campus["university"] # a dictionary item

# 2. The room number of the MATH department chair's office.
department_code = "MATH"
q2 = None

for department in campus["departments"]:
    if department["code"] == department_code:
        q2 = department["chair"]["office"]["room"]
            
# 3. The title of the third course in the CIS department.
q3 = campus["departments"][0]["courses"][2]["title"]

# 4. The list of days that CIS 1713 section 02 meets.
department_code = "CIS"
course_number = 1713
section_number = "02"

q4 = None

for department in campus["departments"]:
    if department["code"] == department_code:
        for course in department["courses"]:
            if course["number"] == course_number:
                for section in course["sections"]:
                    if section["section"] == section_number:
                        q4 = section["meets"]["days"]

# 5. The name of student S105.
q5 = campus["students"]["S105"]["name"]

# 6. The grade student S105 earned in "CIS 2713".
#    (Try it with a loop so it would still work if the list were reordered.)
q6 = None

for completed_course in campus["students"]["S105"]["completed"]:
    if completed_course["course"] == "CIS 2713":
        q6 = completed_course["grade"]

# 7. The total number of seats (capacity) across ALL CIS sections.
#    (Hint: two nested loops.)
q7 = 0

for department in campus["departments"]:
    if department["code"] == "CIS":
        for course in department["courses"]:
            for section in course["sections"]:
                q7 += section["capacity"]


# 8. A list of every course id in the catalog, formatted like "CIS 1713".
#    (Hint: two nested loops and an f-string.)
q8 = []

for department in campus["departments"]:
    for course in department["courses"]:
        q8.append(f"{department["code"]}{course["number"]}")

for number, answer in enumerate([q1, q2, q3, q4, q5, q6, q7, q8], start=1):
    print(f"Q{number}: {answer!r}")
