# Product Spec: Dorm Chore Rotation Tracker

**Team:** Example (instructor model)
**Date:** —

---

## Instructions for the AI
> *Paste this section along with the rest of the document when handing it to an AI coding assistant.*

You are a software developer. Build the application described in this document.
- Build **only** the stories marked **Must** in §4. Do not add features that aren't listed.
- Use exactly the tech stack in §5: a Python server built with FastAPI, and a browser client written in plain HTML, CSS, and JavaScript. Use no other packages, frameworks, build tools, or libraries loaded from the internet.
- The client and server talk **only** through the API in §5, using `fetch` and JSON. The client never reads the data file. The server never builds HTML pages; it returns JSON and serves the client's static files.
- The server is in charge of the rules. It checks every business rule in §5, every field rule in §6, and every bad-input case in §7, even if the client checks them too. On bad input it raises `HTTPException(status_code=400, detail="<message>")`, which FastAPI sends as `{"detail": "<message>"}`; for an id that doesn't exist it uses status 404. The client shows the `detail` message exactly as written.
- Use §7's exact message when it gives one. Otherwise use these, where \<Label\> is the field's label from §7:
  - missing, blank, or only spaces: "\<Label\> is required"
  - too long: "\<Label\> must be \<n\> characters or fewer"
  - not one of the allowed values: "\<Label\> must be one of: \<values separated by commas\>"
  - not a real date in YYYY-MM-DD form: "\<Label\> must be a date like 2026-11-20"; not a real time in HH:MM form: "\<Label\> must be a time like 18:00"
  - not a whole number, or out of range: "\<Label\> must be a whole number from \<min\> to \<max\>"
  - Check only the fields the client sends (the "Client sends" column of the API table in §5), in the order listed there, and report only the first problem.
  - Fields the server fills in itself (ids, dates and times it records, and starting values such as `false` or the first name in a list) are not request data. Never report them as missing; if the client sends them anyway, ignore them.
- Any request FastAPI itself can't read (a body that isn't a JSON object, or an id in the path that isn't a whole number) also gets status 400 with the detail "Bad request", never 422. Add an exception handler for `RequestValidationError` that does this.
- Read each request body as a plain dictionary (a route parameter like `body: dict`). Do not define Pydantic models or any other classes.
- Use exactly the entities, fields, and allowed values in §6.
- "Today" and "now" always come from the server's clock, never the browser's. The server runs in the campus time zone (US Central).
- Every acceptance criterion in §3 for a Must story must pass.
- If something is ambiguous, choose the simplest option and list your assumptions at the end of your response.
- Put the server in `app.py` and the client in `static/index.html`, `static/app.js`, and `static/style.css`. Running `python app.py` starts the server with Uvicorn at http://localhost:8000 and serves the client at `/` (mount the `static` folder with `StaticFiles(directory="static", html=True)` after the API routes). The server saves its data in `chores.json` in the same folder as `app.py`. Include brief comments.

---

## §1 Product Vision
**Problem statement:** Suitemates agree to share chores, but nobody remembers whose turn it is. The same people end up doing the trash every week, and arguments start.

**Vision:**
FOR suitemates sharing a dorm suite WHO split weekly chores, THE Dorm Chore Rotation Tracker IS A shared web app THAT rotates chores automatically every week and shows who has done theirs. UNLIKE a whiteboard that nobody updates, OUR PRODUCT always knows whose turn it is.

**Out of scope** (the product will NOT):
- Have user accounts or logins
- Support more than one suite
- Send reminders or notifications
- Let people trade or skip turns
- Keep data permanently on the hosted copy (that needs a database; see the trade-off in §5)

## §2 Users & Personas
| Persona | Description | Goal | Frustration today | Device / tech comfort |
|---------|-------------|------|-------------------|-----------------------|
| Sam, 19 | Sophomore, lives in a 4-person suite | Know which chore is his this week | The whiteboard chart is always out of date | Phone browser; high |
| Grace, 20 | Junior, the suitemate who set up the chart | Stop being the one who checks on everyone | Has to remind people in the group chat every week | Laptop browser; high |

## §3 User Stories

**US-1:** As a suitemate, I want to set up the list of residents so that chores can rotate among us.
- *Given* I'm on "Setup," *when* I type "Sam" in the Resident box and click "Add resident," *then* "Sam" appears in the residents list.
- *Given* "Sam" is already a resident, *when* I add "sam," *then* "That resident is already listed" appears and nothing changes.
- *Given* there are already 8 residents, *when* I add another, *then* "A suite can have at most 8 residents" appears.

**US-2:** As a suitemate, I want to set up the list of chores so that everyone knows what needs doing.
- *Given* I'm on "Setup," *when* I type "Take out trash" in the Chore box and click "Add chore," *then* it appears in the chores list.
- *Given* I leave the chore blank, *when* I click "Add chore," *then* "Chore name is required" appears.

**US-3:** As a suitemate, I want to see who has each chore this week so that I know my job.
- *Given* residents Sam, Grace, Leo (in that order), chores Trash, Bathroom, Dishes (in that order), and this is week 0, *when* I open "This week," *then* it shows Trash – Sam, Bathroom – Grace, Dishes – Leo.
- *Given* the same setup in week 1, *when* I open "This week," *then* it shows Trash – Grace, Bathroom – Leo, Dishes – Sam.
- *Given* there are no residents or no chores, *when* I open "This week," *then* the page shows "Add residents and chores on the Setup page first."

**US-4:** As a suitemate, I want to check off my chore when I finish so that everyone can see it's done.
- *Given* "Trash" is not done this week, *when* I click its "Mark done" button, *then* its status shows "Done ✓" and the button is gone.
- *Given* "Trash" was marked done last week, *when* a new week starts, *then* its status shows "Not done" again.

**US-5:** As a suitemate, I want to see next week's assignments so that I can plan ahead.
- *Given* week 0 is this week, *when* I open "Next week," *then* it shows the week 1 assignments from US-3.

**US-6:** As a suitemate, I want to remove a resident who moves out.

**US-7:** As a suitemate, I want a text reminder on Sunday if my chore isn't done.

## §4 Prioritized Backlog / MVP
| Priority | Story IDs |
|----------|-----------|
| **Must (MVP)** | US-1, US-2, US-3, US-4 |
| Should | US-5 |
| Could | US-6 |
| Won't (this time) | US-7 (requires text messaging, which is out of scope) |

## §5 Architecture & Tech Stack
**Diagram:**
```mermaid
flowchart LR
    subgraph client["Browser (client)"]
        ui["static/index.html<br/>static/app.js<br/>static/style.css<br/><br/>Presentation: screens,<br/>forms, and tables"]
    end
    subgraph server["Server: app.py (FastAPI)"]
        api["API routes<br/>(see the table below)"]
        logic["Business logic:<br/>week number, rotation, done tracking"]
        data[("chores.json")]
        api --> logic
        logic <-->|"reads / writes"| data
    end
    ui -->|"HTTP request (JSON body)"| api
    api -->|"JSON response"| ui
```

**API** (the contract between client and server; every request and response body is JSON):
| Method | Path | Client sends | Server returns |
|--------|------|--------------|----------------|
| GET | `/api/residents` | nothing | 200 and the list of residents in the order added |
| POST | `/api/residents` | JSON: name | 201 and the updated list; 400 and an error message on bad input |
| GET | `/api/chores` | nothing | 200 and the list of chores in the order added |
| POST | `/api/chores` | JSON: name | 201 and the updated list; 400 and an error message on bad input |
| GET | `/api/week?offset=<0 or 1>` | `offset` 0 = this week (the default), 1 = next week | 200 and `{"week_monday": ..., "assignments": [{"chore", "resident", "done"}, ...]}` |
| POST | `/api/completions` | JSON: chore | 201 and the completion for this week; 400 if the chore doesn't exist or is already done this week |

**Tech stack:**
- **Server:** Python 3.10 or newer, FastAPI, and Uvicorn (the program that runs a FastAPI app), in one file, `app.py`. Besides those, only Python's standard library (for example `json` and `datetime`). Request bodies are read as plain dictionaries, with no Pydantic models or other classes. A `requirements.txt` file lists `fastapi` and `uvicorn`.
- **Client:** one page, `static/index.html`, with `static/app.js` and `static/style.css`. Plain HTML, CSS, and JavaScript, with no frameworks or outside libraries. The page switches between screens without reloading and gets all data from the API.
- **Data:** one JSON file on the server. Only the server reads or writes it.

**Business rules:**
- **Weeks start on Monday.** The start date is the Monday of the week the data file was first created; it is saved in the data file and never changes.
- **Week number** = the number of whole weeks between the start date and the Monday of the current week. The first week is week 0.
- **Rotation:** number the residents and chores from 0 in the order they were added. The chore at position *c* goes to the resident at position (*c* + week number) divided by the number of residents, keeping the **remainder**.
- If there are more chores than residents, some residents get more than one chore. If there are more residents than chores, some residents get none that week.
- **Anyone can mark any chore done** (there are no logins), and the app doesn't record who clicked. Suitemates are trusted to check off only their own chore; a real version would need accounts.
- A chore is "done" for a week only if a completion record exists for that chore and that week's Monday.
- Resident and chore names are compared ignoring upper/lower case and spaces at either end.
- The server reads the data file when it handles each request and writes it after every change.
- **One change at a time:** every request that changes data holds one shared lock (`threading.Lock`) from reading the file until the new version is written. The server writes to a temporary file first and then renames it over the real one (`os.replace`). Two people clicking at the same moment never overwrite each other's change or get the same id.

**Trade-off:** We chose a fixed rotation rule instead of letting people trade turns. It's predictable and easy to check by hand, but it can't handle "I'm away this weekend, can you cover?"

**Constraints:** The server runs with `python app.py` on port 8000. It reads and writes `chores.json` in the same folder, and creates it if it's missing.

## §6 Data Model
The data file holds one JSON object with four keys: `start_monday`, `residents`, `chores`, and `completions`.

**Entity: Settings** (the `start_monday` key)
| Field | Type | Required? | Allowed values / rules | Example |
|-------|------|-----------|------------------------|---------|
| start_monday | text date | yes | YYYY-MM-DD, a Monday; set once when the file is created | "2026-11-16" |

**Entity: Resident** (items in the `residents` list, in the order added)
| Field | Type | Required? | Allowed values / rules | Example |
|-------|------|-----------|------------------------|---------|
| name | text | yes | 1–30 characters; unique; at most 8 residents | "Sam" |

**Entity: Chore** (items in the `chores` list, in the order added)
| Field | Type | Required? | Allowed values / rules | Example |
|-------|------|-----------|------------------------|---------|
| name | text | yes | 1–40 characters; unique; at most 10 chores | "Take out trash" |

**Entity: Completion** (items in the `completions` list)
| Field | Type | Required? | Allowed values / rules | Example |
|-------|------|-----------|------------------------|---------|
| chore | text | yes | the name of an existing chore | "Take out trash" |
| week_monday | text date | yes | YYYY-MM-DD, the Monday of the week it was done | "2026-11-16" |

## §7 Screens
**Every page:** the title "Chore Rotation" at the top. A navigation bar under the title switches between **This week** (the default), **Next week**, and **Setup**.

**This week**
- A heading "Week of \<Monday's date\>."
- One row per chore, in chore order: chore name, assigned resident, status ("Done ✓" or "Not done"), and a "Mark done" button only if not done.
- Clicking "Mark done" saves a completion and refreshes the row.
- No residents or no chores: "Add residents and chores on the Setup page first."

**Next week** (Should)
- Same table for next week's Monday, without statuses or buttons.

**Setup**
- A "Resident" box (30 characters at most) and an "Add resident" button; the current residents listed in order below it.
- A "Chore" box (40 characters at most) and an "Add chore" button; the current chores listed in order below it.
- Bad input: "Resident name is required," "Chore name is required," "That resident is already listed," "That chore is already listed," "A suite can have at most 8 residents," "A suite can have at most 10 chores."
- Empty states: "No residents yet." and "No chores yet."

Messages appear just below the navigation bar: success in green, problems (including every `detail` message the server returns) in red, empty states in blue.

## §8 Non-Functional Requirements
- NFR-1: On a laptop, residents, chores, and completions remain after stopping the server (Ctrl+C) and starting it again.
- NFR-2: Nothing a user types or clicks ever shows a Python error or traceback in the browser. Every API error is status 400 or 404 with JSON and a plain message in its `detail` field; the server never returns 422 or 500 for bad input.
- NFR-3: Each page appears within 1 second.
- NFR-4: Usable at phone width in current Chrome and Safari, since most people will check on their phones.

## §9 Test & Deployment Plan
**Acceptance tests** (start the server with `python app.py`, open http://localhost:8000, and try each one in the browser):
- [ ] With no data file, "This week" shows "Add residents and chores on the Setup page first."
- [ ] Add residents Sam, Grace, Leo and chores Trash, Bathroom, Dishes. "This week" shows Trash – Sam, Bathroom – Grace, Dishes – Leo.
- [ ] Adding "sam" again shows "That resident is already listed."
- [ ] **Rotation:** edit `start_monday` in the data file to the Monday one week earlier. "This week" now shows Trash – Grace, Bathroom – Leo, Dishes – Sam.
- [ ] Clicking "Mark done" on Trash shows "Done ✓" and the button disappears.
- [ ] **New week resets:** in the data file, change Trash's completion `week_monday` to last week's Monday. Trash shows "Not done" again.
- [ ] Add a 4th chore with 3 residents: the 4th chore goes to the same resident as the 1st chore.
- [ ] Stop the server with Ctrl+C and start it again: everything is still there.

**Deployment:**
1. Put `app.py`, the `static/` folder, `requirements.txt` (two lines: `fastapi` and `uvicorn`), and a short README (what it does, how to run it) in a GitHub repository.
2. Connect the repository to a hosting service that runs Python web apps (for example Render's free web service), with the start command `uvicorn app:app --host 0.0.0.0 --port $PORT`. Set the host's `TZ` environment variable to `America/Chicago` so "today" and "now" match campus time. The host gives the app a public web address.
3. Every push to the repository redeploys the app automatically (continuous deployment).

Known limit: on the hosted copy, the data file starts over when the app restarts.

## §10 Retrospective
*(Filled in by the team after the Week 4 build.)*
- What went well:
- What we'd do differently:
- One thing we'll try next time:
