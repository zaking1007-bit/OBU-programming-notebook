# Midterm Prep: The Kingsfield College Great Books Program Data

On the midterm you'll write FastAPI routes that work with the data in
[data/great_books.json](data/great_books.json). This folder lets you get to know that data **before**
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
pytest -k find_seminar     # run only the tests with "find_seminar" in the name
pytest -v                   # one line per test
python explore.py           # print some of your answers
```

The functions are in three levels:

| Level | Functions | What you practice |
|---|---|---|
| 1 | `college_name`, `house_names`, `find_house`, `dean_study`, `student_name` | Chained `[...]` lookups; finding an item in a list vs. a dict |
| 2 | `seminar_ids`, `find_seminar`, `table_days`, `seats_left` | Building ids from parts, and taking them apart again |
| 3 | `student_stars`, `total_seats`, `student_table_count`, `leader_names`, `tables_on_day`, `average_stars` | Nested loops to search, count, total, and collect |

The last test, `test_answers_follow_the_data`, changes a copy of the data and checks your
answers change with it. If you typed an answer in instead of computing it, that test fails.

---

## The data

This is the shape of `great_books.json` with most entries left out:

```text
great_books                                                  dict
├── "college"  -> "Kingsfield College Great Books Program"   str
├── "term"     -> "Fall 2026"                                str
├── "houses"   -> [ ... ]                                    list of dicts
│     └── { "code": "AUG",
│           "name": "Augustine House",
│           "dean": { "name", "email",
│                     "study": { "wing": "East", "room": 104 } },
│           "seminars": [                                    list of dicts
│              { "number": 201,                              int (not a string!)
│                "title", "cost",
│                "requires": ["AUG 201", ...],
│                "tables": [                                 list of dicts
│                   { "table": "T1",                         str
│                     "leader",
│                     "meets": { "days": ["M","W"], "time": "16:00" },
│                     "seats": 3,
│                     "registered": ["S301", "S302"] } ] } ] }
└── "students" -> { ... }                                    dict keyed by student id
      └── "S305": { "name", "home_house": "AUG", "track": "degree",
│                   "history": [ { "seminar": "AUG 201", "stars": 5 } ] }
```

Things to notice:

- **`houses` is a list**, so you find one by looping. **`students` is a dict keyed by id**, so
  you find one with `data["students"]["S305"]`, with no loop needed.
- A seminar **id** like `"AUG 201"` isn't stored anywhere. It's built from the house `code`
  and the seminar `number`.
- The student id is the **key**. It is not stored inside the student's dict.
- `track` is either `"auditor"` or `"degree"`. `stars` is a whole number from 1 to 5.
- Some seminars are free: `cost` is `0`. Zero is a real value, not a missing one.
- Days are one letter each: `M T W R F` (R = Thursday).
- Some tables are **full** (`len(registered) == seats`). Some seminars **require** another
  seminar first, and a student's `history` shows which seminars they've finished.

### JSON ↔ Python cheat sheet

| JSON | Python | How to get inside it |
|---|---|---|
| `{ }` object | `dict` | `d["key"]`, `d.get("key", default)`, `for key, value in d.items()` |
| `[ ]` array | `list` | `lst[0]`, `for item in lst`, `len(lst)`, `x in lst` |
| `"text"` | `str` | `s.split()`, `s.upper()`, f-strings |
| `42`, `3.5` | `int`, `float` | |
| `true` / `false` | `True` / `False` | |
| `null` | `None` | |

> **Tip:** Build long lookups one step at a time. Print `data["houses"]`, then
> `data["houses"][0]`, then `data["houses"][0]["seminars"]`, and so on. After each step, ask yourself whether you're
> holding a list or a dict right now.

## Questions to be able to answer before the exam

- Which tables are full right now?
- Which students are on the `auditor` track, and what is each one's home house?
- Which seminars have a `requires` list, and which students have finished those requirements?
- Which leaders run tables at more than one house?
- Which seminars are free?
- How would you find every table a given student is registered for?

## Also review

The JSON Routes Lab (`json-routes-lab`): route decorators, path
parameters, `dict` request bodies, `HTTPException` status codes (400, 403, 404, 409), and
returning dicts and lists.
