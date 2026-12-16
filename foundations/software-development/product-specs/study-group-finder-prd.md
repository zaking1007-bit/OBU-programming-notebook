# Product Spec: Study Group Finder (Calculus I)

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
- Put the server in `app.py` and the client in `static/index.html`, `static/app.js`, and `static/style.css`. Running `python app.py` starts the server with Uvicorn at http://localhost:8000 and serves the client at `/` (mount the `static` folder with `StaticFiles(directory="static", html=True)` after the API routes). The server saves its data in `study_sessions.json` in the same folder as `app.py`. Include brief comments.

---

## §1 Product Vision
**Problem statement:** Students in Calculus I want to study together before exams, but they don't know who else is studying, when, or where. Study sessions get organized in private chats that most of the class never sees.

**Vision:**
FOR students in one Calculus I course WHO want to study with classmates, THE Study Group Finder IS A shared web board THAT lists upcoming study sessions and lets anyone join one by adding their name. UNLIKE private group chats, OUR PRODUCT shows every session to the whole class.

**Out of scope** (the product will NOT):
- Have user accounts or logins
- Support more than one course
- Include chat, messaging, or video calls
- Send reminders or notifications
- Book rooms on campus
- Keep data permanently on the hosted copy (that needs a database; see the trade-off in §5)

## §2 Users & Personas
| Persona | Description | Goal | Frustration today | Device / tech comfort |
|---------|-------------|------|-------------------|-----------------------|
| Marcus, 18 | Freshman engineering major | Find a group to review derivatives before Exam 2 | Only knows two people in the class | Phone browser; high |
| Elena, 20 | Sophomore who retook the course; likes to lead sessions | Get enough people to fill a library room | Announces sessions in class but people forget the time | Laptop browser; medium |

## §3 User Stories

**US-1:** As a student, I want to create a study session so that classmates can join me.
- *Given* I'm on the "Create session" page, *when* I fill in the topic, date, start time, location, my name, and max size, and click "Create session," *then* "Session created." appears and the session is listed on "Upcoming sessions" with me as its first member.
- *Given* I leave the location blank, *when* I click "Create session," *then* "Location is required" appears and nothing is saved.
- *Given* I pick a date and start time that have already passed (including earlier today), *when* I click "Create session," *then* "Session time must be in the future" appears and nothing is saved.

**US-2:** As a student, I want to see upcoming sessions in date and time order so that I can find the next one.
- *Given* sessions the day after tomorrow at 18:00, tomorrow at 19:00, and the day after tomorrow at 15:00, *when* I open "Upcoming sessions," *then* they are listed tomorrow 19:00, day after tomorrow 15:00, day after tomorrow 18:00.
- *Given* a session dated yesterday, or today with a start time that has already passed, *when* I open "Upcoming sessions," *then* it is not listed and it can't be joined.
- *Given* there are no upcoming sessions, *when* I open "Upcoming sessions," *then* the page shows "No upcoming sessions."

**US-3:** As a student, I want to join a session by entering my name so that the organizer knows I'm coming.
- *Given* a session with 2 of 4 spots filled, *when* I choose it on "Join a session," type "Marcus," and click "Join," *then* "You joined." appears and the session shows 3 of 4.
- *Given* "Marcus" is already a member of that session, *when* I type "marcus" and click "Join," *then* "You're already in this session" appears and nothing changes.
- *Given* I leave my name blank, *when* I click "Join," *then* "Name is required" appears.

**US-4:** As a student, I want full sessions marked as full so that I don't try to join them.
- *Given* a session with 4 of 4 spots filled, *when* I open "Upcoming sessions," *then* its Spots column shows "Full."
- *Given* a full session, *when* I open "Join a session," *then* it is not in the drop-down.

**US-5:** As a student, I want to filter sessions by unit so that I can find help on a specific topic.
- *Given* 3 upcoming sessions and 1 is "Unit 3: Derivatives," *when* I choose that unit in the Unit box, *then* only that session is listed.

**US-6:** As a student, I want to leave a session so that my spot opens up for someone else.

**US-7:** As an organizer, I want to message everyone in my session.

## §4 Prioritized Backlog / MVP
| Priority | Story IDs |
|----------|-----------|
| **Must (MVP)** | US-1, US-2, US-3, US-4 |
| Should | US-5 |
| Could | US-6 |
| Won't (this time) | US-7 (requires messaging, which is out of scope) |

## §5 Architecture & Tech Stack
**Diagram:**
```mermaid
flowchart LR
    subgraph client["Browser (client)"]
        ui["static/index.html<br/>static/app.js<br/>static/style.css<br/><br/>Presentation: screens,<br/>forms, and tables"]
    end
    subgraph server["Server: app.py (FastAPI)"]
        api["API routes<br/>(see the table below)"]
        logic["Business logic:<br/>validation, ordering, joining, full check"]
        data[("study_sessions.json")]
        api --> logic
        logic <-->|"reads / writes"| data
    end
    ui -->|"HTTP request (JSON body)"| api
    api -->|"JSON response"| ui
```

**API** (the contract between client and server; every request and response body is JSON):
| Method | Path | Client sends | Server returns |
|--------|------|--------------|----------------|
| GET | `/api/sessions?unit=<unit>` | `unit` is optional | 200 and a list of upcoming sessions in the §5 order |
| POST | `/api/sessions` | JSON: unit, topic, date, start_time, location, organizer, max_size | 201 and the new session; 400 and an error message on bad input |
| POST | `/api/sessions/<id>/members` | JSON: name | 200 and the updated session; 400 if the name is blank, already a member, the session is full ("This session is full"), or the session has already started ("This session has already started"); 404 if there's no such session |

**Tech stack:**
- **Server:** Python 3.10 or newer, FastAPI, and Uvicorn (the program that runs a FastAPI app), in one file, `app.py`. Besides those, only Python's standard library (for example `json` and `datetime`). Request bodies are read as plain dictionaries, with no Pydantic models or other classes. A `requirements.txt` file lists `fastapi` and `uvicorn`.
- **Client:** one page, `static/index.html`, with `static/app.js` and `static/style.css`. Plain HTML, CSS, and JavaScript, with no frameworks or outside libraries. The page switches between screens without reloading and gets all data from the API.
- **Data:** one JSON file on the server. Only the server reads or writes it.

**Business rules:**
- **Ordering:** by date, then start time, earliest first. On a tie, the session created first comes first.
- **Upcoming** means the session's date and start time are later than now. Sessions that have started stay in the data file but are never shown and can't be joined (joining one returns 400 "This session has already started").
- The organizer's name is added as the first member when a session is created.
- A session is **full** when its number of members equals its max size.
- Names are compared ignoring upper/lower case and spaces at either end, so "Marcus" and " marcus " are the same person.
- The server reads the data file when it handles each request and writes it after every change.
- **One change at a time:** every request that changes data holds one shared lock (`threading.Lock`) from reading the file until the new version is written. The server writes to a temporary file first and then renames it over the real one (`os.replace`). Two people clicking at the same moment never overwrite each other's change or get the same id.

**Trade-off:** We chose to identify people by a typed name instead of logins. It's fast and simple, but someone could type another person's name. That's acceptable for one class where everyone knows each other.

**Constraints:** The server runs with `python app.py` on port 8000. It reads and writes `study_sessions.json` in the same folder, and creates it if it's missing.

## §6 Data Model
The data file holds a JSON list of sessions.

**Entity: Session**
| Field | Type | Required? | Allowed values / rules | Example |
|-------|------|-----------|------------------------|---------|
| id | whole number | yes | assigned automatically; 1 more than the highest so far | 3 |
| unit | choice | yes | Unit 1: Limits, Unit 2: Continuity, Unit 3: Derivatives, Unit 4: Applications of Derivatives, Unit 5: Integrals, Final Exam Review | "Unit 3: Derivatives" |
| topic | text | yes | 1–60 characters | "Chain rule practice" |
| date | text date | yes | YYYY-MM-DD; date + start_time must be later than now when created | "2026-11-20" |
| start_time | text time | yes | HH:MM, 24-hour | "18:00" |
| location | text | yes | 1–60 characters | "Library room 204" |
| organizer | text | yes | 1–40 characters | "Elena" |
| max_size | whole number | yes | 2–10 | 4 |
| members | list of text | yes | starts with the organizer; no duplicate names; length never more than max_size | ["Elena", "Marcus"] |

## §7 Screens
**Every page:** the title "Calculus I Study Group Finder" at the top. A navigation bar under the title switches between **Upcoming sessions** (the default), **Create session**, and **Join a session**.

**Upcoming sessions**
- A "Unit" drop-down: All (the default), then the 6 units.
- A table with the columns Date, Time, Unit, Topic, Location, Organizer, Spots ("2 of 4" or "Full"), Members (names separated by commas), in the ordering from §5.
- None upcoming: "No upcoming sessions." None in the chosen unit: "No sessions for \<unit\>."

**Create session**
- A "Unit" drop-down, a "Topic" box (60 characters at most), a "Date" picker that starts on today, a "Start time" time picker, a "Location" box (60 characters at most), a "Your name" box (40 characters at most), and a "Max size" number box (2–10, starting at 4).
- A "Create session" button. Blank topic, location, or name shows "Topic is required," "Location is required," or "Name is required." A date and time that have already passed shows "Session time must be in the future." Otherwise save, show "Session created.", and clear the boxes.

**Join a session**
- A drop-down of upcoming sessions that are not full, each shown as "Date Time – Topic – Location (2 of 4)," in the ordering from §5.
- A "Your name" box and a "Join" button. Blank name: "Name is required." Already a member: "You're already in this session." Otherwise add the name and show "You joined."
- No sessions to join: "No open sessions to join." and no button.

Messages appear just below the navigation bar: success in green, problems (including every `detail` message the server returns) in red, empty states in blue.

## §8 Non-Functional Requirements
- NFR-1: On a laptop, sessions remain after stopping the server (Ctrl+C) and starting it again.
- NFR-2: Nothing a user types or clicks ever shows a Python error or traceback in the browser. Every API error is status 400 or 404 with JSON and a plain message in its `detail` field; the server never returns 422 or 500 for bad input.
- NFR-3: "Upcoming sessions" appears within 1 second with 100 sessions stored.
- NFR-4: Works in current Chrome, Safari, and Edge, and is usable at phone width.

## §9 Test & Deployment Plan
**Acceptance tests** (start the server with `python app.py`, open http://localhost:8000, and try each one in the browser):
- [ ] With no data file, "Upcoming sessions" shows "No upcoming sessions."
- [ ] Creating a session with all fields shows "Session created." and lists it with Spots "1 of 4" and the organizer as a member.
- [ ] A blank location shows "Location is required"; nothing is saved.
- [ ] **Order:** create sessions for the day after tomorrow at 18:00, tomorrow at 19:00, and the day after tomorrow at 15:00. They list tomorrow 19:00, then day after tomorrow 15:00, then 18:00.
- [ ] Joining as "Marcus" shows "You joined." and Spots goes up by 1. Joining again as "marcus" shows "You're already in this session."
- [ ] Fill a max-size-2 session: it shows "Full" and disappears from the "Join a session" drop-down.
- [ ] Edit the data file to give a session yesterday's date: it no longer appears.
- [ ] Edit the data file to give a session today's date and a start time one hour ago: it no longer appears and isn't in the "Join a session" drop-down.
- [ ] Stop the server with Ctrl+C and start it again: all sessions and members are still there.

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
