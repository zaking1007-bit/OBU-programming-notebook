# Product Spec: Intramural Team Sign-Up Sheet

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
- Put the server in `app.py` and the client in `static/index.html`, `static/app.js`, and `static/style.css`. Running `python app.py` starts the server with Uvicorn at http://localhost:8000 and serves the client at `/` (mount the `static` folder with `StaticFiles(directory="static", html=True)` after the API routes). The server saves its data in `intramural_teams.json` in the same folder as `app.py`. Include brief comments.

---

## §1 Product Vision
**Problem statement:** Intramural captains recruit players with paper sign-up sheets on the rec center bulletin board. Players can't see which teams still need people unless they walk over, and captains lose track of who signed.

**Vision:**
FOR students WHO want to play intramural sports, THE Intramural Team Sign-Up Sheet IS A web app THAT lists every team with its open roster spots and lets players sign up from anywhere. UNLIKE a paper sheet on a bulletin board, OUR PRODUCT shows which teams have room right now.

**Out of scope** (the product will NOT):
- Have user accounts or logins
- Schedule games, track scores, or show standings
- Collect fees or waivers
- Send notifications
- Keep data permanently on the hosted copy (that needs a database; see the trade-off in §5)

## §2 Users & Personas
| Persona | Description | Goal | Frustration today | Device / tech comfort |
|---------|-------------|------|-------------------|-----------------------|
| Tyler, 20 | Junior, captain of a flag football team | Fill his roster to 10 before the deadline | Paper sheet gets torn down; can't read handwriting | Phone browser; high |
| Aisha, 18 | Freshman who wants to try volleyball | Find a team that needs players | Doesn't know any captains | Phone browser; high |

## §3 User Stories

**US-1:** As a captain, I want to create a team so that players can find it.
- *Given* I'm on "Create team," *when* I fill in the team name, sport, my name, and max roster and click "Create team," *then* "Team created." appears and the team is listed on "Browse teams" with me as its first player.
- *Given* a team named "Thunder" already exists in Flag Football, *when* I create another "thunder" in Flag Football, *then* "That team name is taken for this sport" appears and nothing is saved.
- *Given* I leave the team name blank, *when* I click "Create team," *then* "Team name is required" appears.

**US-2:** As a player, I want to see all teams with their open spots so that I can pick one with room.
- *Given* teams in Volleyball and Basketball, *when* I open "Browse teams," *then* they are listed by sport (A to Z), then by team name (A to Z), each showing "\<players\> of \<max\>" or "Full."
- *Given* there are no teams, *when* I open "Browse teams," *then* the page shows "No teams yet."

**US-3:** As a player, I want to sign up for a team by entering my name so that the captain knows I'm in.
- *Given* "Thunder" has 6 of 10 players, *when* I choose it on "Sign up," type "Aisha," and click "Sign up," *then* "You're on the team!" appears and it shows 7 of 10.
- *Given* "Aisha" is already on that team, *when* I sign up as "aisha," *then* "You're already on this team" appears and nothing changes.
- *Given* a team is full, *when* I open "Sign up," *then* it is not in the drop-down.

**US-4:** As a captain, I want to see my team's roster so that I know who's playing.
- *Given* "Thunder" has players Tyler, Aisha, Ben, *when* I choose it on "Rosters," *then* the three names are listed in the order they signed up, with Tyler marked "(captain)."

**US-5:** As a player, I want to filter teams by sport so that I see only the sport I care about.
- *Given* 2 Volleyball teams and 1 Basketball team, *when* I choose Volleyball, *then* only the 2 Volleyball teams are listed.

**US-6:** As a captain, I want to remove a player who dropped out so that the spot opens up.

**US-7:** As a captain, I want to see the game schedule and standings.

## §4 Prioritized Backlog / MVP
| Priority | Story IDs |
|----------|-----------|
| **Must (MVP)** | US-1, US-2, US-3, US-4 |
| Should | US-5 |
| Could | US-6 |
| Won't (this time) | US-7 (schedules and scores are out of scope) |

## §5 Architecture & Tech Stack
**Diagram:**
```mermaid
flowchart LR
    subgraph client["Browser (client)"]
        ui["static/index.html<br/>static/app.js<br/>static/style.css<br/><br/>Presentation: screens,<br/>forms, and tables"]
    end
    subgraph server["Server: app.py (FastAPI)"]
        api["API routes<br/>(see the table below)"]
        logic["Business logic:<br/>validation, sorting, sign-up, full check"]
        data[("intramural_teams.json")]
        api --> logic
        logic <-->|"reads / writes"| data
    end
    ui -->|"HTTP request (JSON body)"| api
    api -->|"JSON response"| ui
```

**API** (the contract between client and server; every request and response body is JSON):
| Method | Path | Client sends | Server returns |
|--------|------|--------------|----------------|
| GET | `/api/teams?sport=<sport>` | `sport` is optional | 200 and a list of teams in the §5 order, each with its players |
| GET | `/api/teams/<id>` | nothing | 200 and the team with its players; 404 if there's no such team |
| POST | `/api/teams` | JSON: name, sport, captain, max_roster | 201 and the new team; 400 and an error message on bad input |
| POST | `/api/teams/<id>/players` | JSON: name | 200 and the updated team; 400 if the name is blank, already on the team, or the team is full ("This team is full"); 404 if there's no such team |

**Tech stack:**
- **Server:** Python 3.10 or newer, FastAPI, and Uvicorn (the program that runs a FastAPI app), in one file, `app.py`. Besides those, only Python's standard library (for example `json` and `datetime`). Request bodies are read as plain dictionaries, with no Pydantic models or other classes. A `requirements.txt` file lists `fastapi` and `uvicorn`.
- **Client:** one page, `static/index.html`, with `static/app.js` and `static/style.css`. Plain HTML, CSS, and JavaScript, with no frameworks or outside libraries. The page switches between screens without reloading and gets all data from the API.
- **Data:** one JSON file on the server. Only the server reads or writes it.

**Business rules:**
- **Ordering:** by sport A to Z, then by team name A to Z (ignoring upper/lower case).
- The captain is added as the first player when the team is created.
- A team is **full** when its number of players equals its max roster.
- A player may join more than one team, but only once per team.
- Team names must be unique within a sport. Names are compared ignoring upper/lower case and spaces at either end.
- The server reads the data file when it handles each request and writes it after every change.
- **One change at a time:** every request that changes data holds one shared lock (`threading.Lock`) from reading the file until the new version is written. The server writes to a temporary file first and then renames it over the real one (`os.replace`). Two people clicking at the same moment never overwrite each other's change or get the same id.

**Trade-off:** We chose typed names instead of logins. Sign-up is one step, but anyone could add a name that isn't theirs. Captains check the roster with the rec office anyway, so this is acceptable for the MVP.

**Constraints:** The server runs with `python app.py` on port 8000. It reads and writes `intramural_teams.json` in the same folder, and creates it if it's missing.

## §6 Data Model
The data file holds a JSON list of teams.

**Entity: Team**
| Field | Type | Required? | Allowed values / rules | Example |
|-------|------|-----------|------------------------|---------|
| id | whole number | yes | assigned automatically; 1 more than the highest so far | 2 |
| name | text | yes | 1–30 characters; unique within the sport | "Thunder" |
| sport | choice | yes | Basketball, Flag Football, Soccer, Softball, Ultimate Frisbee, Volleyball | "Flag Football" |
| captain | text | yes | 1–40 characters | "Tyler" |
| max_roster | whole number | yes | 4–20 | 10 |
| players | list of text | yes | starts with the captain; in sign-up order; no duplicates; length never more than max_roster | ["Tyler", "Aisha"] |

## §7 Screens
**Every page:** the title "Intramural Sign-Up" at the top. A navigation bar under the title switches between **Browse teams** (the default), **Create team**, **Sign up**, and **Rosters**.

**Browse teams**
- A "Sport" drop-down: All (the default), then the 6 sports.
- A table with the columns Sport, Team, Captain, Spots ("6 of 10" or "Full"), in the ordering from §5.
- No teams: "No teams yet." None in the chosen sport: "No \<sport\> teams yet."

**Create team**
- A "Team name" box (30 characters at most), a "Sport" drop-down, a "Captain name" box (40 characters at most), and a "Max roster" number box (4–20, starting at 10).
- A "Create team" button. Blank name or captain: "Team name is required" or "Captain name is required." Duplicate: "That team name is taken for this sport." Otherwise save, show "Team created.", and clear the boxes.

**Sign up**
- A drop-down of teams that are not full, each shown as "Sport – Team (6 of 10)," in the ordering from §5.
- A "Your name" box (40 characters at most) and a "Sign up" button. Blank: "Name is required." Already on the team: "You're already on this team." Otherwise add the name and show "You're on the team!"
- No open teams: "No teams have open spots." and no button.

**Rosters**
- A drop-down of all teams. Below it, a numbered list of that team's players in sign-up order, with the captain marked "(captain)."
- No teams: "No teams yet."

Messages appear just below the navigation bar: success in green, problems (including every `detail` message the server returns) in red, empty states in blue.

## §8 Non-Functional Requirements
- NFR-1: On a laptop, teams and players remain after stopping the server (Ctrl+C) and starting it again.
- NFR-2: Nothing a user types or clicks ever shows a Python error or traceback in the browser. Every API error is status 400 or 404 with JSON and a plain message in its `detail` field; the server never returns 422 or 500 for bad input.
- NFR-3: "Browse teams" appears within 1 second with 60 teams stored.
- NFR-4: Works in current Chrome, Safari, and Edge, and is usable at phone width.

## §9 Test & Deployment Plan
**Acceptance tests** (start the server with `python app.py`, open http://localhost:8000, and try each one in the browser):
- [ ] With no data file, "Browse teams" shows "No teams yet."
- [ ] Creating "Thunder" / Flag Football / Tyler / 10 shows "Team created." and lists it with Spots "1 of 10."
- [ ] Creating "thunder" in Flag Football again shows "That team name is taken for this sport." Creating "Thunder" in Soccer works.
- [ ] **Order:** create Volleyball "Aces," Basketball "Zoom," Basketball "Ballers." They list Basketball Ballers, Basketball Zoom, Volleyball Aces.
- [ ] Signing up "Aisha" for Thunder shows "You're on the team!" and Spots becomes "2 of 10." Signing up "aisha" again shows "You're already on this team."
- [ ] Fill a max-4 team: it shows "Full" and disappears from the "Sign up" drop-down.
- [ ] "Rosters" for Thunder shows "1. Tyler (captain)" then "2. Aisha."
- [ ] Stop the server with Ctrl+C and start it again: all teams and players are still there.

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
