# Midterm Prep: The Magnificat Choir School Data

On the midterm you'll write FastAPI routes that work with the data in
[data/choir.json](data/choir.json). This folder lets you get to know that data **before**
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
pytest -k find_course       # run only the tests with "find_course" in the name
pytest -v                   # one line per test
python explore.py           # print some of your answers
```

The functions are in three levels:

| Level | Functions | What you practice |
|---|---|---|
| 1 | `school_name`, `chapel_names`, `find_chapel`, `choirmaster_office`, `chorister_guardian` | Chained `[...]` lookups; finding an item in a list vs. a dict |
| 2 | `course_ids`, `find_course`, `slot_days`, `spots_left` | Building ids from parts, and taking them apart again |
| 3 | `chorister_score`, `chapel_spots`, `chorister_slot_count`, `director_names`, `slots_on_day`, `average_score` | Nested loops to search, count, total, and collect |

The last test, `test_answers_follow_the_data`, changes a copy of the data and checks your
answers change with it. If you typed an answer in instead of computing it, that test fails.

---

## The data

This is the shape of `choir.json` with most entries left out:

```text
choir                                           dict
├── "school"     -> "Magnificat Choir School"   str
├── "season"     -> "Fall 2026"                 str
├── "chapels"    -> [ ... ]                     list of dicts
│     └── { "code": "CAT",
│           "name": "Cathedral",
│           "choirmaster": { "name", "email",
│                            "office": { "building": "Song School", "door": 4 } },
│           "courses": [                        list of dicts
│              { "number": 100,                 int (not a string!)
│                "title", "price",
│                "requires": ["CAT 100", ...],
│                "slots": [                     list of dicts
│                   { "slot": "AM",             str
│                     "director",
│                     "schedule": { "days": ["S"], "time": "09:00" },
│                     "spots": 3,
│                     "choristers": ["C501", "C502"] } ] } ] }
└── "choristers" -> { ... }                     dict keyed by chorister id
      └── "C505": { "name": "Clara", "guardian": "Sara Cohen",
                    "home_chapel": "TRI", "voice": "treble",
                    "history": [ { "course": "CAT 100", "score": 8 } ] }
```

Things to notice:

- **`chapels` is a list**, so you find one by looping. **`choristers` is a dict keyed by id**, so
  you find one with `data["choristers"]["C505"]`, with no loop needed.
- The word **`choristers` means two things**: the top-level dict of every chorister, and each slot's
  list of chorister ids. Check which one you're holding.
- A course **id** like `"CAT 100"` isn't stored anywhere. It's built from the chapel `code`
  and the course `number`.
- The chorister id is the **key**. It is not stored inside the chorister's dict. Each chorister has a `name` and
  a `guardian`; don't mix them up.
- `voice` is either `"treble"` or `"alto"`. `score` is a whole number from 1 to 10.
- Days are one letter each: `M T W R F` **and `S` for Saturday** (R = Thursday).
- Some slots are **full** (`len(choristers) == spots`). Some courses **require** another course
  first, and a chorister's `history` shows which courses they've finished.

### JSON ↔ Python cheat sheet

| JSON | Python | How to get inside it |
|---|---|---|
| `{ }` object | `dict` | `d["key"]`, `d.get("key", default)`, `for key, value in d.items()` |
| `[ ]` array | `list` | `lst[0]`, `for item in lst`, `len(lst)`, `x in lst` |
| `"text"` | `str` | `s.split()`, `s.upper()`, f-strings |
| `42`, `3.5` | `int`, `float` | |
| `true` / `false` | `True` / `False` | |
| `null` | `None` | |

> **Tip:** Build long lookups one step at a time. Print `data["chapels"]`, then
> `data["chapels"][0]`, then `data["chapels"][0]["courses"]`, and so on. After each step, ask yourself whether you're
> holding a list or a dict right now.

## Questions to be able to answer before the exam

- Which slots are full right now?
- Which choristers are `alto`, and what is each one's home chapel?
- Which courses have a `requires` list, and which choristers have finished those requirements?
- Which directors work at more than one chapel?
- Which slots meet on Saturday?
- How would you find every slot a given chorister is in?

## Also review

The JSON Routes Lab (`json-routes-lab`): route decorators, path
parameters, `dict` request bodies, `HTTPException` status codes (400, 403, 404, 409), and
returning dicts and lists.
