# Midterm Prep: The St. Jerome Institute of Ancient Languages Data

On the midterm you'll write FastAPI routes that work with the data in
[data/languages.json](data/languages.json). This folder lets you get to know that data **before**
the exam, so that on exam day you can spend your time on the routes, not on figuring out where
things are.

The exam uses **exactly this file**. You'll write the same kinds of routes you wrote in the
JSON Routes Lab: reaching deep into nested data, looping to search and total things, validating
JSON request bodies, and changing the data.

## How the exam works

| Part | Where | Time | Points | Resources |
|---|---|---|---|---|
| 1 | In class | 50 minutes | 40 | The exam README, your prep folder, your JSON Routes Lab. **No web searches or AI.** |
| 2 | Take-home | 48 hours | 60 | Also the FastAPI documentation and web searches |

Part 1 is graded from what you upload at the end of class, and there's no time to look things
up. **The best preparation is finishing this folder and being able to write the lab's routes
without help.** Part 2 includes tasks that go beyond the lab.

## Exam-day checklist

- [ ] Your environment works: `pytest` runs in this folder (setup below).
- [ ] All 16 tests here pass.
- [ ] Your JSON Routes Lab is on your laptop and you can find it quickly.
- [ ] You can answer the questions at the bottom of this page without looking at the data.

## Setup

```bash
conda env create -f environment.yml
conda activate web-midterm
```

**No Conda?** Use a virtual environment instead (Python 3.11+):

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install fastapi "uvicorn[standard]" pytest httpx
```

This same environment works for the exam. **Set it up before exam day**; setup time comes out of your 50 minutes.

## What to do

Open [explore.py](explore.py) and complete all 15 functions. Every function takes `data` (the
whole JSON file as a dict) as its first parameter and **returns** its answer.

```bash
pytest                      # run every test
pytest -k find_course     # run only the tests with "find_course" in the name
pytest -v                   # one line per test
python explore.py           # print some of your answers
```

The functions are in three levels:

| Level | Functions | What you practice |
|---|---|---|
| 1 | `institute_name`, `department_names`, `find_department`, `chair_office`, `scholar_name` | Chained `[...]` lookups; finding an item in a list vs. a dict |
| 2 | `course_ids`, `find_course`, `section_days`, `openings` | Building ids from parts, and taking them apart again |
| 3 | `scholar_score`, `department_capacity`, `scholar_section_count`, `instructor_names`, `sections_on_day`, `average_score` | Nested loops to search, count, total, and collect |

The last test, `test_answers_follow_the_data`, changes a copy of the data and checks your
answers change with it. If you typed an answer in instead of computing it, that test fails.

---

## The data

This is the shape of `languages.json` with most entries left out:

```text
languages                                                          dict
├── "institute"   -> "St. Jerome Institute of Ancient Languages"   str
├── "session"     -> "Fall 2026"                                   str
├── "departments" -> [ ... ]                                       list of dicts
│     └── { "code": "LAT",
│           "name": "Latin",
│           "chair": { "name", "phone",
│                      "office": { "building": "Old Library", "room": 3 } },
│           "courses": [                                           list of dicts
│              { "number": 140,                                    int (not a string!)
│                "title", "tuition",
│                "prerequisites": ["LAT 140", ...],
│                "sections": [                                     list of dicts
│                   { "section": "01",                             str (not an int!)
│                     "instructor",
│                     "meets": { "days": ["T","R"], "time": "18:00" },
│                     "max": 4,
│                     "enrolled": ["S201", "S202"] } ] } ] }
└── "scholars"    -> { ... }                                       dict keyed by scholar id
      └── "S205": { "name", "home_department": "GRK", "level": "college",
│                   "transcript": [ { "course": "LAT 140", "score": 88 } ] }
```

Things to notice:

- **`departments` is a list**, so you find one by looping. **`scholars` is a dict keyed by id**, so
  you find one with `data["scholars"]["S205"]`, with no loop needed.
- A course **id** like `"LAT 140"` isn't stored anywhere. It's built from the department `code`
  and the course `number`.
- Section ids are **strings with a leading zero**: `"01"`, not `1`. `"01" == "1"` is `False`.
- The scholar id is the **key**. It is not stored inside the scholar's dict.
- `level` is either `"secondary"` or `"college"`. `score` is a whole number from 0 to 100.
- A section's size limit is called `max`. (Careful: `max` is also the name of a Python function.
  `section["max"]` is fine; don't name a variable `max`.)
- Days are one letter each: `M T W R F` (R = Thursday).
- Some sections are **full** (`len(enrolled) == max`). Some courses have **prerequisites**, and
  a scholar's `transcript` shows which courses they've finished.

### JSON ↔ Python cheat sheet

| JSON | Python | How to get inside it |
|---|---|---|
| `{ }` object | `dict` | `d["key"]`, `d.get("key", default)`, `for key, value in d.items()` |
| `[ ]` array | `list` | `lst[0]`, `for item in lst`, `len(lst)`, `x in lst` |
| `"text"` | `str` | `s.split()`, `s.upper()`, f-strings |
| `42`, `3.5` | `int`, `float` | |
| `true` / `false` | `True` / `False` | |
| `null` | `None` | |

> **Tip:** Build long lookups one step at a time. Print `data["departments"]`, then
> `data["departments"][0]`, then `data["departments"][0]["courses"]`, and so on. After each step, ask yourself whether you're
> holding a list or a dict right now.

## Questions to be able to answer before the exam

- Which sections are full right now?
- Which scholars are at the `secondary` level, and what is each one's home department?
- Which courses have `prerequisites`, and which scholars have finished them?
- Which instructors teach at more than one department?
- How would you find every section a given scholar is enrolled in?

## Also review

The JSON Routes Lab (`json-routes-lab`): route decorators, path
parameters, `dict` request bodies, `HTTPException` status codes (400, 403, 404, 409), and
returning dicts and lists.
