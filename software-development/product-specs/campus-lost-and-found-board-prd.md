# Product Spec: Campus Lost & Found Board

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
- Put the server in `app.py` and the client in `static/index.html`, `static/app.js`, and `static/style.css`. Running `python app.py` starts the server with Uvicorn at http://localhost:8000 and serves the client at `/` (mount the `static` folder with `StaticFiles(directory="static", html=True)` after the API routes). The server saves its data in `lost_found_posts.json` in the same folder as `app.py`. Include brief comments.

---

## §1 Product Vision
**Problem statement:** Students who lose something post in group chats that most people never see, and students who find something have no obvious place to say so. Lost items and found items rarely meet.

**Vision:**
FOR students on campus WHO lose or find personal items, THE Campus Lost & Found Board IS A shared web board THAT lists both "lost" and "found" posts in one place, newest first. UNLIKE scattered group-chat messages, OUR PRODUCT keeps every open post visible until it is resolved.

**Out of scope** (the product will NOT):
- Have user accounts or logins
- Send emails, texts, or notifications
- Store photos
- Match lost posts to found posts automatically
- Keep data permanently on the hosted copy (that needs a database; see the trade-off in §5)

## §2 Users & Personas
| Persona | Description | Goal | Frustration today | Device / tech comfort |
|---------|-------------|------|-------------------|-----------------------|
| Jordan, 18 | Freshman business major | Get back a lost student ID before the weekend | Posted in three group chats and heard nothing | Phone browser; high |
| Priya, 21 | Senior RA in a residence hall | Return a jacket left in the lounge | Doesn't know who to tell or where to post it | Laptop browser; medium |

## §3 User Stories

**US-1:** As a student, I want to post a lost or found item so that others know about it.
- *Given* I'm on the "New post" page, *when* I choose a post type, fill in the title, category, location, date, and contact, and click "Post," *then* "Post saved." appears and the post shows up on "Browse posts."
- *Given* I leave the title blank, *when* I click "Post," *then* "Title is required" appears and nothing is saved.
- *Given* I leave the contact blank, *when* I click "Post," *then* "Contact is required" appears and nothing is saved.

**US-2:** As a student, I want to see all open posts, newest first, so that I can check recent ones quickly.
- *Given* open posts dated 2026-10-20, 2026-10-18, and 2026-10-22, *when* I open "Browse posts," *then* they are listed in the order 2026-10-22, 2026-10-20, 2026-10-18.
- *Given* there are no posts, *when* I open "Browse posts," *then* the page shows "No posts yet."

**US-3:** As a student, I want to show only Lost posts or only Found posts so that I see what matters to me.
- *Given* 2 Lost posts and 1 Found post, *when* I choose "Found" in the Type box, *then* only the 1 Found post is listed.
- *Given* there are no Found posts, *when* I choose "Found," *then* the page shows "No Found posts."

**US-4:** As the person who made a post, I want to mark it resolved so that people stop contacting me.
- *Given* an open post "Black North Face jacket," *when* I pick it on the "Mark resolved" page and click "Mark resolved," *then* "Marked resolved." appears and the post no longer appears on "Browse posts."
- *Given* there are no open posts, *when* I open "Mark resolved," *then* the page shows "No open posts." and no button.

**US-5:** As a student, I want to filter by category so that I can narrow a long list.
- *Given* 3 open posts and 1 is in "Keys," *when* I choose Keys in the Category box, *then* only that post is listed.

**US-6:** As a student, I want to search posts by keyword so that I can find an item even if I'm unsure of its category.

**US-7:** As a student, I want to be texted when someone posts a found item that matches my lost post.

## §4 Prioritized Backlog / MVP
| Priority | Story IDs |
|----------|-----------|
| **Must (MVP)** | US-1, US-2, US-3, US-4 |
| Should | US-5 |
| Could | US-6 |
| Won't (this time) | US-7 (requires accounts and text messaging, which are out of scope) |

## §5 Architecture & Tech Stack
**Diagram:**
```mermaid
flowchart LR
    subgraph client["Browser (client)"]
        ui["static/index.html<br/>static/app.js<br/>static/style.css<br/><br/>Presentation: screens,<br/>forms, and tables"]
    end
    subgraph server["Server: app.py (FastAPI)"]
        api["API routes<br/>(see the table below)"]
        logic["Business logic:<br/>validation, ordering, type filter, resolving"]
        data[("lost_found_posts.json")]
        api --> logic
        logic <-->|"reads / writes"| data
    end
    ui -->|"HTTP request (JSON body)"| api
    api -->|"JSON response"| ui
```

**API** (the contract between client and server; every request and response body is JSON):
| Method | Path | Client sends | Server returns |
|--------|------|--------------|----------------|
| GET | `/api/posts?type=<Lost or Found>` | `type` is optional | 200 and a list of open posts in the §5 order |
| POST | `/api/posts` | JSON: post_type, title, category, location, date, contact | 201 and the new post; 400 and an error message on bad input |
| POST | `/api/posts/<id>/resolve` | nothing | 200 and the updated post; 404 if there's no such post |

**Tech stack:**
- **Server:** Python 3.10 or newer, FastAPI, and Uvicorn (the program that runs a FastAPI app), in one file, `app.py`. Besides those, only Python's standard library (for example `json` and `datetime`). Request bodies are read as plain dictionaries, with no Pydantic models or other classes. A `requirements.txt` file lists `fastapi` and `uvicorn`.
- **Client:** one page, `static/index.html`, with `static/app.js` and `static/style.css`. Plain HTML, CSS, and JavaScript, with no frameworks or outside libraries. The page switches between screens without reloading and gets all data from the API.
- **Data:** one JSON file on the server. Only the server reads or writes it.

**Business rules:**
- **Ordering:** newest date first. If two posts have the same date, the one added more recently comes first.
- Post type, title, category, location, date, and contact are required.
- The date defaults to today and cannot be in the future.
- Resolved posts are kept in the data file but never shown on "Browse posts." Resolving cannot be undone in the MVP.
- Anyone can resolve any post (there are no logins). We accept this risk for the MVP.
- **Contact info is public:** anyone who opens the app can read it. The New post screen tells posters to use their campus email, not a phone number or home address.
- The server reads the data file when it handles each request and writes it after every change.
- **One change at a time:** every request that changes data holds one shared lock (`threading.Lock`) from reading the file until the new version is written. The server writes to a temporary file first and then renames it over the real one (`os.replace`). Two people clicking at the same moment never overwrite each other's change or get the same id.

**Trade-off:** We chose to let anyone resolve any post instead of adding logins. It keeps the app simple, but a prankster could hide someone else's post. A real version would need accounts or a secret code per post.

**Constraints:** The server runs with `python app.py` on port 8000. It reads and writes `lost_found_posts.json` in the same folder, and creates it if it's missing.

## §6 Data Model
The data file holds a JSON list of posts.

**Entity: Post**
| Field | Type | Required? | Allowed values / rules | Example |
|-------|------|-----------|------------------------|---------|
| id | whole number | yes | assigned automatically; each new post gets 1 more than the highest so far | 4 |
| post_type | choice | yes | Lost, Found | "Found" |
| title | text | yes | 1–60 characters | "Black North Face jacket" |
| category | choice | yes | Electronics, Clothing, Keys, IDs & Cards, Bottles, Books, Other | "Clothing" |
| location | text | yes | 1–60 characters | "Smith Hall lounge" |
| date | text date | yes | YYYY-MM-DD, not in the future; the date it was lost or found | "2026-10-22" |
| contact | text | yes | 1–60 characters; how to reach the poster | "priya.r@campus.edu" |
| resolved | true/false | yes | starts as false | false |

## §7 Screens
**Every page:** the title "Campus Lost & Found Board" at the top. A navigation bar under the title switches between **Browse posts** (the default), **New post**, and **Mark resolved**.

**Browse posts**
- A "Type" drop-down: All (the default), Lost, Found.
- A table of open posts with the columns Type, Title, Category, Location, Date, Contact, in the ordering from §5.
- No open posts at all: "No posts yet." Nothing of the chosen type: "No \<type\> posts."

**New post**
- A "Type" choice (Lost or Found), a "Title" box (60 characters at most), a "Category" drop-down, a "Location" box (60 characters at most), a "Date" date picker that starts on today and doesn't allow future dates, and a "Contact (campus email)" box (60 characters at most) with the note "Anyone can see this. Use your campus email, not your phone number."
- A "Post" button. If title, location, or contact is blank (or only spaces), show "Title is required," "Location is required," or "Contact is required" and save nothing. Otherwise save, show "Post saved.", and clear the boxes.

**Mark resolved**
- A drop-down of open posts, each shown as "Type – Title – Location – Date," in the ordering from §5.
- A "Mark resolved" button that resolves the chosen post and shows "Marked resolved."
- No open posts: "No open posts." and no button.

Messages appear just below the navigation bar: success in green, problems (including every `detail` message the server returns) in red, empty states in blue.

## §8 Non-Functional Requirements
- NFR-1: On a laptop, posts remain after stopping the server (Ctrl+C) and starting it again.
- NFR-2: Nothing a user types or clicks ever shows a Python error or traceback in the browser. Every API error is status 400 or 404 with JSON and a plain message in its `detail` field; the server never returns 422 or 500 for bad input.
- NFR-3: "Browse posts" appears within 1 second with 200 posts stored.
- NFR-4: Works in current Chrome, Safari, and Edge, and is usable at phone width.

## §9 Test & Deployment Plan
**Acceptance tests** (start the server with `python app.py`, open http://localhost:8000, and try each one in the browser):
- [ ] With no data file, "Browse posts" shows "No posts yet."
- [ ] Posting a Found "Black North Face jacket" / Clothing / Smith Hall lounge / today / priya.r@campus.edu shows "Post saved." and it appears on "Browse posts."
- [ ] Clicking "Post" with a blank title shows "Title is required" and saves nothing; same for a blank contact.
- [ ] **Order:** add posts dated 2026-10-20, 2026-10-18, and 2026-10-22, in that order. "Browse posts" lists 22, 20, 18.
- [ ] **Tie:** add two posts both dated 2026-10-20. The one added second is listed first.
- [ ] With 2 Lost and 1 Found post, choosing "Found" shows only the Found post. Choosing a type with no posts shows "No \<type\> posts."
- [ ] Resolving a post shows "Marked resolved." and it disappears from "Browse posts."
- [ ] Stop the server with Ctrl+C and start it again: all posts are still there.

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
