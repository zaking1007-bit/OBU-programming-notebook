# OBU Campus Odyssey — Game UI

This folder holds the browser front end for the OBU Campus Odyssey game. It covers two milestones from the PRD:

- **Milestone 4 (FR-UI-01–03):** the page layout, styling, dark mode, accessibility, and the templates for the combat console, the win screen and the game-over screen.
- **Milestone 5 (FR-INT-01–02):** connecting the page to your FastAPI game engine with `fetch()`.

The game is fully playable before you write any code, because it can run on a fake backend inside the browser. Your job in Milestone 5 is to switch it over to your real FastAPI server and connect three routes: one by writing a `fetch()` call yourself, and two with a helper function that packages those same steps.

**In the Milestone 5 lab, you only edit one file: [`api.js`](api.js).** Everything else is either provided or prepared beforehand (see below).

---

## Before you start: which UI are you using?

The rest of this README assumes a UI organized like the one in this folder:

- `mock-api.js` is a fake backend.
- `api.js` holds the `USE_SERVER` switch and the TODOs.
- `app.js` gets all its data from `GameApi`.

Pick your path.

### Path A: your own Milestone 4 UI (most of you)

You'll keep building on this UI through login (M8) and the React refactor (M9–M10), so it's worth getting it right now. Do these steps **before the lab session**. Step 1 can take a while.

1. **Prepare your UI.** Follow [`UI_INTEGRATION_PREP_PROMPT.md`](UI_INTEGRATION_PREP_PROMPT.md):
   1. Commit your UI.
   2. Copy in the provided `api.js` and `mock-api.js`.
   3. Run the prompt, review the AI's gap report, then let it make the changes.
   4. Finish **every** item in that file's "After the AI is done" checklist.
2. **Check your backend.** Try the four routes in §4, "Before you start".
3. **Do the lab.** Work through §4, TODOs 1–3, by hand, in your prepared UI.

**If the preparation doesn't work out:** if your UI still fails the prep checklist after a couple of rounds of fixes with the AI, switch to Path B so you don't fall behind. Keep your own UI committed, and talk to your instructor about which UI to carry forward.

### Path B: the provided UI in this folder

Use this if you don't have your own UI, or as the fallback from Path A.

1. Copy this folder's files into your project.
2. Check that the game plays in mock mode (§1, Quick start).
3. Check your backend (§4, "Before you start"), then do §4.

---

## Contents

1. [Quick start](#1-quick-start)
2. [The files](#2-the-files)
3. [How the pieces fit together](#3-how-the-pieces-fit-together)
4. [Your assignment: connecting to FastAPI](#4-your-assignment-connecting-to-fastapi)
5. [`fetch()` by hand, and the `request()` helper](#5-fetch-by-hand-and-the-request-helper)
6. [Route reference](#6-route-reference)
7. [Errors and troubleshooting](#7-errors-and-troubleshooting)
8. [What you'll see on the page](#8-what-youll-see-on-the-page)
9. [How the page keeps track of the current room](#9-how-the-page-keeps-track-of-the-current-room)
10. [The mock backend](#10-the-mock-backend)
11. [Styling and dark mode](#11-styling-and-dark-mode)
12. [Accessibility](#12-accessibility)
13. [Manual test checklist](#13-manual-test-checklist)
14. [Known limitations](#14-known-limitations)

---

## 1. Quick start

1. Open [`index.html`](index.html) in a browser (double-click it, or drag it into a browser window). No server is needed.
2. Play: walk between rooms with the **Paths from here** buttons, pick up items, start a fight, and try to graduate.
3. The footer says **"Mock data"**. Every response is coming from [`mock-api.js`](mock-api.js), the fake backend.

Play for a few minutes before you change anything. When you connect your server later, the game should behave the same way.

---

## 2. The files

| File | What it is | Do you edit it? |
|---|---|---|
| [`api.js`](api.js) | Sends requests to FastAPI. Contains the `USE_SERVER` switch, a worked example that calls `fetch()` directly, the `request()` helper, **three TODOs**, an optional stretch, and the routes already connected. | **Yes. This is the only file you edit.** |
| [`index.html`](index.html) | The page structure: header, navigation, main area, inventory, footer, and `<template>` elements for repeated or temporary pieces. | No |
| [`app.css`](app.css) | All styling: color variables, light and dark themes, CSS Grid page layout, Flexbox components. | No |
| [`app.js`](app.js) | The UI logic: draws the page from API responses and handles clicks. Calls only the functions in `api.js`. | No (read it only if you're curious) |
| [`mock-api.js`](mock-api.js) | A fake FastAPI backend that runs in the browser. Implements the PRD rules so the game works without a server. | No |
| [`UI_SCAFFOLD_PROMPT.md`](UI_SCAFFOLD_PROMPT.md) | The AI prompt that generated the scaffold (Milestone 4 requires the scaffold to be AI-generated). | No |
| [`UI_INTEGRATION_PREP_PROMPT.md`](UI_INTEGRATION_PREP_PROMPT.md) | If you're using a UI you generated yourself in Milestone 4: a prompt that reorganizes it to work with this README, plus a checklist to confirm it worked. Do this before section 4. | No |

The browser loads the scripts in this order: `mock-api.js`, then `api.js`, then `app.js`. Each one depends on the one before it.

---

## 3. How the pieces fit together

```mermaid
graph LR
    A[app.js<br/>draws the page,<br/>handles clicks] -->|"GameApi.move(...)"| B{api.js<br/>USE_SERVER?}
    B -->|false| C[mock-api.js<br/>fake backend<br/>in the browser]
    B -->|true| D[server object<br/>in api.js]
    D -->|"fetch() over HTTP"| E[Your FastAPI server<br/>localhost:8000]
```

- `app.js` never talks to a server directly. It calls functions on an object named **`GameApi`**, such as `GameApi.move("freshman", "raley_chapel")`.
- At the bottom of `api.js`, one line decides what `GameApi` is:
  ```js
  const GameApi = USE_SERVER ? server : MockApi;
  ```
- The mock and the server have **the same functions with the same arguments, and they return the same response shapes** (the ones in PRD §7). That's why `app.js` works with either one without changing.

### Why there's one switch instead of a mix

It might seem easier to connect one route to the server and leave the rest on the mock. That doesn't work, because the mock and the server each keep their **own copy of the game**. If `move` went to the server and `collect` went to the mock, the server would think you're in Raley Chapel while the mock still thinks you're on Bison Hill. The next pickup would happen in the wrong room.

So the game uses **either** the mock **or** the server, never both. When you switch to the server, any route you haven't connected yet shows a "not connected" message instead of quietly using the mock.

---

## 4. Your assignment: connecting to FastAPI

### Before you start

You connect the page to **your own FastAPI backend** from Milestones 1–3. It must follow **PRD version 2.5.0 or later**: usernames in the URL path, JSON object bodies, and the response formats in §7.

Start it on plain HTTP:

```bash
cd backend/fastapi/student
uvicorn main:app --reload
```

**Check that your backend is ready before you touch `api.js`.** Open <http://localhost:8000/docs>, FastAPI's built-in test page, and try each route the page uses (the table in §6). At a minimum, the page can't even load until these four work:

| Route | Try it with |
|---|---|
| `GET /api/map/landmarks` | (no input) |
| `GET /api/items` | (no input) |
| `GET /api/enemies` | (no input) |
| `POST /api/game/start/{username}` | username `freshman` |

If a route answers **501** with `"Not implemented yet: FR-RTE-FAST-…"`, that route is still the starter stub. Finish it in your backend first. No change to `api.js` can fix a 501.

### Step 1 — Switch to the server

In `api.js`, change:

```js
const USE_SERVER = false;
```

to `true` and reload the page. You should see:

- The footer now says **"Live: requests go to http://localhost:8000."**
- The Adventure log says **"TODO 1: connect this to GET /api/game/session/{username} in api.js."**

That message is expected. The page can't load the player's stats until TODO 1 is done.

If the page stays on "Loading campus…" instead, one of the four routes above failed. The Adventure log shows that route's error.

Every reload starts a new game (the page calls `startGame` when it loads), so reloading to pick up an `api.js` change puts you back on Bison Hill. That's expected.

### Step 2 — Read the worked example: `fetch()` by hand

`getItems()` calls `fetch()` directly, in four steps:

```js
async getItems() {
    const response = await fetch(`${API_BASE}/api/items`);   // 1. send the request
    const data = await response.json();                        // 2. read the JSON body
    if (!response.ok) {                                         // 3. check the status
        throw new ApiError(response.status, data.detail);
    }
    return data;                                                // 4. return the result
},
```

Read the comments in `api.js` for each step, then see them happen. Open DevTools (F12, or Cmd+Option+I on a Mac), go to the **Network** tab, reload the page, and click the `items` request. Look at:

- **Headers:** the request URL and method, and the status code (200).
- **Response** (or **Preview**): the JSON the server sent back. That's what `response.json()` turns into `data`.

Section 5 of this guide explains each step in more detail.

### Step 3 — TODO 1: `getSession` (`fetch()` by hand, with a path parameter)

Route: `GET /api/game/session/{username}` (FR-RTE-FAST-04).

- Write it **the same way as `getItems()`**: the same four steps, with `fetch()` directly. Don't use `request()` yet.
- The username goes **in the path**. Build the URL with a template literal and the provided `user()` helper, which encodes characters like spaces safely.
- Replace the `notConnected(...)` line with your code.

**Done when:** after a reload, the header shows the player name, HP and Chapel Credits, and the Inventory panel appears. The log now says **"TODO 2: …"** as soon as you click a path.

**Check your error handling (step 3 of the four).** With uvicorn **running**, misspell the path in your `getSession` on purpose, for example `/api/game/sesion/`, and reload the page.

- **Correct:** the Adventure log shows the server's message, **"Not Found"**, in red. Your `response.ok` check turned the 404 into an `ApiError`.
- **Missing the `response.ok` check:** the log says "Something went wrong. Check the browser console." Your code treated the error body `{"detail": "Not Found"}` as if it were the player's session.

Fix the path again before going on.

### Step 4 — Read `request()`

Every route needs the same four steps, and POST routes also need a JSON body and a header. Rather than repeat all of that in every function, `api.js` has a helper, `request(method, path, body)`, that does it once. Read it now; Section 5 walks through it. Compare it with your `getSession`: which lines are the same, and what does `request()` add?

From here on, routes are one line each:

```js
return request("GET", "/api/map/landmarks");
```

### Step 5 — TODO 2: `move` (a POST with a JSON body, using `request()`)

Route: `POST /api/map/move/{username}` (FR-RTE-FAST-05), body `{"destinationNode": "<landmark id>"}`.

- This time `request()` needs a third argument: the body, as a JavaScript object. `request()` turns it into JSON and adds the header for you.
- The response is the room in PRD §7.3. The UI already knows how to draw it.

**Done when:**

- Clicking a path moves you, and the Network tab shows a `POST` with your JSON body under **Payload**.
- **Try an error.** A move that isn't allowed should come back as a **400**. The page only offers moves that are allowed, so try one from the DevTools **Console** instead:
  ```js
  GameApi.move("freshman", "thurmond_hall")   // from Bison Hill, not adjacent
  ```
  Find the red 400 request in the Network tab and read the `detail` message in its response.

### Step 6 — TODO 3: `combatTurn` (on your own, using `request()`)

Route: `POST /api/combat/turn/{username}` (FR-RTE-FAST-07). Use PRD §7.4 for the request body and the response.

- `action` is `"attack"`, `"use_item"` or `"flee"`.
- `itemId` only has a value for `"use_item"`. Think about what your body should contain when it doesn't.

**Done when:** you can win a fight (Raley Chapel is a good first one), flee from a fight, and use a Mug of Coffee during a fight.

### Step 7 — Compare with the provided routes

Read the routes under **"Provided: already connected"** in `api.js`. They use the same two patterns as your TODOs. Make sure you can explain why `startGame` and `combatStart` pass no body, while `collect` passes `{ itemIds }`.

### Optional stretch — `collect` with `fetch()` by hand

`collect` already works using `request()`. Rewrite it with `fetch()` directly, the way you wrote `getSession`, but as a POST. You'll need to pass `fetch()` a second argument, an options object with:

- `method: "POST"`
- a `headers` object containing `"Content-Type": "application/json"`
- `body`: the object `{ itemIds }`, converted to a JSON string with `JSON.stringify`

**Done when:** **Pick up** and **Pick up all** still work, and the Network tab shows the same request as before: the same URL, the payload `{"itemIds": [...]}` and a `Content-Type: application/json` request header. If your version breaks, you can copy the one-line `request()` version back.

### What to look at in the Network tab, every time

| Look at | Where | What it tells you |
|---|---|---|
| Method and URL | Headers → General | Did you call the right route, with the username in the path? |
| Status code | Headers → General | 200 = success; 400/404 = the server refused; no response at all = server not running |
| Request body | Payload | Is it a JSON object with the right field names? |
| Response | Response / Preview | Does it match the shape in PRD §7? |

---

## 5. `fetch()` by hand, and the `request()` helper

### The four steps of a `fetch()` call

These are the steps in the worked example `getItems()` and in your TODO 1:

1. **`const response = await fetch(url)`** sends the request. `await` waits for the server's answer without freezing the page. For a GET, the URL is all `fetch()` needs. For a POST, a second argument holds the method, headers and body (see the stretch exercise).
2. **`const data = await response.json()`** reads the response body and parses it from JSON into a JavaScript object. It's asynchronous too. Forget the `await` and `data` is a promise, not your data.
3. **`if (!response.ok) throw ...`** checks the status. `response.ok` is `true` for status codes 200–299. **`fetch()` does not throw on a 400 or 404.** Those are still responses, so you must check. On an error, FastAPI's body is `{"detail": "..."}`, and throwing an `ApiError` with that message makes the page show it in red in the Adventure log.
4. **`return data`** hands the result to `app.js`.

`fetch()` itself only throws when there's **no response at all**: for example, the server is off, or CORS blocked the response.

### The `request()` helper, line by line

`request(method, path, body)` does those four steps for any route, plus two things a hand-written GET doesn't need.

```js
async function request(method, path, body) {
    const options = { method, headers: {} };
    if (body !== undefined) {
        options.headers["Content-Type"] = "application/json";
        options.body = JSON.stringify(body);
    }
```
- **New compared with your `getSession`:** builds the options object for `fetch()`. The body is only added when one is given, along with the `Content-Type: application/json` header. That header tells FastAPI how to read the body.
- `JSON.stringify` turns a JavaScript object such as `{ destinationNode: "raley_chapel" }` into the text `{"destinationNode":"raley_chapel"}`.

```js
    let response;
    try {
        response = await fetch(API_BASE + path, options);
    } catch {
        throw new ApiError(0, `Can't reach the server at ${API_BASE}. Is uvicorn running?`);
    }
```
- Step 1, with the options passed in.
- **New:** the `try`/`catch` turns "no response at all" into a clear message instead of the browser's "Failed to fetch".

```js
    const data = await response.json().catch(() => ({}));
    if (!response.ok) {
        const detail = typeof data.detail === "string" ? data.detail : `${response.status} ${response.statusText}`;
        throw new ApiError(response.status, detail);
    }
    return data;
}
```
- Steps 2–4. The `.catch` on `response.json()` covers error responses that have no JSON body, and the `detail` line falls back to the status text if FastAPI's `detail` isn't a plain message.

### `async`, `await` and promises

- A function marked `async` always returns a **promise**: a value that arrives later.
- `await` pauses that one function until the promise settles. The rest of the page keeps working.
- If you `return request(...)` without `await`, the caller still gets the same promise. The provided routes use that shorter form.

---

## 6. Route reference

All routes are on the FastAPI server at `API_BASE`. `{username}` is the player's name (currently always `freshman`). PRD sections are in parentheses.

| `api.js` function | Method and path | Body | Response | Used by the page when… |
|---|---|---|---|---|
| `getItems()` — worked example, `fetch()` by hand | `GET /api/items` | — | item catalog (§5.6.2, FR-RTE-FAST-11) | page loads |
| `getLandmarks()` | `GET /api/map/landmarks` | — | starting map (FR-RTE-FAST-02) | page loads |
| `getEnemies()` | `GET /api/enemies` | — | enemy catalog (FR-RTE-FAST-12) | page loads |
| `startGame(username)` | `POST /api/game/start/{username}` | — | welcome message and starting room (§7.5) | page loads, **New game**, after graduating |
| **`getSession(username)`** — TODO 1, `fetch()` by hand | `GET /api/game/session/{username}` | — | player state (§7.5) | after almost every action, to refresh HP, credits and inventory |
| **`move(username, destinationNode)`** — TODO 2 | `POST /api/map/move/{username}` | `{"destinationNode": "..."}` | room (§7.3) | a **Paths from here** button |
| `collect(username, itemIds)` — optional stretch | `POST /api/items/collect/{username}` | `{"itemIds": ["..."]}` | `message`, `inventoryCount`, `chapelCredits` (§7.5) | **Pick up** / **Pick up all** |
| `useItem(username, itemId)` | `POST /api/items/use/{username}` | `{"itemId": "..."}` | `message`, `hp`, `inventoryCount` (§7.5) | **Use** on a consumable in the inventory |
| `dropItem(username, itemId)` | `POST /api/items/drop/{username}` | `{"itemId": "..."}` | `message`, `inventoryCount`, `roomItems` (§7.5) | **Drop** in the inventory |
| `combatStart(username)` | `POST /api/combat/start/{username}` | — | combat state with `outcome: "ongoing"` (§7.5) | **Start combat** |
| **`combatTurn(username, action, itemId)`** — TODO 3 | `POST /api/combat/turn/{username}` | `{"action": "..."}`, plus `"itemId"` for `"use_item"` | turn result with `outcome` (§7.4) | **Study / Attack**, **Use item**, **Flee** |
| `combatEnd(username)` | `POST /api/combat/end/{username}` | — | `message` (§7.5) | not used by the page yet |
| `graduate(username)` | `POST /api/game/graduate/{username}` | — | `message`, `graduated` (§7.5) | **Graduate** in Thurmond Hall |

### The combat `outcome` field

`combatTurn` and `combatStart` responses include `outcome`, which tells the page what to do next:

| `outcome` | Meaning | What the page does |
|---|---|---|
| `"ongoing"` | The fight continues. | Updates both HP bars and the last-turn message. |
| `"victory"` | The enemy is defeated. Its items were collected. | Closes the combat console, removes the enemy and collected items from the room. |
| `"fled"` | The player fled and lost `fleeCost` HP. | Closes the combat console and moves the player back to the previous room. |
| `"defeat"` | The player's HP reached 0. The server has already started a new game. | Shows the **Game over** screen, then puts the player on Bison Hill. |

---

## 7. Errors and troubleshooting

### How errors appear

A failed request becomes an `ApiError` with two fields:

- `status`: the HTTP status code, or `0` if there was no response at all.
- `detail`: a message for the player.

`app.js` catches these and shows `detail` in red in the Adventure log. The page doesn't crash. Try it: in TODO 2, a move that isn't allowed shows "Cannot move directly from …".

`request()` creates an `ApiError` for every kind of failure. A hand-written `fetch()` like your `getSession` creates one for error responses (step 3), but when the server can't be reached, `fetch()` throws the browser's own error instead. The page then shows "Something went wrong. Check the browser console.", and the Console says `Failed to fetch`. That's fine for this exercise. Handling it is one of the extra things `request()` does.

### Common problems

| What you see | Likely cause | Fix |
|---|---|---|
| "Can't reach the server at http://localhost:8000. Is uvicorn running?" | The server isn't running or is on another port. | Start uvicorn; check `API_BASE`. |
| `501 Not Implemented` with "Not implemented yet: FR-RTE-FAST-…" | Your backend still has the starter stub for that route. | Implement the route in your backend. This isn't an `api.js` problem. |
| "TODO 1: connect this to …" | That function still calls `notConnected(...)`. | Finish that TODO. |
| `404 Not Found` | Wrong path, a typo, a missing username, or your backend still uses `?username=` query parameters. | Compare the request URL in the Network tab with the table in §6 of this guide. |
| `400` with a message like `'destinationNode' is required` | A misspelled or missing field name in your body, such as `destination` instead of `destinationNode`. The server ignores fields it doesn't know, so it sees the real one as missing. | Check **Payload** in the Network tab. Field names must match the PRD exactly (`destinationNode`, `itemIds`, `itemId`, `action`). |
| `422 Unprocessable Entity` (newer Python versions say `Unprocessable Content`) | FastAPI couldn't read the body as a JSON object at all: a missing `Content-Type` header (common in the stretch exercise), a body that isn't `JSON.stringify`'d (the Payload shows `[object Object]`), or a bare string or list where an object is expected. | Check **Payload** and the request headers in the Network tab. |
| HP and credits show "undefined" | In a hand-written `fetch()`: missing `await` on `response.json()`. | `const data = await response.json();` |
| No error, but the header stays at "—" and the inventory never appears | In a hand-written `fetch()`: missing `return data`. | Return the data. |
| A 400 or 404 in the Network tab, and the log says "Something went wrong" instead of the server's message | In a hand-written `fetch()`: no `response.ok` check, so the error body was treated as real data. | Add step 3 from §5. |
| "Something went wrong. Check the browser console." with `Failed to fetch` in the Console | A hand-written `fetch()` couldn't reach the server (only `request()` turns this into a friendly message). | Start uvicorn; check `API_BASE`. |
| `405 Method Not Allowed` | GET where the route expects POST, or the reverse. | Check the method in §6. |
| A CORS error in the Console | The server doesn't allow requests from the page. | The backend needs FastAPI's `CORSMiddleware` (the reference backend allows all origins). |
| The page stays on "Loading campus…" | The very first requests failed. | Read the Adventure log message, then the Console. |
| HP or credits look wrong after an action | Usually a backend bug, not a UI bug. | Call the route by hand (for example `await GameApi.getSession("freshman")` in the Console) and compare with the PRD. |

### Using the Console to call routes directly

Every `api.js` function can be called from the DevTools Console, so you can test a route without clicking through the game:

```js
await GameApi.getItems()
await GameApi.startGame("freshman")
await GameApi.move("freshman", "mabee_library")
```

These calls change the game on the server, but the page doesn't redraw. **Reload before you click anything else.** Otherwise the page and the server disagree about where you are. For example, after a Console `move`, the **Flee** button would send you back to the wrong room.

---

## 8. What you'll see on the page

The page uses the five layout regions required by FR-UI-01:

| Region | Element | Contents |
|---|---|---|
| Header | `<header>` | Game title; player name; HP (shown as "Motivation") with a bar that turns red at 30% or below; Chapel Credits as a number and 8 dots; **Dark mode** toggle; **New game**. |
| Navigation | `<nav>` | **Paths from here**: one button per adjacent room, disabled during combat. **Campus map**: every landmark, with your location highlighted. |
| Main | `<main>` | The current room: name, description, a banner with the room's initials, items with **Pick up** buttons, the enemy card with **Start combat**, and the **Graduate** button in Thurmond Hall. Below it are the combat console (during a fight) and the Adventure log. |
| Aside | `<aside>` | Inventory cards with each item's type, description, **Use** (consumables only) and **Drop**. |
| Footer | `<footer>` | Course name and whether the page is using mock data or the live server. |

### Templates (FR-UI-03)

Pieces that appear many times, or only sometimes, are `<template>` elements in `index.html`. `app.js` copies them with `cloneNode` and fills them in:

| Template | Used for |
|---|---|
| `tpl-nav-item` | Each **Paths from here** button |
| `tpl-room-item` | Each item lying in the room |
| `tpl-inventory-item` | Each inventory card |
| `tpl-combat` | The combat console: both HP bars, the action buttons, the item picker and the last-turn message |
| `tpl-win` | The **You graduated!** screen, shown in a dialog |
| `tpl-gameover` | The **Game over** screen, shown in a dialog |

The win and game-over screens open in a `<dialog>` (modal). While a dialog is open, keyboard focus stays inside it, and Esc closes it.

### Game rules the page enforces visually

- Items in a room with an enemy can't be picked up. Their buttons are disabled, with a note saying who is guarding them (FR-INV-04).
- During combat, the **Paths from here** buttons and **Drop** are disabled (FR-CMB-03).
- In combat, the item picker only lists items that do something in that fight: consumables, and the enemy's weakness item.

---

## 9. How the page keeps track of the current room

No PRD route answers "what's in the room I'm standing in?" `GET /api/map/landmark/{id}` returns the room as it was at the **start** of the game, not your copy of it (FR-PROG-04). So `app.js` keeps its own copy of the current room and updates it from each response:

| After… | The room comes from… |
|---|---|
| Start or new game | the `location` in the `startGame` response |
| A move | the `move` response (the previous room is remembered too) |
| A pickup | the old room, minus what was collected. Vouchers always go; other items stay if you already had one. |
| A drop | `roomItems` in the `dropItem` response |
| A combat victory | the old room with no enemy and the collected items removed |
| Fleeing | the remembered previous room |
| Defeat | Bison Hill's starting contents, since a new game has begun |

You don't need to change this. It's here so you know why the page never calls a "get current room" route.

---

## 10. The mock backend

[`mock-api.js`](mock-api.js) runs when `USE_SERVER` is `false`. It's a small copy of the FastAPI game engine written in JavaScript. It holds its own copies of `landmarks.json`, `items.json` and `enemies.json`.

It follows the PRD rules, so you can use it to check how your server **should** behave:

- Moves must be to adjacent rooms; unknown rooms are 404; no moves during combat (FR-NAV-03, FR-CMB-03).
- Items can't be picked up while an enemy is in the room (FR-INV-04).
- Each Chapel Credit Voucher adds 1 credit and doesn't go into the inventory (FR-PROG-03).
- Enemy counterattack = max(1, enemy attack − defense). The Graduation Gown counts against every enemy; the Bison Pass only against the Parking Ticket Enforcer (FR-CMB-05).
- Fleeing always works, costs the enemy's `fleeCost` (10 HP), and returns you to the previous room.
- Winning a fight removes the enemy from your rooms and collects its items.
- At 0 HP the game is over, and a new game starts (FR-CMB-04).
- Each player has their own copy of every room (FR-PROG-04).
- Graduating requires Thurmond Hall, 8 Chapel Credits and the Diploma Application (FR-RTE-FAST-15).

**Choices the mock makes where the PRD doesn't say:**

- **Player attack damage** is a random 10–20 per hit, the same as the reference backend. (This is still an open question in the PRD.)
- **Using an item in combat:** a consumable restores HP, and the enemy then counterattacks. The enemy's weakness item (for example, the Study Guide against a Pop Quiz) adds its `effectValue` to a normal attack. Any other item is refused with a 400.
- **Picking up an item that isn't in the room** is refused with a 400.
- Every response is delayed **120 ms** to feel like a real network (under the PRD's 150 ms target).
- **Messages can be worded differently** from your server's. For example, the mock's flee message names the room you fled to, while the reference backend's names the enemy you fled from. Compare status codes and data, not message wording. After fleeing, the page always moves you to the room it remembers you came from, whichever backend answered.

The mock forgets everything when you reload the page.

---

## 11. Styling and dark mode

### Layout

- **The page** uses **CSS Grid** (`.app-shell`) with named areas: three columns on wide screens (navigation, main, inventory), two columns below 1080 px (inventory moves under the main area), and one column below 720 px.
- **Components** use **Flexbox**: the navigation list, the inventory grid, room items, combat buttons, header stats and the Chapel Credit dots.
- On narrow screens, regions stack in the same order as the HTML, so the Tab key order always matches what you see.

### Color variables

Every color is a CSS variable defined at the top of [`app.css`](app.css), such as `--bg`, `--surface`, `--text`, `--text-muted`, `--accent` (OBU green), `--gold`, `--danger` and `--focus`. Components only use the variables, never raw colors. That's how dark mode can switch every color at once.

### Dark mode

- By default, the page follows the operating system's light or dark setting.
- The **Dark mode** button overrides it. The choice is saved in the browser (`localStorage`, key `odyssey-theme`) and applied as `data-theme="dark"` or `data-theme="light"` on the `<html>` element.
- The button has `aria-pressed`, so screen readers announce whether dark mode is on, and it's highlighted when on.

### Changing colors

If you change a color, check its contrast against every background it's used on. Body text needs at least **4.5:1** (PRD §8). A browser contrast checker or DevTools' color picker will show the ratio. The current palette's lowest ratio is 5.4:1, in both themes.

---

## 12. Accessibility

The scaffold meets the PRD §8 accessibility requirements. Keep these working if you change anything:

| Requirement | How it's met |
|---|---|
| Keyboard navigable | Every control is a real `<button>` or `<select>`. A **Skip to main content** link appears first when you press Tab. |
| Logical focus order | Tab goes header → navigation → main → inventory → footer, matching the visual order at every screen width. |
| Focus moves with the action | After a move, focus goes to the room name. When a fight starts, it goes to **Study / Attack**. After a fight, back to the room name. In end-of-game dialogs, to the main button. |
| Visible focus rings | A 3 px `--focus` outline on every focused control (`:focus-visible`), in both themes. |
| Contrast ≥ 4.5:1 | Checked for every text/background pair in both themes. |
| Screen readers | Landmark elements and labeled sections. The Adventure log is a live region, so new entries are announced. Pick up, Use and Drop buttons have labels naming the item, such as "Pick up Study Guide". Decorative icons are hidden from screen readers. |
| Reduced motion | Bar and button animations turn off when the system's "reduce motion" setting is on. |

---

## 13. Manual test checklist

Run through these after each TODO, and again once all three are done with `USE_SERVER = true`. They follow the scenarios in PRD §7.6.

**Moving (TODO 2)**
- [ ] Bison Hill shows three paths: Raley Chapel, Geiger Center, Mabee Learning Center.
- [ ] Moving updates the room, the paths and the map highlight, and focus lands on the room name.
- [ ] A move that isn't allowed (from the Console) returns 400, and the message appears in the Adventure log.

**Items**
- [ ] In Mabee, **Pick up all** adds the Study Guide and Library Card to the inventory and raises Chapel Credits to 1.
- [ ] Items in a room with an enemy can't be picked up.
- [ ] Dropping an item puts it back in the room.

**Combat (TODO 3)**
- [ ] In Raley Chapel, **Start combat** opens the console, and the paths are disabled.
- [ ] In a fresh game with no defensive gear, each attack that doesn't win costs you 8 HP (the Procrastination Monster's attack). Gear such as the Graduation Gown reduces this.
- [ ] Winning removes the enemy, collects both vouchers (+2 credits) and closes the console.
- [ ] Fleeing costs 10 HP and returns you to the previous room.
- [ ] Using a Mug of Coffee in combat restores up to 20 HP and removes it from the inventory.
- [ ] Losing all HP shows **Game over**, then puts you on Bison Hill with 100 HP, 0 credits and an empty inventory.

**Session (TODO 1)**
- [ ] HP, credits and inventory in the header and sidebar match `await GameApi.getSession("freshman")` in the Console.
- [ ] With a deliberately misspelled path in `getSession` and uvicorn running, the Adventure log shows the server's "Not Found" message (§4, Step 3). Then fix the path.

**Graduation**
- [ ] With 8 credits and the Diploma Application in Thurmond Hall, **Graduate** shows the win screen, and **Play again** starts a new game.
- [ ] Graduating without them shows the reason in the Adventure log.

---

## 14. Known limitations

- **The player name is fixed** as `freshman`. Login and saved games come from the Node.js service in Milestones 7–8.
- **Reloading starts a new game** (the page calls `startGame` on load).
- **Room pictures** are placeholders showing the room's initials, because the `/assets/*.jpg` images don't exist yet.
- **`combatEnd` isn't used by the page.** Fights end through victory, fleeing or defeat.
- **The deep archives** behind the Library Card and the **Sermon Note-taking** challenge in the PRD aren't part of the game yet.
- **The page opened as a file** (`file://`) works with the provided backend's CORS settings. If your browser blocks it, serve the folder instead, for example with `python3 -m http.server 5500` from this folder, and open <http://localhost:5500>.
