# Product Spec: Personal Reading Log with Goals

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
- Put the server in `app.py` and the client in `static/index.html`, `static/app.js`, and `static/style.css`. Running `python app.py` starts the server with Uvicorn at http://localhost:8000 and serves the client at `/` (mount the `static` folder with `StaticFiles(directory="static", html=True)` after the API routes). The server saves its data in `reading_log.json` in the same folder as `app.py`. Include brief comments.

---

## §1 Product Vision
**Problem statement:** Students set a goal to read more for fun, but they forget what they've finished and can't tell whether they're on pace. By November the goal is forgotten.

**Vision:**
FOR a student WHO wants to read a set number of books this year, THE Personal Reading Log IS A personal web app THAT keeps a list of books and shows progress toward the yearly goal. UNLIKE a notes app list, OUR PRODUCT tells you whether you're ahead of or behind your goal.

**Out of scope** (the product will NOT):
- Have user accounts or logins; it is for one person on their own laptop
- Look up books online or show cover images
- Share lists or recommend books
- Send reminders
- Track goals in pages or minutes (books only)

## §2 Users & Personas
| Persona | Description | Goal | Frustration today | Device / tech comfort |
|---------|-------------|------|-------------------|-----------------------|
| Hannah, 19 | Sophomore English minor | Read 24 books this year | Lost track after March; can't remember what she read | Laptop browser; high |
| Chris, 22 | Senior engineering major, reads before bed | Read one book a month | Never knows if he's on pace until December | Laptop browser; medium |

## §3 User Stories

**US-1:** As a reader, I want to add a book to my log so that I can keep track of it.
- *Given* I'm on "Add book," *when* I type a title and author, choose a status, and click "Add book," *then* "Book added." appears and it's listed on "My books."
- *Given* I leave the title blank, *when* I click "Add book," *then* "Title is required" appears and nothing is saved.
- *Given* I choose status "Finished," *when* I click "Add book," *then* its finished date is set to today.

**US-2:** As a reader, I want to mark a book as finished so that it counts toward my goal.
- *Given* "Dune" has status "Reading," *when* I choose it on "Update status," pick "Finished," and click "Save," *then* "Status updated." appears and its finished date is today.
- *Given* "Dune" is "Finished," *when* I change it back to "Reading," *then* its finished date is cleared.

**US-3:** As a reader, I want to set a yearly goal so that I have a target.
- *Given* I'm on "Goal," *when* I enter 24 and click "Save goal," *then* "Goal saved." appears and the goal for the current year is 24.
- *Given* I enter 0, *when* I click "Save goal," *then* "Goal must be between 1 and 365" appears.

**US-4:** As a reader, I want to see my progress and whether I'm on pace so that I stay motivated.
- *Given* a goal of 24 and 10 books finished this year, *when* I open "Progress," *then* it shows "10 of 24 books (42%)" and a progress bar at 42%.
- *Given* it is day 183 of a 365-day year and a goal of 24, *when* I open "Progress," *then* "On pace" means at least 12 books finished (24 × 183 ÷ 365, rounded down); with 10 finished it shows "2 books behind pace."
- *Given* no goal has been set this year, *when* I open "Progress," *then* the page shows "Set a goal on the Goal page."

**US-5:** As a reader, I want to filter my books by status so that I can see my want-to-read list.
- *Given* 3 books with different statuses, *when* I choose "Want to read," *then* only that book is listed.

**US-6:** As a reader, I want to give finished books a 1–5 star rating.

**US-7:** As a reader, I want book details and covers filled in automatically from the internet.

## §4 Prioritized Backlog / MVP
| Priority | Story IDs |
|----------|-----------|
| **Must (MVP)** | US-1, US-2, US-3, US-4 |
| Should | US-5 |
| Could | US-6 |
| Won't (this time) | US-7 (requires internet access, which is out of scope) |

## §5 Architecture & Tech Stack
**Diagram:**
```mermaid
flowchart LR
    subgraph client["Browser (client)"]
        ui["static/index.html<br/>static/app.js<br/>static/style.css<br/><br/>Presentation: screens,<br/>forms, and tables"]
    end
    subgraph server["Server: app.py (FastAPI)"]
        api["API routes<br/>(see the table below)"]
        logic["Business logic:<br/>status rules, progress and pace math"]
        data[("reading_log.json")]
        api --> logic
        logic <-->|"reads / writes"| data
    end
    ui -->|"HTTP request (JSON body)"| api
    api -->|"JSON response"| ui
```

**API** (the contract between client and server; every request and response body is JSON):
| Method | Path | Client sends | Server returns |
|--------|------|--------------|----------------|
| GET | `/api/books?status=<status>` | `status` is optional | 200 and a list of books in the §5 order |
| POST | `/api/books` | JSON: title, author, status | 201 and the new book; 400 and an error message on bad input |
| PUT | `/api/books/<id>/status` | JSON: status | 200 and the updated book; 400 on a bad status; 404 if there's no such book |
| PUT | `/api/goal` | JSON: target_books | 200 and the goal for the current year; 400 if it's not 1–365 |
| GET | `/api/progress` | nothing | 200 and `{"year", "goal", "finished", "percent", "pace_message", "finished_books"}`; `goal` is null if none is set |

**Tech stack:**
- **Server:** Python 3.10 or newer, FastAPI, and Uvicorn (the program that runs a FastAPI app), in one file, `app.py`. Besides those, only Python's standard library (for example `json` and `datetime`). Request bodies are read as plain dictionaries, with no Pydantic models or other classes. A `requirements.txt` file lists `fastapi` and `uvicorn`.
- **Client:** one page, `static/index.html`, with `static/app.js` and `static/style.css`. Plain HTML, CSS, and JavaScript, with no frameworks or outside libraries. The page switches between screens without reloading and gets all data from the API.
- **Data:** one JSON file on the server. Only the server reads or writes it.

**Business rules:**
- A book's `finished_date` is set to today when its status becomes Finished and cleared when it changes to anything else.
- **Finished this year** counts books whose `finished_date` is in the current calendar year.
- **Percent** = finished this year ÷ goal × 100, rounded to the nearest whole number. The progress bar stops at 100%.
- **Pace target** = goal × (day of the year ÷ days in the year), rounded down. If finished ≥ pace target, show "On pace"; otherwise show "\<difference\> books behind pace." If finished ≥ goal, show "Goal reached! 🎉" instead.
- There is one goal per year; saving a new goal for the same year replaces the old one.
- **Ordering on "My books":** Reading first, then Want to read, then Finished; within Finished, the most recent finished date first; otherwise the book added most recently first.
- The server reads the data file when it handles each request and writes it after every change.
- **One change at a time:** every request that changes data holds one shared lock (`threading.Lock`) from reading the file until the new version is written. The server writes to a temporary file first and then renames it over the real one (`os.replace`). Two people clicking at the same moment never overwrite each other's change or get the same id.

**Trade-off:** We chose to count books, not pages. It's simpler to enter and understand, but a 900-page book counts the same as a 90-page one.

**Constraints:** The server runs with `python app.py` on port 8000. It reads and writes `reading_log.json` in the same folder, and creates it if it's missing. Intended to run on the reader's own laptop.

## §6 Data Model
The data file holds one JSON object with two keys: `books` (a list) and `goals` (a list).

**Entity: Book**
| Field | Type | Required? | Allowed values / rules | Example |
|-------|------|-----------|------------------------|---------|
| id | whole number | yes | assigned automatically; 1 more than the highest so far | 5 |
| title | text | yes | 1–80 characters | "Dune" |
| author | text | yes | 1–60 characters | "Frank Herbert" |
| status | choice | yes | Want to read, Reading, Finished | "Finished" |
| finished_date | text date | yes (always stored) | set by the server: YYYY-MM-DD when status is Finished, and the empty string `""` for any other status | "2026-11-17" or "" |

**Entity: Goal**
| Field | Type | Required? | Allowed values / rules | Example |
|-------|------|-----------|------------------------|---------|
| year | whole number | yes | a 4-digit year; unique | 2026 |
| target_books | whole number | yes | 1–365 | 24 |

## §7 Screens
**Every page:** the title "My Reading Log" at the top. A navigation bar under the title switches between **Progress** (the default), **My books**, **Add book**, **Update status**, and **Goal**.

**Progress**
- A heading with the current year, then "\<finished\> of \<goal\> books (\<percent\>%)," a progress bar, and the pace message from §5.
- Below it, a list of the books finished this year, most recent first.
- No goal for this year: "Set a goal on the Goal page."

**My books**
- A "Status" drop-down: All (the default) and the 3 statuses.
- A table with the columns Title, Author, Status, Finished, in the ordering from §5.
- No books: "Your log is empty. Add a book to get started." None with the chosen status: "No books marked \<status\>."

**Add book**
- A "Title" box (80 characters at most), an "Author" box (60 characters at most), a "Status" drop-down (starting at "Want to read"), and an "Add book" button.
- Blank title or author: "Title is required" or "Author is required." Otherwise save, show "Book added.", and clear the boxes.

**Update status**
- A drop-down of all books shown as "Title – Author (status)," a "New status" drop-down, and a "Save" button that shows "Status updated."
- No books: "No books yet." and no button.

**Goal**
- Shows the current year's goal if one exists. A "Books this year" number box (1–365) and a "Save goal" button that shows "Goal saved."

Messages appear just below the navigation bar: success in green, problems (including every `detail` message the server returns) in red, empty states in blue.

## §8 Non-Functional Requirements
- NFR-1: Books and goals remain after stopping the server (Ctrl+C) and starting it again.
- NFR-2: Nothing a user types or clicks ever shows a Python error or traceback in the browser. Every API error is status 400 or 404 with JSON and a plain message in its `detail` field; the server never returns 422 or 500 for bad input.
- NFR-3: Every page appears within 1 second with 500 books stored.
- NFR-4: Adding a book takes no more than 4 actions (title, author, status, button).

## §9 Test & Deployment Plan
**Acceptance tests** (start the server with `python app.py`, open http://localhost:8000, and try each one in the browser):
- [ ] With no data file, "Progress" shows "Set a goal on the Goal page." and "My books" shows "Your log is empty. Add a book to get started."
- [ ] Saving a goal of 24 shows "Goal saved."; saving 0 shows "Goal must be between 1 and 365."
- [ ] Adding "Dune" / Frank Herbert / Reading shows "Book added." and lists it on "My books."
- [ ] Changing Dune to Finished sets today's finished date and "Progress" shows "1 of 24 books (4%)."
- [ ] Changing Dune back to Reading clears its finished date and progress drops to 0.
- [ ] **Pace:** with a goal of 24, compute the pace target by hand for today's date and confirm the message matches.
- [ ] Edit a finished date in the data file to last year: that book no longer counts toward this year.
- [ ] Stop the server with Ctrl+C and start it again: all books and the goal are still there.

**Deployment:**
1. Put `app.py`, the `static/` folder, `requirements.txt` (two lines: `fastapi` and `uvicorn`), and a short README (what it does, how to run it) in a GitHub repository.
2. Each reader clones the repository, runs `pip install -r requirements.txt`, then `python app.py`, and opens http://localhost:8000 on their own laptop, so their log stays private. (It could also be hosted on a web service, but everyone would share one log, and on most free hosts it would reset on restart.)

## §10 Retrospective
*(Filled in by the team after the Week 4 build.)*
- What went well:
- What we'd do differently:
- One thing we'll try next time:
