# Product Spec: Flashcard Quiz Maker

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
- Put the server in `app.py` and the client in `static/index.html`, `static/app.js`, and `static/style.css`. Running `python app.py` starts the server with Uvicorn at http://localhost:8000 and serves the client at `/` (mount the `static` folder with `StaticFiles(directory="static", html=True)` after the API routes). The server saves its data in `flashcards.json` in the same folder as `app.py`. Include brief comments.

---

## §1 Product Vision
**Problem statement:** Students make paper flashcards for vocabulary and definitions, but the cards get lost, and there's no easy way to see which ones they keep missing.

**Vision:**
FOR students WHO memorize terms for their classes, THE Flashcard Quiz Maker IS A web app THAT lets you build decks of cards and quiz yourself with a score at the end. UNLIKE paper cards, OUR PRODUCT shuffles the deck and keeps score for you.

**Out of scope** (the product will NOT):
- Have user accounts or logins
- Store images or audio on cards
- Share decks with other people
- Use spaced repetition or scheduling
- Keep data permanently on the hosted copy (that needs a database; see §9)

## §2 Users & Personas
| Persona | Description | Goal | Frustration today | Device / tech comfort |
|---------|-------------|------|-------------------|-----------------------|
| Mia, 18 | Freshman in Biology I | Learn 40 cell-biology terms for Friday's quiz | Loses paper cards; can't tell which she keeps missing | Laptop browser; high |
| Jamal, 21 | Junior studying Spanish | Drill vocabulary between classes | Existing apps are full of ads and want a subscription | Phone browser; high |

## §3 User Stories

**US-1:** As a student, I want to create a deck so that I can group cards by subject.
- *Given* I'm on "Decks," *when* I type "Bio Ch. 3" and click "Create deck," *then* "Deck created." appears and it's listed with 0 cards.
- *Given* a deck "Bio Ch. 3" exists, *when* I create "bio ch. 3," *then* "A deck with that name already exists" appears.
- *Given* I leave the name blank, *when* I click "Create deck," *then* "Deck name is required" appears.

**US-2:** As a student, I want to add cards with a front and back to a deck so that I can study them.
- *Given* the deck "Bio Ch. 3," *when* I choose it on "Add cards," type "Mitochondria" on the front and "Makes energy (ATP) for the cell" on the back, and click "Add card," *then* "Card added." appears, the boxes clear, and the deck shows 1 card.
- *Given* I leave the front or back blank, *when* I click "Add card," *then* "Front and back are both required" appears.

**US-3:** As a student, I want to quiz myself on a deck one card at a time so that I can practice recalling answers.
- *Given* a deck with 5 cards, *when* I choose it on "Quiz" and click "Start quiz," *then* the cards are shuffled and the first card's front is shown with "Card 1 of 5" and a "Show answer" button.
- *Given* the front is showing, *when* I click "Show answer," *then* the back is shown with "Got it" and "Missed it" buttons.
- *Given* the back is showing, *when* I click "Got it" or "Missed it," *then* the next card's front is shown.
- *Given* a deck with 0 cards, *when* I choose it on "Quiz," *then* the page shows "This deck has no cards yet." and no Start button.

**US-4:** As a student, I want to see my score at the end of a quiz so that I know how I did.
- *Given* I answered 5 cards and clicked "Got it" on 4, *when* the last card is answered, *then* the page shows "You got 4 of 5 (80%)." and lists the 1 missed card's front and back.
- *Given* the score is showing, *when* I click "Quiz again," *then* a new shuffled quiz on the same deck starts at card 1.

**US-5:** As a student, I want to quiz myself on only the cards I missed so that I focus on my weak spots.
- *Given* I missed 2 cards, *when* I click "Retry missed cards" on the score screen, *then* a new quiz starts with just those 2 cards.

**US-6:** As a student, I want to delete a card I made a mistake on.

**US-7:** As a student, I want to share a deck with my study group.

## §4 Prioritized Backlog / MVP
| Priority | Story IDs |
|----------|-----------|
| **Must (MVP)** | US-1, US-2, US-3, US-4 |
| Should | US-5 |
| Could | US-6 |
| Won't (this time) | US-7 (sharing requires accounts, which are out of scope) |

## §5 Architecture & Tech Stack
**Diagram:**
```mermaid
flowchart LR
    subgraph client["Browser (client)"]
        ui["static/index.html<br/>static/app.js<br/>static/style.css<br/><br/>Presentation: screens,<br/>forms, and tables"]
    end
    subgraph server["Server: app.py (FastAPI)"]
        api["API routes<br/>(see the table below)"]
        logic["Business logic:<br/>validation, deck and card storage"]
        data[("flashcards.json")]
        api --> logic
        logic <-->|"reads / writes"| data
    end
    ui -->|"HTTP request (JSON body)"| api
    api -->|"JSON response"| ui
```

**API** (the contract between client and server; every request and response body is JSON):
| Method | Path | Client sends | Server returns |
|--------|------|--------------|----------------|
| GET | `/api/decks` | nothing | 200 and a list of decks (A to Z), each with its card count |
| POST | `/api/decks` | JSON: name | 201 and the new deck; 400 and an error message on bad input |
| GET | `/api/decks/<id>/cards` | nothing | 200 and the deck's cards in the order added; 404 if there's no such deck |
| POST | `/api/decks/<id>/cards` | JSON: front, back | 201 and the new card; 400 on bad input; 404 if there's no such deck |

The quiz itself (shuffling, showing cards, keeping score) runs entirely in the client. It only calls `GET /api/decks/<id>/cards` when a quiz starts.

**Tech stack:**
- **Server:** Python 3.10 or newer, FastAPI, and Uvicorn (the program that runs a FastAPI app), in one file, `app.py`. Besides those, only Python's standard library (for example `json` and `datetime`). Request bodies are read as plain dictionaries, with no Pydantic models or other classes. A `requirements.txt` file lists `fastapi` and `uvicorn`.
- **Client:** one page, `static/index.html`, with `static/app.js` and `static/style.css`. Plain HTML, CSS, and JavaScript, with no frameworks or outside libraries. The page switches between screens without reloading and gets all data from the API.
- **Data:** one JSON file on the server. Only the server reads or writes it.

**Business rules:**
- Deck names are unique, compared ignoring upper/lower case and spaces at either end.
- Starting a quiz: the client gets the deck's cards from `GET /api/decks/<id>/cards` and shuffles them into a random order in JavaScript.
- **Quiz state** (the shuffled card order, the current position, whether the answer is showing, and which cards were got/missed) is kept in JavaScript variables in the browser, not on the server. Leaving the Quiz screen or choosing another deck ends the quiz.
- **Score** = number of "Got it" ÷ number of cards × 100, rounded to the nearest whole number.
- The server reads the data file when it handles each request and writes it after every change.
- **One change at a time:** every request that changes data holds one shared lock (`threading.Lock`) from reading the file until the new version is written. The server writes to a temporary file first and then renames it over the real one (`os.replace`). Two people clicking at the same moment never overwrite each other's change or get the same id.

**Trade-off:** We chose to run the quiz entirely in the client instead of saving progress on the server. Each click is instant and the API stays small, but if you refresh the page in the middle of a quiz you start over.

**Constraints:** The server runs with `python app.py` on port 8000. It reads and writes `flashcards.json` in the same folder, and creates it if it's missing.

## §6 Data Model
The data file holds one JSON object with two lists: `decks` and `cards`.

**Entity: Deck**
| Field | Type | Required? | Allowed values / rules | Example |
|-------|------|-----------|------------------------|---------|
| id | whole number | yes | assigned automatically; 1 more than the highest so far | 2 |
| name | text | yes | 1–40 characters; unique | "Bio Ch. 3" |

**Entity: Card**
| Field | Type | Required? | Allowed values / rules | Example |
|-------|------|-----------|------------------------|---------|
| id | whole number | yes | assigned automatically; 1 more than the highest so far | 17 |
| deck_id | whole number | yes | the id of an existing deck | 2 |
| front | text | yes | 1–200 characters | "Mitochondria" |
| back | text | yes | 1–300 characters | "Makes energy (ATP) for the cell" |

**Quiz state** (in the client's JavaScript only, never sent to the server): deck id, list of card ids in shuffled order, current position, answer showing (true/false), list of missed card ids, count of "Got it."

## §7 Screens
**Every page:** the title "Flashcard Quiz Maker" at the top. A navigation bar under the title switches between **Quiz** (the default), **Decks**, and **Add cards**.

**Decks**
- A "Deck name" box (40 characters at most) and a "Create deck" button. Bad input: "Deck name is required" or "A deck with that name already exists." Success: "Deck created."
- A table of decks (A to Z) with the columns Deck and Cards (count).
- No decks: "No decks yet. Create one above."

**Add cards**
- A "Deck" drop-down, a "Front" box (200 characters at most), a "Back" box (300 characters at most), and an "Add card" button. Blank side: "Front and back are both required." Success: "Card added." and both boxes clear; the deck drop-down keeps its choice.
- Below, a table of the chosen deck's cards (Front, Back) in the order added.
- No decks: "Create a deck first." and no form.

**Quiz**
- A "Deck" drop-down and a "Start quiz" button. Empty deck: "This deck has no cards yet." and no button.
- During the quiz: "Card \<n\> of \<total\>," the front in large text, and a "Show answer" button. After it's clicked, the back appears with "Got it" and "Missed it" buttons.
- Score screen: "You got \<x\> of \<total\> (\<percent\>%)." A list of missed cards (front – back), or "Perfect score!" if none. A "Quiz again" button (and a "Retry missed cards" button, Should).

Messages appear just below the navigation bar: success in green, problems (including every `detail` message the server returns) in red, empty states in blue.

## §8 Non-Functional Requirements
- NFR-1: On a laptop, decks and cards remain after stopping the server (Ctrl+C) and starting it again.
- NFR-2: Nothing a user types or clicks ever shows a Python error or traceback in the browser. Every API error is status 400 or 404 with JSON and a plain message in its `detail` field; the server never returns 422 or 500 for bad input.
- NFR-3: Each quiz click (Show answer, Got it, Missed it) updates the page within half a second.
- NFR-4: A quiz is usable at phone width in current Chrome and Safari.

## §9 Test & Deployment Plan
**Acceptance tests** (start the server with `python app.py`, open http://localhost:8000, and try each one in the browser):
- [ ] With no data file, "Decks" shows "No decks yet. Create one above."
- [ ] Creating "Bio Ch. 3" shows "Deck created."; creating "bio ch. 3" shows "A deck with that name already exists."
- [ ] Adding 5 cards to Bio Ch. 3 shows "Card added." each time and the deck shows 5 cards.
- [ ] A blank back shows "Front and back are both required."
- [ ] Starting a quiz shows "Card 1 of 5" and a front; "Show answer" reveals the back.
- [ ] **Shuffle, every card once:** in a 5-card quiz, write down each front shown. All 5 cards appear exactly once, and the counter ends at "Card 5 of 5."
- [ ] **Shuffle, order changes:** make a 20-card deck and start two quizzes. The two card orders are different. (A fair shuffle of 20 cards repeats the same order with almost no chance, so this won't fail by luck.)
- [ ] Clicking "Got it" 4 times and "Missed it" once ends with "You got 4 of 5 (80%)." and lists the missed card.
- [ ] A deck with no cards shows "This deck has no cards yet." and no Start button.
- [ ] Stop the server with Ctrl+C and start it again: all decks and cards are still there.

**Deployment:**
1. Put `app.py`, the `static/` folder, `requirements.txt` (two lines: `fastapi` and `uvicorn`), and a short README (what it does, how to run it) in a GitHub repository.
2. Connect the repository to a hosting service that runs Python web apps (for example Render's free web service), with the start command `uvicorn app:app --host 0.0.0.0 --port $PORT`. Set the host's `TZ` environment variable to `America/Chicago` so "today" and "now" match campus time. The host gives the app a public web address.
3. Every push to the repository redeploys the app automatically (continuous deployment).

Known limit: on the hosted copy, the data file starts over when the app restarts, and every visitor shares the same decks.

## §10 Retrospective
*(Filled in by the team after the Week 4 build.)*
- What went well:
- What we'd do differently:
- One thing we'll try next time:
