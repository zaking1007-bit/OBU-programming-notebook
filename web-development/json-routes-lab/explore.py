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
q2 = campus["departments"][1]["chair"]["office"]["room"] # the 1 shows that MATH is the second subject under the departments
            
# 3. The title of the third course in the CIS department.
q3 = campus["departments"][0]["courses"][2]["title"]

# 4. The list of days that CIS 1713 section 02 meets.
q4 = campus["departments"][0]["courses"][0]["sections"][1]["meets"]["days"]

# 5. The name of student S105.
q5 = campus["students"]["S105"]["name"]

# 6. The grade student S105 earned in "CIS 2713".
#    (Try it with a loop so it would still work if the list were reordered.)
 
for course in campus["students"]["S105"]:
    if course...

        

# 7. The total number of seats (capacity) across ALL CIS sections.
#    (Hint: two nested loops.)
q7 = None

# 8. A list of every course id in the catalog, formatted like "CIS 1713".
#    (Hint: two nested loops and an f-string.)
q8 = None


for number, answer in enumerate([q1, q2, q3, q4, q5, q6, q7, q8], start=1):
    print(f"Q{number}: {answer!r}")
