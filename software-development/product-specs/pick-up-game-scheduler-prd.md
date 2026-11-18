# Product Spec: Pick-Up Game Scheduler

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
- Put the server in `app.py` and the client in `static/index.html`, `static/app.js`, and `static/style.css`. Running `python app.py` starts the server with Uvicorn at http://localhost:8000 and serves the client at `/` (mount the `static` folder with `StaticFiles(directory="static", html=True)` after the API routes). The server saves its data in `pickup_games.json` in the same folder as `app.py`. Include brief comments.

---

## §1 Product Vision
**Problem statement:** Students who want a pick-up basketball or soccer game show up at the court and find only two other people. There's no way to know ahead of time whether enough players are coming.

**Vision:**
FOR students WHO want to play casual pick-up games, THE Pick-Up Game Scheduler IS A web app THAT lists upcoming games and shows when a game has enough players to be "on." UNLIKE showing up and hoping, OUR PRODUCT tells you before you walk over whether the game will happen.

**Out of scope** (the product will NOT):
- Have user accounts or logins
- Reserve courts or fields
- Pick teams or keep score
- Send notifications or check the weather
- Show maps
- Keep data permanently on the hosted copy (that needs a database; see the trade-off in §5)

## §2 Users & Personas
| Persona | Description | Goal | Frustration today | Device / tech comfort |
|---------|-------------|------|-------------------|-----------------------|
| Kevin, 19 | Sophomore who plays basketball most evenings | Get a full 5-on-5 game going | Half the time not enough people show up | Phone browser; high |
| Sofia, 20 | Junior, new to campus soccer | Join a casual game without knowing anyone | Doesn't know when or where games happen | Phone browser; high |

## §3 User Stories

**US-1:** As a player, I want to post a pick-up game so that others can join.
- *Given* I'm on "Post a game," *when* I choose a sport, date, start time, location, my name, minimum players, and maximum players and click "Post game," *then* "Game posted." appears and the game is listed on "Upcoming games" with me as its first player.
- *Given* minimum players is greater than maximum players, *when* I click "Post game," *then* "Minimum can't be more than maximum" appears and nothing is saved.
- *Given* a date and time already past, *when* I click "Post game," *then* "Game time must be in the future" appears.

**US-2:** As a player, I want to see upcoming games in time order so that I can find one soon.
- *Given* games the day after tomorrow at 17:00, tomorrow at 18:00, and the day after tomorrow at 12:00, *when* I open "Upcoming games," *then* they list tomorrow 18:00, day after tomorrow 12:00, day after tomorrow 17:00.
- *Given* a game whose date and start time have passed, *when* I open "Upcoming games," *then* it is not listed.
- *Given* there are no upcoming games, *when* I open "Upcoming games," *then* the page shows "No upcoming games. Post one!"

**US-3:** As a player, I want to join a game by entering my name so that the organizer knows I'm coming.
- *Given* a game with 6 of 10 players, *when* I choose it on "Join a game," type "Sofia," and click "Join," *then* "You're in!" appears and it shows 7 of 10.
- *Given* "Sofia" is already in that game, *when* I join as "sofia," *then* "You're already in this game" appears.
- *Given* a game has 10 of 10 players, *when* I open "Join a game," *then* it is not in the drop-down.

**US-4:** As a player, I want each game to show whether it's "On" so that I know if it's worth going.
- *Given* a game with minimum 8 and 7 players, *when* I open "Upcoming games," *then* its Status shows "Needs 1 more."
- *Given* that game gets an 8th player, *when* I open "Upcoming games," *then* its Status shows "Game on!"
- *Given* the game reaches its maximum, *then* its Status shows "Full."

**US-5:** As a player, I want to filter games by sport so that I see only the sport I play.
- *Given* 2 Basketball games and 1 Soccer game, *when* I choose Soccer, *then* only the Soccer game is listed.

**US-6:** As a player, I want to leave a game if my plans change.

**US-7:** As a player, I want a text when a game I joined reaches its minimum.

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
        logic["Business logic:<br/>validation, ordering, joining, status"]
        data[("pickup_games.json")]
        api --> logic
        logic <-->|"reads / writes"| data
    end
    ui -->|"HTTP request (JSON body)"| api
    api -->|"JSON response"| ui
```

**API** (the contract between client and server; every request and response body is JSON):
| Method | Path | Client sends | Server returns |
|--------|------|--------------|----------------|
| GET | `/api/games?sport=<sport>` | `sport` is optional | 200 and a list of upcoming games in the §5 order, each with its players and `status` |
| POST | `/api/games` | JSON: sport, date, start_time, location, organizer, min_players, max_players | 201 and the new game; 400 and an error message on bad input |
| POST | `/api/games/<id>/players` | JSON: name | 200 and the updated game; 400 if the name is blank, already in the game, the game is full ("This game is full"), or the game has already started ("This game has already started"); 404 if there's no such game |

**Tech stack:**
- **Server:** Python 3.10 or newer, FastAPI, and Uvicorn (the program that runs a FastAPI app), in one file, `app.py`. Besides those, only Python's standard library (for example `json` and `datetime`). Request bodies are read as plain dictionaries, with no Pydantic models or other classes. A `requirements.txt` file lists `fastapi` and `uvicorn`.
- **Client:** one page, `static/index.html`, with `static/app.js` and `static/style.css`. Plain HTML, CSS, and JavaScript, with no frameworks or outside libraries. The page switches between screens without reloading and gets all data from the API.
- **Data:** one JSON file on the server. Only the server reads or writes it.

**Business rules:**
- **Upcoming** means the game's date and start time are later than right now. Games that have started stay in the data file but are never shown and can't be joined (joining one returns 400 "This game has already started").
- **Ordering:** by date, then start time, earliest first. On a tie, the game posted first comes first.
- The organizer is added as the first player when the game is posted.
- **Status:** if players = maximum, "Full"; else if players ≥ minimum, "Game on!"; otherwise "Needs \<minimum − players\> more."
- Names are compared ignoring upper/lower case and spaces at either end.
- The server reads the data file when it handles each request and writes it after every change.
- **One change at a time:** every request that changes data holds one shared lock (`threading.Lock`) from reading the file until the new version is written. The server writes to a temporary file first and then renames it over the real one (`os.replace`). Two people clicking at the same moment never overwrite each other's change or get the same id.

**Trade-off:** We chose to show "Game on!" based only on how many names are listed. It's simple, but people who sign up don't always show up. A real version might add a "still coming?" check an hour before.

**Constraints:** The server runs with `python app.py` on port 8000. It reads and writes `pickup_games.json` in the same folder, and creates it if it's missing.

## §6 Data Model
The data file holds a JSON list of games.

**Entity: Game**
| Field | Type | Required? | Allowed values / rules | Example |
|-------|------|-----------|------------------------|---------|
| id | whole number | yes | assigned automatically; 1 more than the highest so far | 6 |
| sport | choice | yes | Basketball, Soccer, Volleyball, Ultimate Frisbee, Spikeball, Other | "Basketball" |
| date | text date | yes | YYYY-MM-DD | "2026-11-20" |
| start_time | text time | yes | HH:MM, 24-hour; date + time must be in the future when posted | "17:00" |
| location | text | yes | 1–60 characters | "Rec center court 2" |
| organizer | text | yes | 1–40 characters | "Kevin" |
| min_players | whole number | yes | 2–30; not more than max_players | 8 |
| max_players | whole number | yes | 2–30 | 10 |
| players | list of text | yes | starts with the organizer; no duplicates; length never more than max_players | ["Kevin", "Sofia"] |

## §7 Screens
**Every page:** the title "Pick-Up Games" at the top. A navigation bar under the title switches between **Upcoming games** (the default), **Post a game**, and **Join a game**.

**Upcoming games**
- A "Sport" drop-down: All (the default), then the sports.
- A table with the columns Date, Time (shown as "5:00 PM"), Sport, Location, Players ("7 of 10"), Status, in the ordering from §5. Each row has a "Show players" button that opens a list of that game's player names below the row (click again to close it).
- None upcoming: "No upcoming games. Post one!" None for the chosen sport: "No upcoming \<sport\> games."

**Post a game**
- A "Sport" drop-down, a "Date" picker starting on today, a "Start time" time picker, a "Location" box (60 characters at most), a "Your name" box (40 characters at most), and "Minimum players" and "Maximum players" number boxes (2–30; starting at 6 and 10).
- A "Post game" button. Blank location or name: "Location is required" or "Name is required." Past time: "Game time must be in the future." Min > max: "Minimum can't be more than maximum." Otherwise save, show "Game posted.", and clear the boxes.

**Join a game**
- A drop-down of upcoming games that are not full, shown as "Date Time – Sport – Location (7 of 10)."
- A "Your name" box and a "Join" button. Blank: "Name is required." Already in: "You're already in this game." Otherwise add the name and show "You're in!"
- None: "No open games to join." and no button.

Messages appear just below the navigation bar: success in green, problems (including every `detail` message the server returns) in red, empty states in blue.

## §8 Non-Functional Requirements
- NFR-1: On a laptop, games and players remain after stopping the server (Ctrl+C) and starting it again.
- NFR-2: Nothing a user types or clicks ever shows a Python error or traceback in the browser. Every API error is status 400 or 404 with JSON and a plain message in its `detail` field; the server never returns 422 or 500 for bad input.
- NFR-3: Joining a game takes no more than 3 actions (choose game, type name, click Join).
- NFR-4: Usable at phone width in current Chrome and Safari, since players check from the court.

## §9 Test & Deployment Plan
**Acceptance tests** (start the server with `python app.py`, open http://localhost:8000, and try each one in the browser):
- [ ] With no data file, "Upcoming games" shows "No upcoming games. Post one!"
- [ ] Posting Basketball / tomorrow / 17:00 / Rec center court 2 / Kevin / min 8 / max 10 shows "Game posted." and lists it with "1 of 10" and "Needs 7 more."
- [ ] Min 10, max 8 shows "Minimum can't be more than maximum."
- [ ] **Order:** post games the day after tomorrow at 17:00, tomorrow at 18:00, and the day after tomorrow at 12:00. They list tomorrow 18:00, then day after tomorrow 12:00, then 17:00.
- [ ] Joining as "Sofia" shows "You're in!"; joining again as "sofia" shows "You're already in this game."
- [ ] **Status:** add players until the game has 8: Status changes to "Game on!" At 10 it shows "Full" and leaves the Join drop-down.
- [ ] Edit a game's date in the data file to yesterday: it no longer appears.
- [ ] Edit a game to today's date with a start time one hour ago: it no longer appears and isn't in the "Join a game" drop-down.
- [ ] Stop the server with Ctrl+C and start it again: all games and players are still there.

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
