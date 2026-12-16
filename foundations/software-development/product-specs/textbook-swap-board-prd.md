# Product Spec: Textbook Swap Board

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
- Put the server in `app.py` and the client in `static/index.html`, `static/app.js`, and `static/style.css`. Running `python app.py` starts the server with Uvicorn at http://localhost:8000 and serves the client at `/` (mount the `static` folder with `StaticFiles(directory="static", html=True)` after the API routes). The server saves its data in `textbook_listings.json` in the same folder as `app.py`. Include brief comments.

---

## §1 Product Vision
**Problem statement:** Textbooks are expensive, and the bookstore buys them back for very little. Students who finished a course have the exact book the next class needs, but they can't find each other.

**Vision:**
FOR students WHO need or want to get rid of textbooks, THE Textbook Swap Board IS A campus web board THAT lists used textbooks by course code for sale, swap, or free. UNLIKE the bookstore buyback, OUR PRODUCT connects students directly so both sides get a better deal.

**Out of scope** (the product will NOT):
- Have user accounts or logins
- Handle payments or shipping
- Include messaging between students (listings show contact info instead)
- Look up book prices or details online
- Store photos
- Keep data permanently on the hosted copy (that needs a database; see the trade-off in §5)

## §2 Users & Personas
| Persona | Description | Goal | Frustration today | Device / tech comfort |
|---------|-------------|------|-------------------|-----------------------|
| Rachel, 21 | Junior accounting major | Sell last semester's books for more than buyback | Bookstore offered $8 for a $140 book | Laptop browser; high |
| Noah, 18 | Freshman on a tight budget | Find a cheap copy of the CHEM 1114 textbook | New copies cost more than his weekly paycheck | Phone browser; high |

## §3 User Stories

**US-1:** As a student, I want to list a textbook so that someone who needs it can find it.
- *Given* I'm on "List a book," *when* I fill in the title, course code, condition, offer type, price, and contact and click "Post listing," *then* "Listing posted." appears and it shows on "Browse books."
- *Given* offer type "Sell" and price 0 or blank, *when* I click "Post listing," *then* "Enter a price for books you're selling" appears and nothing is saved.
- *Given* offer type "Free" or "Swap," *when* I post, *then* the price is saved as 0 and shown as "—".
- *Given* a course code like "chem1114," *when* I post, *then* it is saved and shown as "CHEM 1114."
- *Given* a course code that isn't 2–4 letters followed by 4 digits, *when* I post, *then* "Course code must look like CHEM 1114" appears.

**US-2:** As a student, I want to see all available books, newest first, so that I can see what's been posted.
- *Given* 3 available listings, *when* I open "Browse books," *then* they are listed with the most recently posted first.
- *Given* there are no available listings, *when* I open "Browse books," *then* the page shows "No books listed yet."

**US-3:** As a student, I want to search by course code so that I find the book for my class.
- *Given* listings for CHEM 1114, CHEM 1214, and MATH 1513, *when* I type "chem 1114" in the Course code search box, *then* only the CHEM 1114 listing is shown.
- *Given* I type "CHEM," *when* I search, *then* both CHEM listings are shown (the search matches the start of the course code).
- *Given* nothing matches, *then* the page shows "No books for \<search\>."

**US-4:** As a seller, I want to mark my listing as gone so that people stop contacting me.
- *Given* an available listing, *when* I pick it on "Mark as gone" and click "Mark as gone," *then* "Listing removed." appears and it no longer appears on "Browse books."
- *Given* there are no available listings, *when* I open "Mark as gone," *then* the page shows "No available listings." and no button.

**US-5:** As a buyer, I want to filter by offer type so that I can see only free books.
- *Given* 1 Free, 1 Swap, and 2 Sell listings, *when* I choose "Free," *then* only the Free listing is shown.

**US-6:** As a seller, I want to lower my price after a week.

**US-7:** As a buyer, I want to pay through the app.

## §4 Prioritized Backlog / MVP
| Priority | Story IDs |
|----------|-----------|
| **Must (MVP)** | US-1, US-2, US-3, US-4 |
| Should | US-5 |
| Could | US-6 |
| Won't (this time) | US-7 (payments are out of scope) |

## §5 Architecture & Tech Stack
**Diagram:**
```mermaid
flowchart LR
    subgraph client["Browser (client)"]
        ui["static/index.html<br/>static/app.js<br/>static/style.css<br/><br/>Presentation: screens,<br/>forms, and tables"]
    end
    subgraph server["Server: app.py (FastAPI)"]
        api["API routes<br/>(see the table below)"]
        logic["Business logic:<br/>validation, course-code cleanup, search, ordering"]
        data[("textbook_listings.json")]
        api --> logic
        logic <-->|"reads / writes"| data
    end
    ui -->|"HTTP request (JSON body)"| api
    api -->|"JSON response"| ui
```

**API** (the contract between client and server; every request and response body is JSON):
| Method | Path | Client sends | Server returns |
|--------|------|--------------|----------------|
| GET | `/api/listings?course=<text>&offer=<type>` | both optional | 200 and a list of available listings in the §5 order that match |
| POST | `/api/listings` | JSON: title, course_code, condition, offer_type, price, contact | 201 and the new listing (course code cleaned up); 400 and an error message on bad input |
| POST | `/api/listings/<id>/gone` | nothing | 200 and the updated listing; 400 if it's already gone; 404 if there's no such listing |

**Tech stack:**
- **Server:** Python 3.10 or newer, FastAPI, and Uvicorn (the program that runs a FastAPI app), in one file, `app.py`. Besides those, only Python's standard library (for example `json` and `datetime`). Request bodies are read as plain dictionaries, with no Pydantic models or other classes. A `requirements.txt` file lists `fastapi` and `uvicorn`.
- **Client:** one page, `static/index.html`, with `static/app.js` and `static/style.css`. Plain HTML, CSS, and JavaScript, with no frameworks or outside libraries. The page switches between screens without reloading and gets all data from the API.
- **Data:** one JSON file on the server. Only the server reads or writes it.

**Business rules:**
- **Course code cleanup:** remove all spaces, change to upper case, then it must be 2–4 letters followed by exactly 4 digits. Save it with one space between the letters and the digits ("chem1114" → "CHEM 1114").
- **Search:** clean the search text the same way (spaces removed, upper case) and show listings whose cleaned course code *starts with* it.
- **Price:** required and between $1 and $500 (whole dollars) for Sell; saved as 0 for Swap and Free.
- **Ordering:** most recently posted first (highest id first).
- Listings marked gone stay in the data file but are never shown. This cannot be undone in the MVP.
- Anyone can mark any listing gone (there are no logins). We accept this risk for the MVP.
- The server reads the data file when it handles each request and writes it after every change.
- **One change at a time:** every request that changes data holds one shared lock (`threading.Lock`) from reading the file until the new version is written. The server writes to a temporary file first and then renames it over the real one (`os.replace`). Two people clicking at the same moment never overwrite each other's change or get the same id.

**Trade-off:** We chose to show the seller's contact info on each listing instead of building messaging. It's much simpler, but the contact info is visible to anyone who opens the app. Sellers are told to use their campus email, not a phone number.

**Constraints:** The server runs with `python app.py` on port 8000. It reads and writes `textbook_listings.json` in the same folder, and creates it if it's missing.

## §6 Data Model
The data file holds a JSON list of listings.

**Entity: Listing**
| Field | Type | Required? | Allowed values / rules | Example |
|-------|------|-----------|------------------------|---------|
| id | whole number | yes | assigned automatically; 1 more than the highest so far | 9 |
| title | text | yes | 1–80 characters | "Chemistry: The Central Science, 15th ed." |
| course_code | text | yes | cleaned as in §5; 2–4 letters, a space, 4 digits | "CHEM 1114" |
| condition | choice | yes | Like new, Good, Fair, Worn | "Good" |
| offer_type | choice | yes | Sell, Swap, Free | "Sell" |
| price | whole number | yes | 1–500 if Sell; 0 if Swap or Free | 45 |
| contact | text | yes | 1–60 characters | "rachel.k@campus.edu" |
| posted_on | text date | yes | YYYY-MM-DD; set to today automatically | "2026-11-17" |
| gone | true/false | yes | starts as false | false |

## §7 Screens
**Every page:** the title "Textbook Swap Board" at the top. A navigation bar under the title switches between **Browse books** (the default), **List a book**, and **Mark as gone**.

**Browse books**
- A "Course code" search box (empty shows everything) and an "Offer type" drop-down: All (the default), Sell, Swap, Free.
- A table with the columns Course, Title, Condition, Offer, Price ("$45" or "—"), Contact, Posted, in the ordering from §5.
- None at all: "No books listed yet." No matches: "No books for \<search\>."

**List a book**
- A "Title" box (80 characters at most), a "Course code" box, a "Condition" drop-down, an "Offer type" choice (Sell, Swap, Free), a "Price ($)" number box (used only for Sell), and a "Contact (campus email)" box (60 characters at most).
- A "Post listing" button. Bad input: "Title is required," "Contact is required," "Course code must look like CHEM 1114," "Enter a price for books you're selling," "Price must be between $1 and $500." Otherwise save, show "Listing posted.", and clear the boxes.

**Mark as gone**
- A drop-down of available listings, shown as "Course – Title – Offer – Contact," in the ordering from §5.
- A "Mark as gone" button that shows "Listing removed."
- None: "No available listings." and no button.

Messages appear just below the navigation bar: success in green, problems (including every `detail` message the server returns) in red, empty states in blue.

## §8 Non-Functional Requirements
- NFR-1: On a laptop, listings remain after stopping the server (Ctrl+C) and starting it again.
- NFR-2: Nothing a user types or clicks ever shows a Python error or traceback in the browser. Every API error is status 400 or 404 with JSON and a plain message in its `detail` field; the server never returns 422 or 500 for bad input.
- NFR-3: A course-code search shows results within 1 second with 500 listings stored.
- NFR-4: Works in current Chrome, Safari, and Edge, and is usable at phone width.

## §9 Test & Deployment Plan
**Acceptance tests** (start the server with `python app.py`, open http://localhost:8000, and try each one in the browser):
- [ ] With no data file, "Browse books" shows "No books listed yet."
- [ ] Posting a Sell listing with course code "chem1114" and price 45 shows "Listing posted." and appears as "CHEM 1114" with "$45."
- [ ] A Sell listing with price 0 shows "Enter a price for books you're selling"; a Free listing shows price "—".
- [ ] Course code "CHEMISTRY" shows "Course code must look like CHEM 1114."
- [ ] **Order:** post three listings; the last one posted is listed first.
- [ ] **Search:** with CHEM 1114, CHEM 1214, and MATH 1513 listed, "chem 1114" shows one listing, "CHEM" shows two, and "BIO" shows "No books for BIO."
- [ ] Marking a listing gone shows "Listing removed." and it disappears from "Browse books."
- [ ] Stop the server with Ctrl+C and start it again: all listings are still there.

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
