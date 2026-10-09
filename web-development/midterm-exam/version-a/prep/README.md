# Midterm Prep: The Redbud Classical Academy Data

On the midterm you'll write FastAPI routes that work with the data in
[data/school.json](data/school.json). This folder lets you get to know that data **before**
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
pytest -k find_subject      # run only the tests with "find_subject" in the name
pytest -v                   # one line per test
python explore.py           # print some of your answers
```

The functions are in three levels:

| Level | Functions | What you practice |
|---|---|---|
| 1 | `academy_name`, `campus_names`, `find_campus`, `headmaster_office`, `pupil_name` | Chained `[...]` lookups; finding an item in a list vs. a dict |
| 2 | `subject_ids`, `find_subject`, `section_days`, `seats_left` | Building ids from parts, and taking them apart again |
| 3 | `pupil_mark`, `total_capacity`, `pupil_section_count`, `tutor_names`, `sections_on_day`, `average_mark` | Nested loops to search, count, total, and collect |

The last test, `test_answers_follow_the_data`, changes a copy of the data and checks your
answers change with it. If you typed an answer in instead of computing it, that test fails.

---

## The data

This is the shape of `school.json` with most entries left out:

```text
school                                         dict
├── "academy"  -> "Redbud Classical Academy"   str
├── "season"   -> "Fall 2026"                  str
├── "campuses" -> [ ... ]                      list of dicts
│     └── { "code": "NOR",
│           "name": "Norman",
│           "headmaster": { "name", "phone",
│                           "office": { "floor": 2, "suite": "B" } },
│           "subjects": [                      list of dicts
│              { "number": 110,                int (not a string!)
│                "title", "fee",
│                "requires": ["NOR 110", ...],
│                "sections": [                 list of dicts
│                   { "section": "A",          str
│                     "tutor",
│                     "schedule": { "days": ["M","W"], "time": "08:00" },
│                     "capacity": 3,
│                     "enrolled": ["P101", "P102"] } ] } ] }
└── "pupils"   -> { ... }                      dict keyed by pupil id
      └── "P105": { "name", "home_campus": "NOR", "status": "full-time",
│                   "history": [ { "subject": "NOR 110", "mark": 5 } ] }
```

Things to notice:

- **`campuses` is a list**, so you find one by looping. **`pupils` is a dict keyed by id**, so you
  find one with `data["pupils"]["P105"]`, with no loop needed.
- A subject **id** like `"NOR 110"` isn't stored anywhere. It's built from the campus `code` and
  the subject `number`.
- The pupil id is the **key**. It is not stored inside the pupil's dict.
- `status` is either `"part-time"` or `"full-time"`. `mark` is a whole number from 1 to 5.
- Days are one letter each: `M T W R F` (R = Thursday).
- Some sections are **full** (`len(enrolled) == capacity`). Some subjects **require** another
  subject first, and a pupil's `history` shows which subjects they've finished.

### JSON ↔ Python cheat sheet

| JSON | Python | How to get inside it |
|---|---|---|
| `{ }` object | `dict` | `d["key"]`, `d.get("key", default)`, `for key, value in d.items()` |
| `[ ]` array | `list` | `lst[0]`, `for item in lst`, `len(lst)`, `x in lst` |
| `"text"` | `str` | `s.split()`, `s.upper()`, f-strings |
| `42`, `3.5` | `int`, `float` | |
| `true` / `false` | `True` / `False` | |
| `null` | `None` | |

> **Tip:** Build long lookups one step at a time. Print `data["campuses"]`, then `data["campuses"][0]`,
> then `data["campuses"][0]["subjects"]`, and so on. After each step, ask yourself whether you're
> holding a list or a dict right now.

## Questions to be able to answer before the exam

- Which sections are full right now?
- Which pupils have the `part-time` status, and what is each one's home campus?
- Which subjects have a `requires` list, and which pupils have finished those requirements?
- Which tutors teach at more than one campus?
- How would you find every section a given pupil is enrolled in?

## Also review

The JSON Routes Lab (`json-routes-lab`): route decorators, path
parameters, `dict` request bodies, `HTTPException` status codes (400, 403, 404, 409), and
returning dicts and lists.
