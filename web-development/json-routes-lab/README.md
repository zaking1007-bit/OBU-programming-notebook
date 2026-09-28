# In-Class Lab: JSON Routes and Nested Data

In this lab you'll write FastAPI routes that **accept JSON bodies** and **return JSON**, and you'll get practice **navigating nested data** (dicts inside lists inside dicts).

All the data comes from one file, [data/campus.json](data/campus.json), which describes a small university: departments, courses, sections, and students.

**By the end you should be able to:**

- Chain `[...]` lookups to reach a value buried several levels deep
- Loop through nested lists to search, count, and total things
- Read required and optional fields from a JSON request body and reject bad input with the correct status code
- Build a new dict or list to return, shaped the way the spec asks

---

## Setup

```bash
conda env create -f environment.yml
conda activate json-routes-lab
```

**No Conda?** Use a virtual environment instead (Python 3.11+):

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install fastapi "uvicorn[standard]" pytest httpx
```

Start the server:

```bash
uvicorn app.main:app --reload
```

Then open **http://127.0.0.1:8000/docs** to try every route in your browser.

## Files

| File | What it is |
|---|---|
| `data/campus.json` | The data. **Open it and read it before you start.** |
| `explore.py` | Part 1: practice questions |
| `app/main.py` | Parts 2 and 3: your routes go here |
| `tests/test_lab.py` | Tests that check your work (don't edit) |

---

## The data

This is the shape of `campus.json` with most entries left out:

```text
campus                                   dict
├── "university"  -> "Bison University"   str
├── "term"        -> "Fall 2026"          str
├── "departments" -> [ ... ]              list of dicts
│     └── { "code": "CIS",
│           "name": "...",
│           "chair":   { "name", "email",
│                        "office": { "building", "room" } },
│           "courses": [                  list of dicts
│              { "number": 1713,          int (not a string!)
│                "title", "credits",
│                "prerequisites": ["CIS 1713", ...],
│                "sections": [            list of dicts
│                   { "section": "01",    str (not an int!)
│                     "instructor",
│                     "meets": { "days": ["M","W","F"], "time": "09:00" },
│                     "capacity": 3,
│                     "enrolled": ["S101", "S102"] } ] } ] }
└── "students"    -> { ... }              dict keyed by student id
      └── "S105": { "name", "major", "year",
                    "completed": [ { "course": "CIS 1713", "grade": "A" } ] }
```

Things to notice:

- **`departments` is a list**, so you find one by looping. **`students` is a dict keyed by id**, so you find one with `campus["students"]["S105"]`, with no loop needed.
- A course **id** like `"CIS 1713"` isn't stored anywhere. It's built from the department `code` and the course `number`. The provided helper `course_id(dept, course)` builds it for you.
- Days are one letter each: `M T W R F` (R = Thursday).

### JSON ↔ Python cheat sheet

| JSON | Python | How to get inside it |
|---|---|---|
| `{ }` object | `dict` | `d["key"]`, `d.get("key", default)`, `for key, value in d.items()` |
| `[ ]` array | `list` | `lst[0]`, `for item in lst`, `len(lst)`, `x in lst` |
| `"text"` | `str` | |
| `42`, `3.5` | `int`, `float` | |
| `true` / `false` | `True` / `False` | |
| `null` | `None` | |

A route parameter typed as `dict` (for example `def my_route(body: dict)`) gives you the request's JSON body as a plain Python dict. Returning a dict or list sends it back as JSON.

Try the provided `/echo` route to see this work:

```bash
curl -X POST http://127.0.0.1:8000/echo \
  -H "Content-Type: application/json" \
  -d '{"days": ["T", "R"], "open_only": true}'
```

---

## Part 1: Explore the data (`explore.py`)

Before writing routes, practice reaching into the data. Open `explore.py` and replace each `None` with code that **pulls the answer out of `campus`**. Don't type the answers in by hand.

```bash
python explore.py
```

Check your output against this:

```text
Q1: 'Bison University'
Q2: 108
Q3: 'Web Programming'
Q4: ['T', 'R']
Q5: 'Taylor Brooks'
Q6: 'B'
Q7: 12
Q8: ['CIS 1713', 'CIS 2713', 'CIS 3623', 'MATH 1513', 'MATH 2215', 'MUS 1101']
```

> **Tip:** Build long lookups one step at a time. Print `campus["departments"]`, then `campus["departments"][0]`, then `campus["departments"][0]["courses"]`, and so on. After each step, ask yourself whether you're holding a list or a dict right now.

---

## Part 2: Finish the stubs (`app/main.py`)

Each of these routes already has its decorator, function signature, and a docstring with an example response. Your job is to replace the `raise HTTPException(status_code=501, ...)` line with a working implementation.

Read the three **provided example routes** (`/`, `/departments`, `/echo`) first. They show the pattern.

| # | Route | Skill practiced |
|---|---|---|
| 2.1 | `GET /departments/{code}/chair` | Reaching three levels deep; flattening into a new dict |
| 2.2 | `GET /departments/{code}/courses` | Looping a list; building a list of new dicts |
| 2.3 | `GET /students/{student_id}/schedule` | Dict lookup by key, plus 3-level nested loops |
| 2.4 | `POST /sections/search` | Reading required and optional fields from a JSON body; filtering |
| 2.5 | `find_course()` + `POST /enroll` | Parsing ids, validating a body, **changing** the data |

For **2.5**, you write the `/enroll` body with no TODO hints. The docstring lists the checks and the order to do them in.

---

## Part 3: Write complete routes

Nothing is provided for these. Write the decorator, the function, and the body at the bottom of `app/main.py`.

### 3.1 `POST /students`: add a student

Request body:

```json
{
  "student_id": "S200",
  "name": "Jamie Cruz",
  "major": "MATH",
  "year": 2,
  "completed": [ { "course": "MATH 1513", "grade": "A" } ]
}
```

- `completed` is **optional**. If it's missing, store an empty list.
- Store the student in `campus["students"]` under the key `student_id`. Don't store the id inside the student dict itself.
- Respond with status **201**:

  ```json
  { "student_id": "S200",
    "student": { "name": "Jamie Cruz", "major": "MATH", "year": 2,
                 "completed": [ { "course": "MATH 1513", "grade": "A" } ] } }
  ```

| Status | When |
|---|---|
| 400 | `student_id`, `name`, `major`, or `year` is missing |
| 400 | `major` is not an existing department code |
| 400 | any item in `completed` is missing `course` or `grade` |
| 409 | `student_id` already exists |

### 3.2 `GET /instructors`: group sections by instructor

Instructors aren't stored anywhere as their own list. You have to **build** this structure by walking every section.

```json
{
  "count": 5,
  "instructors": [
    {
      "name": "Ada Park",
      "sections": [
        { "course": "CIS 1713", "section": "01" },
        { "course": "CIS 3623", "section": "01" }
      ],
      "total_students": 3
    },
    ...
  ]
}
```

- `total_students` is the sum of `len(enrolled)` over that instructor's sections.
- Sort `instructors` by `name`.

> **Hint:** Use a dict keyed by instructor name while you collect, then turn its `.values()` into a sorted list at the end.

### 3.3 `POST /reports/departments`: summary report

Request body:

```json
{ "codes": ["CIS", "MUS", "ART"] }
```

Response:

```json
{
  "report": {
    "CIS": { "courses": 3, "seats": 12, "enrolled": 6, "fill_rate": 0.5 },
    "MUS": { "courses": 1, "seats": 40, "enrolled": 2, "fill_rate": 0.05 }
  },
  "unknown": ["ART"]
}
```

- `report` is a dict whose **keys come from the request**.
- `seats` is the total `capacity` of all sections in that department. `enrolled` is the total number of enrolled students.
- `fill_rate` = `enrolled / seats`, rounded to 2 decimal places.
- Codes that don't match a department go in `unknown`.
- **400** if `codes` is missing or is not a list.

---

## Bonus: prerequisites

Extend `/enroll`: after the "full" check, return **409** if the student hasn't completed every course in the course's `prerequisites` list. Make `detail` a dict so the client can see what's missing:

```json
{ "detail": { "message": "Missing prerequisites", "missing": ["CIS 1713"] } }
```

(`HTTPException(status_code=409, detail={...})` accepts a dict.)

Run the bonus tests with `pytest -m bonus`.

---

## Testing your work

```bash
pytest                      # all required tests
pytest -k chair             # only tests with "chair" in the name
pytest -k "enroll" -v       # verbose, one line per test
pytest -m bonus             # bonus tests
```

Each test resets the data, so a `POST` in one test won't affect another. The running server is different: it keeps changes in memory until it restarts. Saving a file with `--reload` on also restarts it.

### Trying routes with curl

```bash
curl http://127.0.0.1:8000/departments/MATH/chair
curl http://127.0.0.1:8000/students/S105/schedule

curl -X POST http://127.0.0.1:8000/sections/search \
  -H "Content-Type: application/json" \
  -d '{"days": ["T", "R"], "open_only": true}'

curl -i -X POST http://127.0.0.1:8000/enroll \
  -H "Content-Type: application/json" \
  -d '{"student_id": "S105", "course": "MATH 2215", "section": "02"}'
```

On Windows PowerShell, use `curl.exe` and escape the inner quotes:

```powershell
curl.exe -X POST http://127.0.0.1:8000/enroll -H "Content-Type: application/json" -d "{\"student_id\": \"S105\", \"course\": \"MATH 2215\", \"section\": \"02\"}"
```

---

## Common mistakes

- **`KeyError`** (the server returns 500): you used `d["key"]` on a key that isn't there. For optional body fields, use `d.get("key", default)`. For required ones, check `"key" in d` first and return 400.
- **`TypeError: list indices must be integers`**: you treated a list like a dict. Print what you're holding.
- **`2713 == "2713"` is `False`**: course numbers are ints in the data, but ids arrive as strings. Convert one side.
- **`"01"` vs `1`**: section ids are strings.
- **Returning too early**: `return` inside a loop stops at the first match. When you're collecting many results, append to a list and return after the loop.
