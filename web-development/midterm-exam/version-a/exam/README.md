# Web Programming Midterm (Version A): Redbud Classical Academy

You'll write FastAPI routes that work with [data/school.json](data/school.json), the same
data file you explored in the midterm prep.

The exam has two parts:

| Part | Where | Time | Points | What it checks |
|---|---|---|---|---|
| **1** | In class | 50 minutes | 40 | What you know: the JSON Routes Lab skills, on data you've studied |
| **2** | Take-home | Due 48 hours after class starts | 60 | Lab-level routes, then **stretch** tasks that need things the lab didn't cover |

## Setup (do this in the first two minutes)

```bash
conda activate web-midterm         # or activate the .venv you made for the prep
pytest -k test_examples            # 2 tests should pass; if not, raise your hand
uvicorn app.main:app --reload      # optional: try routes at http://127.0.0.1:8000/docs
```

## Files

| File | What it is |
|---|---|
| `data/school.json` | The data (same as the prep) |
| `app/main.py` | **Your routes go here** (Parts 1 and 2) |
| `tests/test_exam.py` | Tests for Part 1 and for B1–B4 (don't edit) |
| `tests/test_mine.py` | **Your tests go here** (task C3) |

---

# Part 1: In class (50 minutes, 40 points)

**Allowed:** this README, the docstrings in `main.py`, your server's `/docs` page, your own prep
folder, your JSON Routes Lab, the [FastAPI documentation](https://fastapi.tiangolo.com/), web
searches, and AI as a helper (explaining concepts and error messages, helping you debug).
**Not allowed:** AI writing code for you (including your tests), AI autocomplete in your
editor, or help from anyone else.

| AI use | OK? |
|---|---|
| "What does this error mean?" or "Why does this route return 422?" | ✅ |
| "Explain how query parameters work in FastAPI." | ✅ |
| "Here's my route. Where is the bug?" It points to the problem, and **you** write the fix. If it shows you code, don't copy it. | ✅ |
| Asking for a route, a function, a test, or a fix as code, then using it | ❌ |
| GitHub Copilot or any other AI autocomplete in your editor. **Turn it off before you start.** | ❌ |

**Before you leave:** upload `app/main.py` to the Canvas assignment **Midterm Part 1**.
Part 1 is graded from that upload. You can keep fixing Part 1 at home, and fixes in your final
submission earn back **half** of the Part 1 points you missed.

**How earn-back works.** Each Part 1 task is scored on its own:

> task score = in-class points + ½ × (final points − in-class points)

A task's points are its value × the share of its tests you pass. Example: A4 is worth 12. If
your in-class upload passes none of A4's tests and your final file passes all of them, A4
scores 0 + ½ × 12 = **6**. A final file that does worse on a task never lowers that task's
score, and no task scores more than its value. Only your total is rounded (to one decimal).

| Task | Route | Points | Tests |
|---|---|---|---|
| A1 | `GET /campuses/{code}` | 8 | `pytest -k test_a1` |
| A2 | `GET /campuses/{code}/subjects/{number}` | 8 | `pytest -k test_a2` |
| A3 | `GET /pupils/{pupil_id}/sections` | 12 | `pytest -k test_a3` |
| A4 | `POST /sections/search` | 12 | `pytest -k test_a4` |

Each route already has its decorator, function signature, and a docstring that **is the
spec**: example request, example response, and error codes. Replace the
`raise HTTPException(status_code=501, ...)` line with a working implementation. Use the
provided helpers (`find_campus`, `subject_id`, `seats_left`) and example routes.

- **A2:** `number` is typed `int`, so you can compare it with the data directly.
- **A4:** `day` must be one of `"M"`, `"T"`, `"W"`, `"R"`, `"F"`. Anything else, including a
  list, returns 400. A section matches when `day` is **one of** the days it meets.

Finished early? Start Part 2.

### JSON ↔ Python reminder

| JSON | Python | How to get inside it |
|---|---|---|
| `{ }` object | `dict` | `d["key"]`, `d.get("key", default)`, `for key, value in d.items()` |
| `[ ]` array | `list` | `lst[0]`, `for item in lst`, `len(lst)`, `x in lst` |
| `null` | `None` | |

---

# Part 2: Take-home (60 points, due 48 hours after class starts)

**Allowed:** everything from Part 1, including web searches and AI as a helper or debugger.
**Not allowed:** AI writing code for you (including your C3 tests), AI autocomplete in your
editor, or help from other people. The AI table in Part 1 applies here too.

**Submit:** upload `app/main.py` **and** `tests/test_mine.py` to the Canvas assignment
**Midterm Part 2**.

| Task | What | Points | Tests provided? |
|---|---|---|---|
| B1 | `find_subject()` + `POST /enrollments` | 10 | Yes: `pytest -k test_b1` |
| B2 | `POST /pupils` | 10 | Yes: `pytest -k test_b2` |
| B3 | `GET /tutors` | 8 | Yes: `pytest -k test_b3` |
| B4 | `POST /reports/subjects` | 8 | Yes: `pytest -k test_b4` |
| C1 | `GET /sections` with **query parameters** | 8 | **No** |
| C2 | **Waitlist** + `DELETE` an enrollment | 10 | **No** |
| C3 | **Your own tests** for C1 and C2 | 6 | (you write them) |
| Bonus | Required subjects in `/enrollments` | +5 | Yes: `pytest -m bonus` |

The **B** tasks use the same skills as the lab. The **C** tasks are the stretch: they use
FastAPI features the lab didn't teach, and no tests are provided. Your instructor grades C1 and
C2 with tests you haven't seen, so test your routes yourself. That's what C3 is for.

## B1 `find_subject()` + `POST /enrollments` (10 points)

The stub and its docstring are in `main.py`. Do the checks **in the order listed**. A `part-time`
pupil who tries to enroll at another campus gets **403 Forbidden**.

## B2 `POST /pupils`: add a pupil (10 points)

Request body:

```json
{
  "pupil_id": "P200",
  "name": "Jamie Cruz",
  "home_campus": "shw",
  "status": "part-time",
  "history": [ { "subject": "SHW 130", "mark": 5 } ]
}
```

- `history` is **optional**. If it's missing, store an empty list.
- Store `home_campus` in upper case.
- Store the pupil in `school["pupils"]` under the key `pupil_id`. Don't store the id inside
  the pupil dict.
- Don't change the data at all if the request is rejected.
- Respond with status **201**:

  ```json
  { "pupil_id": "P200",
    "pupil": { "name": "Jamie Cruz", "home_campus": "SHW", "status": "part-time",
                "history": [ { "subject": "SHW 130", "mark": 5 } ] } }
  ```

| Status | When |
|---|---|
| 400 | `pupil_id`, `name`, `home_campus`, or `status` is missing |
| 400 | `home_campus` is not an existing campus code |
| 400 | `status` is not `"part-time"` or `"full-time"` |
| 400 | `history` is not a list, or any item in it is missing `subject` or `mark` |
| 400 | any `mark` is not a whole number from 1 to 5 (use the provided `is_whole_number()`) |
| 409 | `pupil_id` already exists |

## B3 `GET /tutors`: group sections by tutor (8 points)

Tutors aren't stored anywhere as their own list. **Build** this by walking every section.

```json
{
  "count": 6,
  "tutors": [
    ...
    {
      "name": "Priya Shah",
      "campuses": ["NOR", "SHW"],
      "sections": [
        { "subject": "NOR 150", "section": "A" },
        { "subject": "SHW 130", "section": "B" }
      ],
      "total_enrolled": 1
    }
  ]
}
```

- `campuses` lists each campus code the tutor teaches at **once**, sorted.
- `sections` is in the order the sections appear in the data.
- `total_enrolled` is the sum of `len(enrolled)` over that tutor's sections.
- Sort `tutors` by `name`.

## B4 `POST /reports/subjects`: subject report (8 points)

Request body: `{ "subjects": ["NOR 110", "EDM 320", "CHE 999"] }`

Response:

```json
{
  "report": {
    "NOR 110": { "sections": 2, "capacity": 7, "enrolled": 4, "revenue": 80, "average_mark": 4.5 },
    "EDM 320": { "sections": 1, "capacity": 2, "enrolled": 1, "revenue": 40, "average_mark": null }
  },
  "unknown": ["CHE 999"]
}
```

- `report` is a dict whose **keys come from the request**.
- `capacity` and `enrolled` are totals over all of the subject's sections.
- `revenue` = `enrolled` × the subject's `fee`.
- `average_mark` is the average of every pupil's `history` mark for that subject, rounded
  to 1 decimal place, or `null` (`None`) if nobody has a mark for it.
- Ids that don't match a subject go in `unknown`.
- **400** if `subjects` is missing or is not a list.

## C1 `GET /sections`: search with query parameters (8 points, stretch)

A4 sent its filters in a JSON body. The usual way to filter a `GET` is with **query
parameters** in the URL. Read the FastAPI tutorial page *Query Parameters*.

```text
GET /sections?day=T
GET /sections?day=M&open_only=true&max_fee=25&campus=nor
```

1. Move A4's filtering loop into a plain function (not a route):

   ```python
   def find_sections(day, max_fee=None, open_only=False, campus=None):
       """Return the list of result dicts for every section that passes the filters."""
   ```

   Then make **both** `POST /sections/search` and `GET /sections` call it. Don't copy the loop.
2. `GET /sections` takes `day` (required), `max_fee` (optional int), `open_only` (optional bool,
   default false), and `campus` (optional). The filters mean exactly what they mean in A4.
3. The response has the same shape as A4: `{"count": ..., "results": [...]}`. For the same
   filters, both routes return identical JSON.

| Status | When |
|---|---|
| 422 | `day` is missing, or `max_fee` isn't a number (FastAPI does this for you) |
| 400 | `day` is not one of the five day letters (your code) |

## C2 Waitlist and cancel (10 points, stretch)

**Part 1: join a waitlist.** Extend `POST /enrollments` so the body may include
`"waitlist": true`.

- If the section is **full** and `waitlist` is `true`: add the pupil id to the end of the
  section's `"waitlist"` list, and respond with status **202 Accepted**:

  ```json
  { "pupil_id": "P105", "subject": "NOR 110", "section": "A", "waitlist_position": 1 }
  ```

  Sections in the data don't have a `"waitlist"` key until someone joins one. Create it when you
  need it.
- If the section is full and `waitlist` is missing or not `true`: **409**, as before.
- If the section has seats, `waitlist` is ignored. Enroll the pupil normally (201).
- **409** if the pupil is already on that section's waitlist. Check this right after the
  "already enrolled" check.

Your route's decorator says `status_code=201`. To send 202 for just this case, read the FastAPI
page *Response - Change Status Code*.

**Part 2: cancel.** Add:

```text
DELETE /campuses/{code}/subjects/{number}/sections/{section_id}/enrollments/{pupil_id}
```

- If the pupil is **enrolled**: remove them. If the waitlist isn't empty, move the **first**
  pupil on it into `enrolled`. That pupil is "promoted".
- If the pupil is only **on the waitlist**: remove them from the waitlist. Nobody is promoted.
- Respond with status **200**:

  ```json
  { "removed": "P101", "promoted": "P105", "seats_left": 0, "waitlist": ["P103"] }
  ```

  `promoted` is `null` when nobody was promoted. `waitlist` is what's left on it (`[]` if empty).
- **404** if the campus, subject, or section doesn't exist, or the pupil is neither enrolled nor
  on the waitlist.

## C3 Your own tests (6 points)

There are no provided tests for C1 or C2. Write them in [tests/test_mine.py](tests/test_mine.py).
A template with one example test is there. Your tests must:

- include **at least 6** tests: at least 2 for C1, and at least 3 for C2 with **at least 1
  for each part** of C2;
- include **at least 2** error cases (400, 404, 409, or 422);
- include **at least 1** test that checks the **data** after a change (for example, the
  pupil really is in `enrolled` after a promotion), not just the status code;
- all pass against your own code. Your tests are also run against the instructor's solution,
  where they should all pass too.

```bash
pytest tests/test_mine.py -v
```

How C3 is graded:

| Points | Requirement |
|---|---|
| 2 | At least 6 tests: ≥ 2 for C1, ≥ 3 for C2, and at least 1 for each part of C2 |
| 1 | At least 2 error cases |
| 1 | At least 1 test checks the data after a change, not only the status code |
| 2 | All pass against the instructor's solution, and each is meaningful: it would fail if the route it tests were broken |

## Bonus: required subjects (+5)

Extend `/enrollments`: right after the "already enrolled / already on the waitlist" checks, return
**409** if the pupil's `history` doesn't include every subject in the subject's `requires`
list. This comes **before** the full/waitlist check. Make `detail` a dict:

```json
{ "detail": { "message": "Missing required subjects", "missing": ["NOR 110"] } }
```

---

## Reminders

- Each test starts from a fresh copy of the data. The running server does not; restart it
  (or save a file with `--reload` on) to reset it.
- **`KeyError` → 500:** use `d.get("key")` for optional body fields; check `"key" in d` for
  required ones.
- **`110 == "110"` is `False`.** Subject numbers are ints in the data; ids arrive as strings.
- **Returning too early:** `return` inside a loop stops at the first match.
- Code that crashes (a 500 response) earns little partial credit. If you're stuck on a task,
  move on and come back.
