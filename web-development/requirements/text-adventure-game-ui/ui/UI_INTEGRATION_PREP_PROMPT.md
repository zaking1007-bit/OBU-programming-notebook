# Getting Your UI Ready for Milestone 5

In Milestone 4 you used an AI prompt to generate your game UI. Milestone 5 ([README.md](README.md), section 4) connects that UI to your FastAPI server. The README's steps assume your UI is organized in a specific way:

- **`mock-api.js`** is a fake backend that runs in the browser.
- **`api.js`** holds the `USE_SERVER` switch and the code that calls FastAPI. It's the only file you edit in Milestone 5.
- **`app.js`** draws the page. It gets every piece of game data from **one object, `GameApi`**, and never calls `fetch()` itself.

Most Milestone 4 UIs don't look like this yet. Common differences:

- Mock data is written straight into `app.js`.
- Game rules, such as damage and pickups, are calculated in the UI.
- Function names or data fields don't match the PRD.

If you set `USE_SERVER = true` on a UI like that, nothing changes, or the page breaks.

The prompt below asks an AI assistant to reorganize **your** UI into that structure. It keeps your layout, colors and styling.

---

## Before you start

> **AI policy.** This prompt only reorganizes your Milestone 4 scaffold. The AI may not write your Milestone 5 code: the TODOs in `api.js` are yours to write by hand. Don't ask this AI, or any other, to fill them in. Following the course's AI policy is your responsibility.

1. **Save your current work.** Commit your UI to Git, or copy the folder somewhere safe, so you can go back if the AI breaks something.
2. **Copy two provided files into your UI folder**, replacing any files with the same names:
   - [`api.js`](api.js)
   - [`mock-api.js`](mock-api.js)

   If you already had your own `api.js` or `mock-api.js`, rename it (for example `old-api.js`) instead of deleting it.
3. **Gather the attachments.** You'll give the AI:
   - `PRD.md`
   - `README.md` (from the course `ui/student` folder)
   - your `index.html`, `app.css` and `app.js` (plus any other `.js` or `.css` files your page loads)
   - the provided `api.js` and `mock-api.js` you just copied in

   If you use Claude Code, Copilot or Cursor inside your project, you don't need to attach anything. Just make sure the AI can see those files.

---

## The prompt

Copy everything in the box below and paste it into your AI assistant.

```text
I'm a student in a web programming course. I built the browser UI for a text-adventure game,
"OBU Campus Odyssey," in an earlier milestone. I need to reorganize it so the next milestone's
instructions (README.md, section 4) work with my UI. I've attached:

- PRD.md: the project requirements. FR-... IDs and § numbers below refer to it.
- README.md: the next milestone's instructions. My UI has to match what it describes.
- api.js and mock-api.js: PROVIDED files. Do NOT change them in any way.
- My own index.html, app.css and app.js (and any other files my page loads).

GOAL
Change my UI so that it runs on the provided mock-api.js and api.js exactly the way README.md
describes, while keeping my page's layout, look and accessibility features.

WORK IN TWO STEPS

Step 1: Gap report. Before you change any code, compare my files against the REQUIREMENTS
below. List every requirement my UI doesn't meet yet, and for each one, say in one sentence
what you'll change. Also list anything in my UI you plan to REMOVE (for example, game rules or
mock data in app.js) and why. Then stop and wait for me to say "go".

Step 2: After I say "go", make the changes. Give me the complete contents of every file you
changed (not just the changed lines), each in its own code block with the file name as a
heading. After the files, list in short bullet points what you changed. List separately any
part of my original design you couldn't keep.

REQUIREMENTS

1. Files and loading
   - The page loads exactly these scripts, as classic scripts (not ES modules), each with
     "defer", in this order: mock-api.js, api.js, app.js. Remove any other game scripts
     from the page. If my code is split into more files, merge the UI logic into app.js.
   - The page must still work when index.html is opened directly from disk (file://). That
     means no import/export and no fetch() of local JSON files.

2. The provided files are the contract
   - Do not edit api.js or mock-api.js, not even to fix something.
   - api.js ends with `const GameApi = USE_SERVER ? server : MockApi;`. app.js must use
     GameApi for ALL game data and actions. app.js must never call fetch(), never use
     MockApi directly, and never contain its own copy of landmarks, items or enemies.
   - Use only the functions GameApi provides, with exactly these arguments. They are listed
     with their routes in README.md section 6:
       getLandmarks(), getItems(), getEnemies(),
       startGame(username), getSession(username),
       move(username, destinationNode), collect(username, itemIds),
       useItem(username, itemId), dropItem(username, itemId),
       combatStart(username), combatTurn(username, action, itemId),
       combatEnd(username), graduate(username)
     Every function returns a promise. Use `await`.
   - Read each response using the exact field names in PRD §7.3, §7.4 and §7.5. Do not
     rename fields or guess at them. If my code expects a different shape, change MY code.

3. No game rules in the UI
   - Remove any game logic from app.js: damage, HP changes, credit counting, whether a move
     is allowed, whether combat is won, graduation checks, and so on. The backend (mock or
     server) decides all of that. The UI only sends the player's choice and draws the
     response.
   - The UI may still disable buttons to match the rules visually (README.md section 8,
     "Game rules the page enforces visually"), but the backend's answer is what counts.

4. Errors
   - Wrap every action (each button click that calls GameApi) in one shared helper that:
     ignores new clicks while a request is still running; sets aria-busy="true" on <main>
     during the request and removes it afterward; and, if the call throws, shows the error's
     `detail` property in the Adventure log as an error (styled so it stands out, e.g. red).
     If the error has no `detail`, show "Something went wrong. Check the browser console."
     and console.error the error.
   - The page must never crash or freeze because a request failed.

5. Starting the game
   - The player's username is a constant, "freshman", in app.js.
   - At page load, in this order: await getLandmarks() first (so a missing server is
     reported with api.js's clear message), then getItems() and getEnemies(), then
     startGame("freshman"), then getSession("freshman"). Draw the page from those responses.
   - Before the first room loads, the room heading says "Loading campus…".
   - The footer shows which backend is in use, using the USE_SERVER and API_BASE constants
     from api.js:
       USE_SERVER false: "Mock data: responses come from mock-api.js, not the FastAPI server."
       USE_SERVER true:  "Live: requests go to <API_BASE>."
   - A "New game" button calls startGame again and redraws everything.

6. Player state
   - The header's player name, HP ("n / maxHp") and Chapel Credits ("n / 8") come from the
     getSession response. Until it arrives, the name and HP show "—".
   - The inventory panel is drawn from getSession's `inventory`. It only appears once
     getSession has succeeded.
   - Call getSession again after every action that can change HP, credits or inventory
     (collect, use, drop, every combat turn, combat start, new game), and redraw the header
     and inventory from it.

7. The current room
   There is no route that returns "the room I'm in now." Keep a copy of the current room in
   app.js and update it from responses exactly as described in README.md section 9: from the
   startGame `location`, from the move response (remember the previous room too), after
   collect, from dropItem's `roomItems`, and after each combat outcome. Do not call
   GET /api/map/landmark/{id} to find the current room. It returns the starting map, not my
   copy.

8. Combat
   Use the `outcome` field of combatStart and combatTurn responses, as in README.md
   section 6 ("The combat outcome field"):
     "ongoing": update both HP bars and the last-turn message;
     "victory": close the combat console, remove the enemy and its collected items from
                the current room;
     "fled":    close the combat console and go back to the previous room;
     "defeat":  show the Game over screen, then show Bison Hill as a new game.
   combatTurn's `action` is "attack", "use_item" or "flee". Only pass an itemId for
   "use_item". In the combat item picker, list only consumables and the current enemy's
   weakness item.

9. Labels the README refers to
   README.md tells students to click and look for these. Use these exact visible labels
   (rename mine if needed): "Paths from here", "Campus map", "Pick up", "Pick up all",
   "Start combat", "Study / Attack", "Use item", "Flee", "Graduate", "New game", "Use",
   "Drop", "Inventory", "Adventure log", "Dark mode".

10. Keep what already works
   - Keep my layout, colors, fonts, CSS variables, dark mode and visual style. Don't
     redesign the page.
   - Keep the five layout regions (<header>, <nav>, <main>, <aside>, <footer>), the
     <template> elements for the combat console, win screen and game-over screen (FR-UI-03),
     keyboard access, visible focus rings and 4.5:1 contrast (PRD §8). If my UI is missing
     one of these, add it in my existing style.
   - Keep any extra features I built, as long as they don't call routes outside the PRD or
     compute game rules in the UI.

11. Do NOT do the next milestone's work
    - Leave the TODO functions in api.js (getSession, move, combatTurn) unfinished. That's my
      assignment.
    - Leave `const USE_SERVER = false;` as it is.

CODE STYLE
Write for a second-year student: clear names, short functions, and comments that explain why,
not what. Match the indentation my files already use.
```

---

## After the AI is done: check your UI

Work through these in order. If one fails, tell the AI exactly what you saw (copy any red error from the browser Console), and ask it to fix that one thing.

**1. Mock mode works (with `USE_SERVER = false`)**

- [ ] Open `index.html`. The footer says **"Mock data: …"**.
- [ ] The header shows `freshman`, `100 / 100` HP and `0 / 8` Chapel Credits.
- [ ] Bison Hill shows three paths: Raley Chapel, Geiger Center, Mabee Learning Center.
- [ ] The rest of the **Manual test checklist** in [README.md](README.md) section 13 passes. Mock mode should play exactly like a real server.
- [ ] Open DevTools → Console. There are no red errors.
- [ ] In the Console, `await GameApi.getItems()` prints the item list.

**2. The README's first step works**

Start your FastAPI server (`uvicorn main:app --reload`), set `USE_SERVER = true` in `api.js`, and reload the page. You should see exactly what [README.md](README.md) section 4, Step 1, describes:

- [ ] The footer says **"Live: requests go to http://localhost:8000."**
- [ ] The Adventure log says **"TODO 1: connect this to GET /api/game/session/{username} in api.js."**
- [ ] The DevTools **Network** tab shows requests to `localhost:8000` for `landmarks`, `items`, `enemies` and `start/freshman`.

Then stop uvicorn and reload. The Adventure log should say **"Can't reach the server at http://localhost:8000. Is uvicorn running?"**, and the page should not freeze.

**3. Nothing in the provided files changed**

- [ ] `api.js` and `mock-api.js` are identical to the provided copies. With Git, `git diff api.js mock-api.js` shows nothing.
- [ ] `app.js` contains no `fetch(` and no `MockApi`. Search the file to check.

When all three sections pass, set `USE_SERVER` back to `false`, commit, and start [README.md](README.md) section 4.

---

## If something goes wrong

| What you see | Ask the AI to… |
|---|---|
| The page is blank or stuck on "Loading campus…" in mock mode | Find the error in the Console and fix it. Paste the error into your message. |
| `undefined` in the header or room | Check that `app.js` uses the exact field names in PRD §7. Name the field that shows `undefined`. |
| The AI edited `api.js` or `mock-api.js` | Put the provided files back, and remind the AI they must not change. |
| The AI wrote `getSession`, `move` or `combatTurn` in `api.js` | Put the provided `api.js` back. Those are your Milestone 5 TODOs. |
| Your page lost its look | Restore your `app.css` from Git and ask the AI to change only `index.html` and `app.js`. |
