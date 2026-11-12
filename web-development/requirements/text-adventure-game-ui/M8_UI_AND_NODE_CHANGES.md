# Milestone 8: UI and Node.js Changes

In Milestone 8 (PRD §9.1), the only code you write yourself is in your **FastAPI backend**: the token check (FR-AUTH-05) that makes every player route require the token from the Milestone 7 login. `tests/test_auth.py` must pass.

The game page and the Node.js service also need to be ready for M8. This file lists exactly what they need, so you can check your project against it:

- **Node.js service:** you don't write any code. If it needs changes, your instructor provides them. You only do the setup in Part 1.
- **UI:** the changes in Part 2 come either from your instructor or from an AI assistant you give this file to (Part 4). Either way, you're responsible for testing them with the checklist in Part 3.

---

## Part 1: The Node.js service

### What you do

1. **Use the Node.js service from M7 as it is.** It already has every route M8 needs:

   | Route | What the page uses it for |
   |---|---|
   | `POST /api/auth/register` | Create an account (FR-RTE-NODE-02) |
   | `POST /api/auth/login` | Get the token (FR-RTE-NODE-03) |
   | `GET /api/sessions/:username` | Read the latest save, with the token (FR-RTE-NODE-05) |
   | `POST /api/sessions/:username` | Save the game, with the token (FR-RTE-NODE-06) |
   | `PUT /api/sessions/:username` | Change part of a save, with the token (FR-RTE-NODE-07) |

2. **Give both servers the same secret.** `JWT_SECRET` in `backend/node/.env` and `JWT_SECRET` in `backend/fastapi/.env` must be **exactly** the same, or FastAPI rejects every token Node hands out. Neither `.env` file is ever committed.
3. **Run both servers** while you test:
   - Node: `npm start` in `backend/node` (port 3000). It must start **without** a `WARNING: JWT_SECRET is not set` line.
   - FastAPI: `uvicorn main:app --reload` in your FastAPI folder (port 8000).
4. **Pull the Node.js update your instructor pushes** to your repository. You don't need to change anything yourself. The update **replaces** these files in `backend/node`: `src/server.js`, `src/routes/auth.js`, `src/routes/sessions.js`, `__tests__/auth.test.js`, `__tests__/sessions.test.js` and `README.md`. Any changes you made to them, including the authentication tutorial's Part 11 fixes, are overwritten. That's expected: M8 doesn't depend on them. The update makes the service match the PRD: login with a missing field answers `401` (FR-RTE-NODE-03), `GET /` lists every route (FR-RTE-NODE-01), and reading a save with a valid token always answers with the save or the starting state (FR-RTE-NODE-05).

### What you don't do

- Don't edit anything in `backend/node/src`.
- Don't make Node and FastAPI call each other. The page is the only thing that talks to both (PRD §4).

---

## Part 2: UI changes

These cover PRD FR-INT-04 and FR-INT-05. The file names below are from the provided UI (`api.js`, `app.js`, `index.html`). If you're using your own UI, the same changes go wherever your UI makes its requests and handles errors.

### 2.1 Settings

- Add the Node.js address next to the FastAPI one in `api.js`: `NODE_BASE = "http://localhost:3000"`.
- **Mock mode stays as it is.** With `USE_SERVER = false`, the page skips the login screen, makes no Node.js calls and plays as `freshman`, as it does now. Everything below applies to server mode (`USE_SERVER = true`).

### 2.2 Login and register screen

- In server mode, show a login screen **before** the game when no one is logged in.
- **Log in:** a username and a password field. On submit, send `POST /api/auth/login` with `{"username": "...", "password": "..."}`.
  - `200`: the response has `token` and `user.username`. Save both in `sessionStorage`, under the keys `token` and `username`, then start the game (2.6).
  - `401`: if a field is empty, show "Enter a username and a password." Otherwise show "Invalid username or password." (Node answers `401` for both; check the fields before sending if you want the friendlier message.)
- **Register:** a username, password and email field, reached from a link or button on the login screen. On submit, send `POST /api/auth/register` with `{"username": "...", "password": "...", "email": "..."}`.
  - `201`: tell the player the account was created, and return to the login form.
  - `409`: show "That username is taken."
  - `400`: show "Fill in every field."
- Node's error bodies look like `{"error": "..."}`, not FastAPI's `{"detail": "..."}`. Show the friendly messages above rather than the raw body.
- If Node can't be reached, show "Can't reach the login server at http://localhost:3000. Is `npm start` running?"
- The screen must meet the same accessibility standards as the rest of the page (PRD §8): labels on every field, keyboard navigation, visible focus rings and 4.5:1 contrast in both themes.

### 2.3 Play as the logged-in player

- Replace the fixed player (`const USERNAME = "freshman";` in `app.js`) with the username saved in `sessionStorage` at login.
- Show that username in the header, as the page does now.

### 2.4 Send the token to FastAPI

- Every FastAPI request whose path ends in `/{username}` must send the header `Authorization: Bearer <token>`, using the token from `sessionStorage` (FR-INT-04).
- In the provided `api.js`, add the header in `request()` so every route that uses it gets it. **Also add it to `getSession()`**, which you wrote with `fetch()` by hand in M5 and which doesn't go through `request()`.
- Sending the header to the public routes (landmarks, items, enemies) is harmless; FastAPI ignores it there.

### 2.5 A `401` means "log in again"

- This rule is for requests that **send the token**: every FastAPI player route and every Node `/api/sessions/...` route. On those, a `401` means the token is missing, expired (tokens last 24 hours) or for a different player.
- On a `401` from one of those requests, including the ones the page makes while it loads: remove `token` and `username` from `sessionStorage`, show the login screen and tell the player "Please log in again."
- **Login and register are different.** A `401` from `POST /api/auth/login` means wrong or missing credentials; handle it as in 2.2, and don't show "Please log in again." Register never answers `401`.
- Every other error stays as it is now: the message appears in the Adventure log.

### 2.6 After login: continue the live game

- After login, load the player's game from FastAPI with `GET /api/game/session/{username}`, as the page does now. FastAPI creates a new game at Bison Hill if this player doesn't have one yet, or if the FastAPI server has restarted (FR-RTE-FAST-04).
- **Optional:** also read the latest save from Node (`GET /api/sessions/{username}`) and **show** it, for example "Last saved in Raley Chapel with 3 Chapel Credits."
- **Never send a save to FastAPI.** Loading a save back into the game is out of scope (PRD FR-AUTH-04). There's no FastAPI route for it.

### 2.7 Save at checkpoints

- Save the game to Node (FR-AUTH-03, FR-INT-05) at least:
  - after every successful move to another room, and
  - after every fight that ends (victory, flee or defeat).
- To save:
  1. Read the live state from FastAPI: `GET /api/game/session/{username}` (with the token).
  2. Convert it to the save format in PRD §7.1:

     | Save field | Comes from FastAPI's |
     |---|---|
     | `currentRoom` | `currentLocation` |
     | `hp` | `hp` |
     | `chapelCredits` | `chapelCredits` |
     | `inventory` | `inventory`, as a list of `itemId` values (`["mug_of_coffee"]`), **not** the full item objects |

  3. Send it to Node: `POST /api/sessions/{username}` with the body `{"gameState": { ... }}` and the `Authorization: Bearer <token>` header.
- A `200` means the save is on disk. Show a short "Game saved." line in the Adventure log.
- If a save fails for any reason other than `401`, log "Couldn't save your game." and let the player keep playing. A failed save must never undo or block a game action.

### 2.8 Log out

- Add a **Log out** button in the header (server mode only). It removes `token` and `username` from `sessionStorage` and shows the login screen. It doesn't call either server.

### 2.9 Don't change

- The game screens, the mock backend (`mock-api.js`) and how the page tracks the current room (provided README §9).
- Any FastAPI or Node.js file. The UI changes are UI files only.

---

## Part 3: Test checklist

Do these with both servers running, `USE_SERVER = true`, and your M8 FastAPI token check in place. Open DevTools (F12) and keep the **Network** tab open.

- [ ] **Mock mode still works.** With `USE_SERVER = false`, the game loads straight away as `freshman` and plays as before.
- [ ] **Register.** Create `bison42` (password `password123`). Registering `bison42` again shows "That username is taken."
- [ ] **Wrong password.** Logging in with the wrong password shows "Invalid username or password" and doesn't start the game.
- [ ] **Log in.** Logging in as `bison42` starts the game, and the header shows `bison42`.
- [ ] **Token on FastAPI requests.** Click any `move` request in the Network tab. Under **Request Headers** there's `Authorization: Bearer eyJ...`. The same is true for `session/bison42`.
- [ ] **Saves.** Move to another room. The log says "Game saved.", and `backend/node/data/sessions.json` has `bison42` with `currentRoom` set to that room and `inventory` as a list of ids.
- [ ] **Saves after a fight.** Win or flee a fight. The log says "Game saved."
- [ ] **No save goes to FastAPI.** No request in the Network tab sends a save to port 8000.
- [ ] **Two players are separate.** In a private window, register and log in as `eagle7`. Moving `eagle7` doesn't move `bison42`.
- [ ] **Bad token.** In the Console, run `sessionStorage.setItem("token", "garbage")`, then click a move. The page goes back to the login screen with "Please log in again."
- [ ] **Other player's name.** Log in as `bison42`, then in the Console run `sessionStorage.setItem("username", "eagle7")` and reload. FastAPI answers `401` (the token says `bison42`), and the page goes back to the login screen.
- [ ] **Log out.** The Log out button returns to the login screen, and reloading the page stays there.
- [ ] **Node not running.** Stop `npm start` and try to log in. The login screen says it can't reach the login server.
- [ ] **Keyboard only.** You can register, log in and log out using only Tab, Enter and Space, with a visible focus ring.

---

## Part 4: If you use an AI assistant for the UI

Give the assistant this file and your UI files (`index.html`, the CSS file, `api.js`, `app.js`), and ask it to make the Part 2 changes. Then:

1. Commit your UI **before** the assistant changes anything, so you can compare and undo.
2. Tell it to change **only** UI files, and to keep mock mode working.
3. Read the diff. You should be able to point to where the page adds the `Authorization` header, where it handles a `401` and where it converts FastAPI's session to the save format.
4. Run every item in the Part 3 checklist yourself. Something the assistant says is done isn't done until the checklist passes.

The UI changes are provided or AI-made, but you're expected to be able to explain them. Know which server each request goes to, and why the token goes to both.
