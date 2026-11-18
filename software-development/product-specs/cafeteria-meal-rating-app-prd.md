# Product Spec: Cafeteria Meal Rating App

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
- Put the server in `app.py` and the client in `static/index.html`, `static/app.js`, and `static/style.css`. Running `python app.py` starts the server with Uvicorn at http://localhost:8000 and serves the client at `/` (mount the `static` folder with `StaticFiles(directory="static", html=True)` after the API routes). The server saves its data in `meal_ratings.json` in the same folder as `app.py`. Include brief comments.

---

## §1 Product Vision
**Problem statement:** Students walk into the cafeteria not knowing which station is good today, and dining staff only hear complaints, never which dishes students actually like.

**Vision:**
FOR students and dining staff WHO want to know which cafeteria meals are good, THE Cafeteria Meal Rating App IS A web app THAT shows today's meals with their average star rating. UNLIKE word of mouth in the line, OUR PRODUCT collects ratings from everyone who ate.

**Out of scope** (the product will NOT):
- Have user accounts or logins
- Show nutrition or allergen information
- Store photos
- Take food orders or payments
- Prevent one person from rating the same meal more than once (see the trade-off in §5)
- Keep data permanently on the hosted copy (that needs a database)

## §2 Users & Personas
| Persona | Description | Goal | Frustration today | Device / tech comfort |
|---------|-------------|------|-------------------|-----------------------|
| Diego, 19 | Sophomore on the full meal plan | Pick the best station before the line gets long | Walks the whole cafeteria every meal to decide | Phone browser; high |
| Linda, 46 | Dining services manager | Learn which dishes to make again | Only gets feedback from the comment box, which is mostly empty | Laptop browser; medium |

## §3 User Stories

**US-1:** As dining staff, I want to add a meal to today's menu so that students can rate it.
- *Given* I'm on "Add meal," *when* I type "Chicken alfredo," choose the Pasta station, and click "Add meal," *then* "Meal added." appears and it's listed on "Today's meals" for today's date.
- *Given* "Chicken alfredo" at Pasta is already on today's menu, *when* I add it again, *then* "That meal is already on today's menu" appears.
- *Given* I leave the meal name blank, *when* I click "Add meal," *then* "Meal name is required" appears.

**US-2:** As a student, I want to rate a meal from 1 to 5 stars so that others know how it was.
- *Given* "Chicken alfredo" is on today's menu, *when* I choose it on "Rate a meal," pick 4 stars, and click "Submit rating," *then* "Thanks for rating!" appears.
- *Given* I type a comment longer than 200 characters, *when* I click "Submit rating," *then* "Comment must be 200 characters or fewer" appears and nothing is saved.

**US-3:** As a student, I want to see today's meals with their average rating, best first, so that I can pick quickly.
- *Given* today's meals have averages 3.5, 4.7, and no ratings, *when* I open "Today's meals," *then* they list 4.7, 3.5, then the unrated meal showing "No ratings yet."
- *Given* a meal has ratings 5, 4, and 4, *when* I open "Today's meals," *then* it shows "4.3 ★ (3 ratings)."
- *Given* no meals have been added today, *when* I open "Today's meals," *then* the page shows "No meals on today's menu yet."

**US-4:** As a student, I want to read the comments on a meal so that I know *why* people liked it or not.
- *Given* "Chicken alfredo" has 2 ratings with comments, *when* I choose it on "Meal details," *then* both comments are listed, newest first, each with its star count.
- *Given* a meal has no comments, *when* I choose it, *then* the page shows "No comments yet."

**US-5:** As dining staff, I want to see the top 5 meals of the past 7 days so that I know what to serve again.
- *Given* meals rated over the past week, *when* I open "Top meals," *then* the 5 highest averages are listed, best first, with at least 3 ratings required to appear.

**US-6:** As a student, I want to filter today's meals by station.

**US-7:** As dining staff, I want to see nutrition facts for each meal.

## §4 Prioritized Backlog / MVP
| Priority | Story IDs |
|----------|-----------|
| **Must (MVP)** | US-1, US-2, US-3, US-4 |
| Should | US-5 |
| Could | US-6 |
| Won't (this time) | US-7 (nutrition info is out of scope) |

## §5 Architecture & Tech Stack
**Diagram:**
```mermaid
flowchart LR
    subgraph client["Browser (client)"]
        ui["static/index.html<br/>static/app.js<br/>static/style.css<br/><br/>Presentation: screens,<br/>forms, and tables"]
    end
    subgraph server["Server: app.py (FastAPI)"]
        api["API routes<br/>(see the table below)"]
        logic["Business logic:<br/>validation, averages, ordering"]
        data[("meal_ratings.json")]
        api --> logic
        logic <-->|"reads / writes"| data
    end
    ui -->|"HTTP request (JSON body)"| api
    api -->|"JSON response"| ui
```

**API** (the contract between client and server; every request and response body is JSON):
| Method | Path | Client sends | Server returns |
|--------|------|--------------|----------------|
| GET | `/api/meals/today` | nothing | 200 and today's meals in the §5 order, each with `average` (one decimal, or null) and `count` |
| POST | `/api/meals` | JSON: name, station | 201 and the new meal; 400 and an error message on bad input |
| POST | `/api/meals/<id>/ratings` | JSON: stars, comment | 201 and the new rating; 400 on bad input or if the meal isn't on today's menu; 404 if there's no such meal |
| GET | `/api/meals/<id>/ratings` | nothing | 200 and the meal's ratings, newest first; 404 if there's no such meal |
| GET | `/api/meals/top` | nothing | 200 and the top 5 meals of the past 7 days (Should, US-5) |

**Tech stack:**
- **Server:** Python 3.10 or newer, FastAPI, and Uvicorn (the program that runs a FastAPI app), in one file, `app.py`. Besides those, only Python's standard library (for example `json` and `datetime`). Request bodies are read as plain dictionaries, with no Pydantic models or other classes. A `requirements.txt` file lists `fastapi` and `uvicorn`.
- **Client:** one page, `static/index.html`, with `static/app.js` and `static/style.css`. Plain HTML, CSS, and JavaScript, with no frameworks or outside libraries. The page switches between screens without reloading and gets all data from the API.
- **Data:** one JSON file on the server. Only the server reads or writes it.

**Business rules:**
- A meal belongs to one date (the day it was added). "Today's meals" shows only meals whose date is today.
- Ratings can only be given to today's meals.
- **Newest first** for ratings means highest rating id first.
- **Average** = the sum of the stars divided by the number of ratings, shown with one decimal place.
- **Ordering on "Today's meals":** highest average first; meals with no ratings last. On a tie, the meal added first comes first.
- The same meal name and station can't be added twice on the same day (compared ignoring upper/lower case and spaces at either end).
- **Anyone can add a meal** (there are no logins). "Dining staff" in §3 describes who we expect to use the Add meal screen, not a permission the app checks. We accept this risk for the MVP; a real version would need staff accounts.
- Comments are optional. A rating time and id are saved with each rating.
- The server reads the data file when it handles each request and writes it after every change.
- **One change at a time:** every request that changes data holds one shared lock (`threading.Lock`) from reading the file until the new version is written. The server writes to a temporary file first and then renames it over the real one (`os.replace`). Two people clicking at the same moment never overwrite each other's change or get the same id.

**Trade-off:** We chose not to have logins, so one person could rate the same meal many times. That keeps rating fast (no sign-in in the lunch line), but averages could be gamed. A real version would need accounts or a limit per device.

**Constraints:** The server runs with `python app.py` on port 8000. It reads and writes `meal_ratings.json` in the same folder, and creates it if it's missing.

## §6 Data Model
The data file holds one JSON object with two lists: `meals` and `ratings`.

**Entity: Meal**
| Field | Type | Required? | Allowed values / rules | Example |
|-------|------|-----------|------------------------|---------|
| id | whole number | yes | assigned automatically; 1 more than the highest so far | 12 |
| name | text | yes | 1–50 characters | "Chicken alfredo" |
| station | choice | yes | Grill, Pasta, Pizza, Salad Bar, Home Style, Vegetarian, Dessert | "Pasta" |
| date | text date | yes | YYYY-MM-DD; set to today when added | "2026-11-17" |

**Entity: Rating**
| Field | Type | Required? | Allowed values / rules | Example |
|-------|------|-----------|------------------------|---------|
| id | whole number | yes | assigned automatically; 1 more than the highest rating id so far (a higher id means added more recently) | 31 |
| meal_id | whole number | yes | the id of an existing meal | 12 |
| stars | whole number | yes | 1–5 | 4 |
| comment | text | no | 0–200 characters; empty string if none | "A little salty but good" |
| created_at | text date-time | yes | YYYY-MM-DD HH:MM; set automatically | "2026-11-17 12:25" |

## §7 Screens
**Every page:** the title "Cafeteria Meal Ratings" at the top. A navigation bar under the title switches between **Today's meals** (the default), **Rate a meal**, **Meal details**, and **Add meal**.

**Today's meals**
- A table with the columns Meal, Station, Rating ("4.3 ★ (3 ratings)" or "No ratings yet"), in the ordering from §5.
- No meals today: "No meals on today's menu yet."

**Rate a meal**
- A drop-down of today's meals, shown as "Meal – Station."
- A "Stars" choice from 1 to 5 (starting at 5), an optional "Comment" box (200 characters at most), and a "Submit rating" button.
- Success: "Thanks for rating!" and the comment box clears. Too-long comment: "Comment must be 200 characters or fewer."
- No meals today: "No meals to rate yet." and no button.

**Meal details**
- A drop-down of today's meals. Shows the meal's average and count, then each rating that has a comment, newest first, as "★★★★☆ – comment."
- No comments: "No comments yet."

**Add meal** (for dining staff)
- A "Meal name" box (50 characters at most), a "Station" drop-down, and an "Add meal" button.
- Blank name: "Meal name is required." Duplicate: "That meal is already on today's menu." Otherwise save and show "Meal added."

Messages appear just below the navigation bar: success in green, problems (including every `detail` message the server returns) in red, empty states in blue.

## §8 Non-Functional Requirements
- NFR-1: On a laptop, meals and ratings remain after stopping the server (Ctrl+C) and starting it again.
- NFR-2: Nothing a user types or clicks ever shows a Python error or traceback in the browser. Every API error is status 400 or 404 with JSON and a plain message in its `detail` field; the server never returns 422 or 500 for bad input.
- NFR-3: Rating a meal takes no more than 3 clicks after opening the "Rate a meal" page.
- NFR-4: "Today's meals" appears within 1 second with 2,000 ratings stored.

## §9 Test & Deployment Plan
**Acceptance tests** (start the server with `python app.py`, open http://localhost:8000, and try each one in the browser):
- [ ] With no data file, "Today's meals" shows "No meals on today's menu yet."
- [ ] Adding "Chicken alfredo" / Pasta shows "Meal added." and it appears with "No ratings yet."
- [ ] Adding "chicken alfredo" / Pasta again shows "That meal is already on today's menu."
- [ ] Rating it 5, 4, and 4 shows "4.3 ★ (3 ratings)."
- [ ] **Order:** add a second meal and rate it 5. It is listed above Chicken alfredo; an unrated third meal is listed last.
- [ ] A 201-character comment shows "Comment must be 200 characters or fewer" and nothing is saved.
- [ ] "Meal details" for Chicken alfredo shows comments newest first; a meal with no comments shows "No comments yet."
- [ ] Edit a meal's date in the data file to yesterday: it no longer appears on "Today's meals."
- [ ] Stop the server with Ctrl+C and start it again: all meals and ratings are still there.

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
