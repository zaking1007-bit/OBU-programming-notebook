# Product Spec: Club Event Calendar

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
- Put the server in `app.py` and the client in `static/index.html`, `static/app.js`, and `static/style.css`. Running `python app.py` starts the server with Uvicorn at http://localhost:8000 and serves the client at `/` (mount the `static` folder with `StaticFiles(directory="static", html=True)` after the API routes). The server saves its data in `club_events.json` in the same folder as `app.py`. Include brief comments.

---

## §1 Product Vision
**Problem statement:** Campus clubs announce events on posters, Instagram, and in chapel slides. Students miss events they would have gone to, and clubs accidentally schedule on the same night.

**Vision:**
FOR students and club officers WHO want to know what's happening on campus, THE Club Event Calendar IS A shared web app THAT lists every club's upcoming events in date order. UNLIKE posters and scattered social media, OUR PRODUCT shows every club's events in one list.

**Out of scope** (the product will NOT):
- Have user accounts or logins
- Take RSVPs or sell tickets
- Show a month-grid calendar view (a date-ordered list only)
- Send reminders or sync with Google or Apple calendars
- Store images or flyers
- Keep data permanently on the hosted copy (that needs a database; see the trade-off in §5)

## §2 Users & Personas
| Persona | Description | Goal | Frustration today | Device / tech comfort |
|---------|-------------|------|-------------------|-----------------------|
| Olivia, 20 | Junior, secretary of the Pre-Med Club | Get more students to the club's speaker night | Posters get covered up within a day | Laptop browser; high |
| Ethan, 18 | Freshman looking for things to do | See what's on this week | Hears about events after they happen | Phone browser; high |

## §3 User Stories

**US-1:** As a club officer, I want to add an event so that students can see it.
- *Given* I'm on "Add event," *when* I fill in the title, club, date, start time, and location and click "Add event," *then* "Event added." appears and it's listed on "Upcoming events."
- *Given* I leave the title blank, *when* I click "Add event," *then* "Title is required" appears and nothing is saved.
- *Given* I pick a date and start time that have already passed (including earlier today), *when* I click "Add event," *then* "Event time must be in the future" appears and nothing is saved.

**US-2:** As a student, I want to see upcoming events in date and time order, grouped by day, so that I can plan my week.
- *Given* events the day after tomorrow at 19:00, tomorrow at 18:00, and the day after tomorrow at 12:00, *when* I open "Upcoming events," *then* I see a heading for tomorrow (for example "Thursday, November 19") with the 18:00 event, then a heading for the day after with the 12:00 event above the 19:00 event.
- *Given* an event dated yesterday, or today with a start time that has already passed, *when* I open "Upcoming events," *then* it is not listed.
- *Given* there are no upcoming events, *when* I open "Upcoming events," *then* the page shows "No upcoming events."

**US-3:** As a student, I want to filter events by club so that I can follow the clubs I care about.
- *Given* 3 upcoming events and 1 is from "Pre-Med Club," *when* I choose Pre-Med Club in the Club box, *then* only that event is listed.
- *Given* a club has no upcoming events, *when* I choose it, *then* the page shows "No upcoming events for \<club\>."

**US-4:** As a club officer, I want to cancel an event so that students don't show up for nothing.
- *Given* an upcoming event "Speaker Night," *when* I choose it on "Cancel event" and click "Cancel event," *then* "Event canceled." appears and on "Upcoming events" it shows "CANCELED" next to its title.
- *Given* there are no upcoming events that aren't already canceled, *when* I open "Cancel event," *then* the page shows "No events to cancel." and no button.

**US-5:** As a club officer, I want a warning when another event is already at the same date and start time so that we avoid clashes.
- *Given* an event exists tomorrow at 19:00, *when* I add another event tomorrow at 19:00, *then* it is saved but a yellow warning says "Another event starts at the same time: \<title\>."

**US-6:** As a student, I want a "This week" view that shows only the next 7 days.

**US-7:** As a student, I want to RSVP and get a reminder an hour before.

## §4 Prioritized Backlog / MVP
| Priority | Story IDs |
|----------|-----------|
| **Must (MVP)** | US-1, US-2, US-3, US-4 |
| Should | US-5 |
| Could | US-6 |
| Won't (this time) | US-7 (RSVPs and reminders are out of scope) |

## §5 Architecture & Tech Stack
**Diagram:**
```mermaid
flowchart LR
    subgraph client["Browser (client)"]
        ui["static/index.html<br/>static/app.js<br/>static/style.css<br/><br/>Presentation: screens,<br/>forms, and tables"]
    end
    subgraph server["Server: app.py (FastAPI)"]
        api["API routes<br/>(see the table below)"]
        logic["Business logic:<br/>validation, ordering, grouping, cancel"]
        data[("club_events.json")]
        api --> logic
        logic <-->|"reads / writes"| data
    end
    ui -->|"HTTP request (JSON body)"| api
    api -->|"JSON response"| ui
```

**API** (the contract between client and server; every request and response body is JSON):
| Method | Path | Client sends | Server returns |
|--------|------|--------------|----------------|
| GET | `/api/events?club=<club>` | `club` is optional | 200 and a list of upcoming events in the §5 order |
| POST | `/api/events` | JSON: title, club, date, start_time, location, description | 201 and the new event, plus a `warning` field if another event starts at the same date and time (Should, US-5); 400 and an error message on bad input |
| POST | `/api/events/<id>/cancel` | nothing | 200 and the updated event; 400 if it's already canceled or has already started ("This event has already started"); 404 if there's no such event |

**Tech stack:**
- **Server:** Python 3.10 or newer, FastAPI, and Uvicorn (the program that runs a FastAPI app), in one file, `app.py`. Besides those, only Python's standard library (for example `json` and `datetime`). Request bodies are read as plain dictionaries, with no Pydantic models or other classes. A `requirements.txt` file lists `fastapi` and `uvicorn`.
- **Client:** one page, `static/index.html`, with `static/app.js` and `static/style.css`. Plain HTML, CSS, and JavaScript, with no frameworks or outside libraries. The page switches between screens without reloading and gets all data from the API.
- **Data:** one JSON file on the server. Only the server reads or writes it.

**Business rules:**
- **Upcoming** means the event's date and start time are later than now. Events that have started stay in the data file but are never shown and can't be canceled (canceling one returns 400 "This event has already started").
- **Ordering:** by date, then start time, earliest first. On a tie, the event added first comes first.
- Events are grouped under a heading for each date, written like "Friday, November 20."
- Canceled events still appear (so people learn they're canceled) with "CANCELED" before the title. Canceling cannot be undone in the MVP.
- **Anyone can add or cancel any event** (there are no logins). "Club officer" in §3 describes who we expect to use those screens, not a permission the app checks. We accept this risk for the MVP; a real version would need officer accounts.
- The server reads the data file when it handles each request and writes it after every change.
- **One change at a time:** every request that changes data holds one shared lock (`threading.Lock`) from reading the file until the new version is written. The server writes to a temporary file first and then renames it over the real one (`os.replace`). Two people clicking at the same moment never overwrite each other's change or get the same id.

**Trade-off:** We chose a simple list grouped by day instead of a month-grid calendar. A list is much easier to build with plain HTML and reads well on a phone, but you can't see a whole month at a glance.

**Constraints:** The server runs with `python app.py` on port 8000. It reads and writes `club_events.json` in the same folder, and creates it if it's missing.

## §6 Data Model
The data file holds a JSON list of events.

**Entity: Event**
| Field | Type | Required? | Allowed values / rules | Example |
|-------|------|-----------|------------------------|---------|
| id | whole number | yes | assigned automatically; 1 more than the highest so far | 8 |
| title | text | yes | 1–60 characters | "Speaker Night: Life as an ER Doctor" |
| club | choice | yes | Pre-Med Club, Computer Science Club, Outdoor Club, International Student Association, Drama Club, Gaming Club, Other | "Pre-Med Club" |
| date | text date | yes | YYYY-MM-DD; date + start_time must be later than now when added | "2026-11-20" |
| start_time | text time | yes | HH:MM, 24-hour | "19:00" |
| location | text | yes | 1–60 characters | "Science Hall 101" |
| description | text | no | 0–300 characters; empty string if none | "Free pizza!" |
| canceled | true/false | yes | starts as false | false |

## §7 Screens
**Every page:** the title "Club Event Calendar" at the top. A navigation bar under the title switches between **Upcoming events** (the default), **Add event**, and **Cancel event**.

**Upcoming events**
- A "Club" drop-down: All (the default), then the clubs.
- For each date, a heading like "Friday, November 20," then one entry per event: start time shown as "7:00 PM," title (with "CANCELED" in front if canceled), club, location, and description if any.
- None upcoming: "No upcoming events." None for the chosen club: "No upcoming events for \<club\>."

**Add event**
- A "Title" box (60 characters at most), a "Club" drop-down, a "Date" picker that starts on today, a "Start time" time picker, a "Location" box (60 characters at most), and an optional "Description" box (300 characters at most).
- An "Add event" button. Blank title or location: "Title is required" or "Location is required." A date and time that have already passed: "Event time must be in the future." Otherwise save, show "Event added.", and clear the boxes.

**Cancel event**
- A drop-down of upcoming events that aren't canceled, shown as "Date Time – Title – Club."
- A "Cancel event" button that shows "Event canceled."
- None: "No events to cancel." and no button.

Messages appear just below the navigation bar: success in green, problems (including every `detail` message the server returns) in red, warnings in yellow, empty states in blue.

## §8 Non-Functional Requirements
- NFR-1: On a laptop, events remain after stopping the server (Ctrl+C) and starting it again.
- NFR-2: Nothing a user types or clicks ever shows a Python error or traceback in the browser. Every API error is status 400 or 404 with JSON and a plain message in its `detail` field; the server never returns 422 or 500 for bad input.
- NFR-3: "Upcoming events" appears within 1 second with 300 events stored.
- NFR-4: Works in current Chrome, Safari, and Edge, and is usable at phone width.

## §9 Test & Deployment Plan
**Acceptance tests** (start the server with `python app.py`, open http://localhost:8000, and try each one in the browser):
- [ ] With no data file, "Upcoming events" shows "No upcoming events."
- [ ] Adding "Speaker Night" / Pre-Med Club / a future date / 19:00 / Science Hall 101 shows "Event added." and it appears under the right date heading.
- [ ] A blank title shows "Title is required"; a start time one hour ago today shows "Event time must be in the future."
- [ ] **Order:** add events the day after tomorrow at 19:00, tomorrow at 18:00, and the day after tomorrow at 12:00. They appear under two date headings in the order tomorrow 18:00, day after tomorrow 12:00, day after tomorrow 19:00.
- [ ] Choosing Pre-Med Club shows only its events; a club with none shows "No upcoming events for \<club\>."
- [ ] Canceling "Speaker Night" shows "Event canceled." and it appears with "CANCELED" in front; it's gone from the "Cancel event" drop-down.
- [ ] Edit an event's date in the data file to yesterday: it no longer appears.
- [ ] Edit an event to today's date with a start time one hour ago: it no longer appears.
- [ ] Stop the server with Ctrl+C and start it again: all events are still there.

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
