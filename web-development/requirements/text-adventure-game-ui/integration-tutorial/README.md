# Integration Tutorial: Talking to a Server with `fetch()`

In Milestone 5 you connect the game page to your FastAPI server. Before you do that in the game, this tutorial teaches the same ideas on something much smaller: a **scoreboard** with three players and three routes.

You'll build it in six short steps. Each step adds one idea, and you'll see each one happen in your browser's DevTools.

| Step | You learn |
|---|---|
| 1 | What a request and a response look like, using the Console |
| 2 | `fetch()`, `await` and `response.json()`: your first GET |
| 3 | Why `fetch()` doesn't throw on a 404, and how to check `response.ok`. Putting a value in the URL path. |
| 4 | Sending data with a POST: method, header and JSON body |
| 5 | What happens when the server isn't running |
| 6 | Packaging all of that into one helper function, `request()` |

It takes about an hour. When you're done, the game's [`api.js`](../ui/api.js) will look familiar. The last section shows how each step maps to the Milestone 5 work.

---

## What's in this folder

| Folder | What it is |
|---|---|
| `server/` | A tiny FastAPI server, `main.py`. You don't change it, but read it: it's about 50 lines. |
| `start/` | The scoreboard page. **You edit `start/app.js`.** |
| `finished/` | The same page **after step 6**, when every function has been rewritten to use `request()`. Don't compare against it before then: your step 2–5 functions are supposed to look different. |

The server has three routes:

| Route | What it does | Errors |
|---|---|---|
| `GET /api/players` | Returns every player: `[{"username": "freshman", "points": 0}, ...]` | — |
| `GET /api/players/{username}` | Returns one player: `{"username": "senior", "points": 42}` | **404** `No player named '...'` |
| `POST /api/points/{username}` with the body `{"points": 5}` | Adds points to a player and returns the updated player | **404** for an unknown player; **400** `'points' must be a whole number` |

These follow the same rules as the game's routes: the username goes **in the URL path**, the data goes in a **JSON object body**, and every error comes back as `{"detail": "..."}`.

---

## Step 0: Set up

**1. Start the server.** Use the same Python environment you use for your game backend, since it already has FastAPI. From this folder:

```bash
cd server
uvicorn main:app --reload --port 8001
```

The tutorial uses port **8001** so it doesn't clash with your game server on 8000. If FastAPI isn't installed, run `pip install -r requirements.txt` first.

**2. Check that it works.** Open <http://localhost:8001/api/players> in your browser. You should see the three players as JSON. Also open <http://localhost:8001/docs>, FastAPI's built-in page for trying each route by hand.

**3. Open the page.** Open `start/index.html` in your browser (double-click it). Click **Load players**. You should see a red message:

> Step 2: getPlayers() isn't written yet.

That's expected. Writing that function is step 2.

**4. Open DevTools** with F12 (or Cmd+Option+I on a Mac). You'll use two tabs the whole time:

- **Console:** where you can type JavaScript, and where errors appear.
- **Network:** a list of every request the page sends, with what went out and what came back.

---

## Step 1: A request by hand, in the Console

Before you write any code in a file, try a request by typing it. Click the **Console** tab **on the scoreboard page** and type:

```js
const response = await fetch("http://localhost:8001/api/players")
```

Then type `response` and press Enter. You'll see a **Response** object. Expand it and find:

- `status: 200`: the HTTP status code. 200 means OK.
- `ok: true`: `true` for any status from 200 to 299.

Notice what's missing: **the players aren't in there.** `fetch()` gives you the response as soon as it starts arriving. Reading the body is a separate step:

```js
const data = await response.json()
data
```

Now `data` is a normal JavaScript array of player objects. Try `data[2].points`.

### What just happened

```mermaid
sequenceDiagram
    participant Page as Your page (JavaScript)
    participant Server as FastAPI :8001
    Page->>Server: GET /api/players
    Server-->>Page: 200 OK<br/>[{"username": "freshman", "points": 0}, ...]
    Note over Page: response.json() turns that text<br/>into a JavaScript array
```

**Why `await`?** A request takes time, because the server might be across the internet. `fetch()` doesn't make your page freeze while it waits. Instead it returns a **promise**, a value that arrives later. `await` means "pause here until the promise is ready, then give me the value." `response.json()` also returns a promise, because the body might still be arriving, so it needs `await` too.

Try leaving `await` out:

```js
fetch("http://localhost:8001/api/players")
```

The Console shows `Promise {<pending>}`: a promise, not a response.

**Now look at the Network tab.** Find the `players` request you just made and click it.

| Where | What you'll see |
|---|---|
| **Headers** | Request URL, Request Method (`GET`), Status Code (`200 OK`) |
| **Response** (or **Preview**) | The JSON the server sent back |

Get used to checking these. When something doesn't work, the Network tab almost always tells you why.

> **Why does this work from a page on your disk?** Your page and the server have different *origins*: a `file://` page vs. `http://localhost:8001`. Browsers only let a page read another origin's response if the server allows it. That rule is called **CORS**. The tutorial server allows every origin; see `CORSMiddleware` in `server/main.py`. Your game backend has CORS middleware too.

---

## Step 2: Your first `fetch()` in code: `getPlayers()`

Now put what you typed into `start/app.js`. Find `getPlayers()` and replace the `throw` line, so the function looks like this:

```js
// STEP 2: GET /api/players returns every player.
async function getPlayers() {
    const response = await fetch(`${API_BASE}/api/players`);   // 1. send the request
    const data = await response.json();                         // 2. read the JSON body
    return data;                                                // 3. hand it back
}
```

- **`async`** in front of the function lets you use `await` inside it. An `async` function always returns a promise. That's why the button code that calls it says `await getPlayers()`.
- **`` `${API_BASE}/api/players` ``** is a *template literal*: backticks, with `${...}` dropping a value into the string. `API_BASE` is defined at the top of the file.

Save the file, reload the page, and click **Load players**.

**Done when:** the three players appear in the list, and "Loaded 3 players." appears under Messages.

Then try this: leave out the `await` before `fetch(...)`, save, reload and click again. The red message says **response.json is not a function**. Without `await`, `response` is a promise, not a response, and a promise has no `.json()`. Put the `await` back.

---

## Step 3: When the server says no: `getPlayer(username)`

### 3a. Put the username in the path

Write `getPlayer()` the same way as step 2. The only new thing is that the URL includes the username:

```js
// STEP 3: GET /api/players/{username} returns one player.
async function getPlayer(username) {
    const response = await fetch(`${API_BASE}/api/players/${username}`);
    const data = await response.json();
    return data;
}
```

Reload and click **Look up** with `freshman`. You should see "freshman has 0 points."

### 3b. Now ask for a player who doesn't exist

Type `nobody` in the Username box and click **Look up**. You'll see:

> undefined has undefined points.

No error, just nonsense. Open the **Network** tab and click the request: the status is **404 Not Found**, and the response is:

```json
{"detail": "No player named 'nobody'"}
```

**This is the most important idea in the tutorial: `fetch()` does not throw an error for a 404, a 400 or a 500.** The server answered, so as far as `fetch()` is concerned the request worked. Your code took the error body `{"detail": ...}` and treated it like a player, which has no `username` or `points`.

You have to check the status yourself. Add step 3 of the four:

```js
async function getPlayer(username) {
    const response = await fetch(`${API_BASE}/api/players/${username}`);   // 1. send
    const data = await response.json();                                     // 2. read
    if (!response.ok) {                                                      // 3. check
        throw new Error(data.detail);
    }
    return data;                                                             // 4. return
}
```

`throw new Error(data.detail)` stops the function and hands the server's message to the button code, whose `catch` shows it in red.

**Done when:** looking up `nobody` shows **No player named 'nobody'** in red, and `senior` still works.

Go back and add the same `if (!response.ok)` check to `getPlayers()`. It's the same four steps every time: **send, read, check, return.**

### 3c. Encode what goes in the URL

Keep the `response.ok` check from 3b in place. Without it, every lookup below just says "undefined has undefined points" and you won't see the difference.

Some characters have a special meaning in a URL. For example, `?` starts the query string. Look up the username `who?`. The red message says:

> No player named 'who'

The `?` was lost, because the browser treated it as the start of a query string. The fix is `encodeURIComponent()`, which turns special characters into safe codes (`?` becomes `%3F`):

```js
const response = await fetch(`${API_BASE}/api/players/${encodeURIComponent(username)}`);
```

Look up `who?` again. Now the message is **No player named 'who?'**: the server got the real name. In the Network tab, the request URL ends in `who%3F`.

**Rule:** anything a user typed that goes into a URL goes through `encodeURIComponent()`.

---

## Step 4: Sending data: `addPoints(username, points)`

A GET only asks for something. To **change** something, this route uses **POST**, and the data travels in the request **body** as JSON. `fetch()` takes a second argument, an *options* object, that describes the request:

```js
// STEP 4: POST /api/points/{username} with the body {"points": 5}.
async function addPoints(username, points) {
    const response = await fetch(`${API_BASE}/api/points/${encodeURIComponent(username)}`, {
        method: "POST",                                     // not a GET this time
        headers: { "Content-Type": "application/json" },    // "the body is JSON"
        body: JSON.stringify({ points }),                   // the data, as JSON text
    });
    const data = await response.json();
    if (!response.ok) {
        throw new Error(data.detail);
    }
    return data;
}
```

- **`method: "POST"`**: without it, `fetch()` sends a GET.
- **`headers`**: `Content-Type: application/json` tells FastAPI how to read the body.
- **`body`**: the body has to be **text**. `JSON.stringify` turns the object `{ points: 5 }` into the text `{"points":5}`.
- **`{ points }`** is shorthand for `{ points: points }`: a property named `points` holding the value of the variable `points`.

Reload, then click **Add points** with `freshman` and `5`. You should see "freshman now has 5 points." on a freshly started server: 5 more than it had. Click again and it's 10. Click **Load players** to see the new total.

> The server keeps scores in memory. Restarting uvicorn puts every player back to their starting points (freshman 0, sophomore 15, senior 42). That's how this server is written, not a bug in your code.

In the Network tab, click the `freshman` POST request. The **Payload** tab shows `{"points":5}`: exactly what your code sent.

**Done when:** adding points works, and the Payload tab shows your JSON.

### Break it on purpose

Try each of these, and look at the Network tab each time. Put the code back after each one.

| Try | Status | Why |
|---|---|---|
| Points `2.5` | **400** `'points' must be a whole number` | The server checked the value and refused it. Your error handling shows its message. |
| Username `nobody` | **404** `No player named 'nobody'` | Same as step 3. |
| Points `-1`, or an empty box | **200**: it works | Not every odd input is an error. `-1` is a whole number, so the server subtracts 1. An empty number box becomes `Number("")`, which is `0`, so nothing changes. The server only checks that `points` is a whole number. |
| Delete the `headers` line | **422** | Without the header, the browser labels the body as plain text, so FastAPI won't read it as JSON. |
| Change `body` to `{ points }` (no `JSON.stringify`) | **422** | The body has to be text. The Payload tab shows `[object Object]`. |

For the two 422s, the red message is **`[object Object]`**, not a sentence. That's because FastAPI's 422 `detail` is a list of problems, not a string, so `new Error(...)` can't make a readable message from it. Look at the 422's **Response** in the Network tab to see the list. Step 6 handles this case.

---

## Step 5: When the server isn't there

So far the server has always answered, even if the answer was "no." Now **stop uvicorn** (Ctrl+C in its terminal) and click **Load players**. (Stopping the server also throws away the points you added in step 4; see the note there.)

The red message depends on your browser: `Failed to fetch` (Chrome and Edge), `NetworkError when attempting to fetch resource.` (Firefox) or `Load failed` (Safari). In the Network tab the request is red and has **no status code**.

**This is the one time `fetch()` itself throws:** when there's **no response at all**, because the server is off, the address is wrong, or CORS blocked it.

| What happened | Does `fetch()` throw? | How your code finds out |
|---|---|---|
| Server answered 200 | No | `response.ok` is `true` |
| Server answered 400, 404, 422, 500 | **No** | `response.ok` is `false`: your step-3 check |
| No answer at all | **Yes** | a `try`/`catch` around `fetch()` |

That browser message isn't very helpful to a user. Catch it and throw a clearer one. In `getPlayers()`:

```js
async function getPlayers() {
    let response;
    try {
        response = await fetch(`${API_BASE}/api/players`);
    } catch {
        throw new Error(`Can't reach the server at ${API_BASE}. Is uvicorn running?`);
    }
    const data = await response.json();
    if (!response.ok) {
        throw new Error(data.detail);
    }
    return data;
}
```

`response` is declared with `let` before the `try`, so it can be used after the `try` block ends.

**Done when:** with the server stopped, **Load players** shows "Can't reach the server at http://localhost:8001. Is uvicorn running?". Start uvicorn again before going on.

---

## Step 6: One helper for every request: `request()`

Look at your three functions. They repeat the same steps, and only `getPlayers()` has the friendly "can't reach the server" message. Copying all of that into every new route would be tedious and easy to get wrong.

Instead, write the steps **once**, in a helper. Add this above `getPlayers()`:

```js
// One helper that does every step of a request.
//   method: "GET" or "POST"
//   path:   the route, for example "/api/players"
//   body:   (optional) a JavaScript object to send as JSON
async function request(method, path, body) {
    const options = { method, headers: {} };
    if (body !== undefined) {
        options.headers["Content-Type"] = "application/json";
        options.body = JSON.stringify(body);
    }

    let response;
    try {
        response = await fetch(API_BASE + path, options);
    } catch {
        throw new Error(`Can't reach the server at ${API_BASE}. Is uvicorn running?`);
    }

    const data = await response.json();
    if (!response.ok) {
        const message = typeof data.detail === "string" ? data.detail : `${response.status} ${response.statusText}`;
        throw new Error(message);
    }
    return data;
}
```

Everything in it is something you've already done:

- **The first part** builds the `fetch()` options. The header and stringified body are only added **when there is a body**. A GET has none.
- **The `try`/`catch`** is step 5.
- **The `response.ok` check** is step 3, plus a fix for the step 4 problem: if `detail` isn't a string (a 422), it uses the status code and its name instead, such as `422 Unprocessable Entity`. The name comes from the server's Python version: Python 3.12 and earlier say "Unprocessable Entity", and Python 3.13 and later say "Unprocessable Content". Both mean the same thing.

Now each route is one line. Replace your three functions with:

```js
function getPlayers() {
    return request("GET", "/api/players");
}

function getPlayer(username) {
    return request("GET", `/api/players/${encodeURIComponent(username)}`);
}

function addPoints(username, points) {
    return request("POST", `/api/points/${encodeURIComponent(username)}`, { points });
}
```

They no longer need `async`, because they don't `await` anything themselves. They return `request()`'s promise, and the button code awaits it.

**Done when:** everything from steps 2–5 still works. Run all of these:

- [ ] **Load players** shows all three players.
- [ ] Looking up `senior` shows 42 points; `nobody` shows the 404 message in red.
- [ ] Adding 5 points to `freshman` works; adding `2.5` shows the 400 message.
- [ ] With uvicorn stopped, every button shows "Can't reach the server …".

Compare your file with [`finished/app.js`](finished/app.js).

---

## From the tutorial to the game

The game's [`ui/api.js`](../ui/api.js) is built from the same pieces. Here's where you'll meet each one in [README §4](../ui/README.md#4-your-assignment-connecting-to-fastapi):

| In this tutorial | In the game |
|---|---|
| Step 2, `getPlayers()`: send, read, return | The worked example `getItems()` (README §4, Step 2) |
| Step 3, `getPlayer(username)`: a path value, the `response.ok` check, `encodeURIComponent` | TODO 1, `getSession(username)`, written with `fetch()` by hand. The game calls `encodeURIComponent` through a small helper named `user()`. |
| Step 4, `addPoints()`: a POST by hand | The optional stretch: rewriting `collect()` with `fetch()` by hand |
| Step 5: no response at all | The "Can't reach the server … Is uvicorn running?" message in the game's `request()` |
| Step 6, `request()` and one-line routes | The game's `request()`, and TODOs 2 and 3 (`move`, `combatTurn`) |

### Don't copy this tutorial's `throw` into the game

The two pages read errors differently:

| | Throw | The page shows |
|---|---|---|
| This tutorial | `throw new Error(data.detail);` | `error.message` |
| The game | `throw new ApiError(response.status, data.detail);` | `error.detail` |

If you write `throw new Error(data.detail)` in the game's TODO 1, your status check is right but the Adventure log says **"Something went wrong. Check the browser console."** instead of the server's message. A plain `Error` has no `.detail`. In the game, throw an `ApiError`, the way the worked example `getItems()` does.

The same goes for `request()`: the game's `request()` is already written for you. Don't replace it with this tutorial's version. The game's version throws `ApiError` and also copes with error responses that have no JSON body.

### One more difference

- **The `USE_SERVER` switch.** The game can run on a fake backend (`mock-api.js`) or on your server. The tutorial only has the server. README §3 explains why the game uses one switch instead of a mix.

The tutorial shows the ideas, not the game's answers. The routes, field names and response shapes for the TODOs are in the game README §6 and the PRD.

---

## Quick reference

**The four steps of every request**

```js
const response = await fetch(url, options);   // 1. send (options only for POST)
const data = await response.json();           // 2. read the JSON body
if (!response.ok) throw new Error(...);       // 3. check the status
return data;                                  // 4. hand it back
```

**A POST's options**

```js
{
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ fieldName: value }),
}
```

**When something goes wrong, check the Network tab:**

| You see | It means |
|---|---|
| No status, request in red | The server isn't running, the address or port is wrong, or CORS blocked it |
| 404 | Wrong path, or the thing you asked for doesn't exist. Read the `detail`. |
| 400 | The server understood the request and refused it. Read the `detail`. |
| 422 ("Unprocessable Entity" or "Unprocessable Content") | FastAPI couldn't read your body: check **Payload** and the `Content-Type` header |
| 405 | Wrong method, such as GET where the route expects POST |
| "undefined" on the page | An error body treated as data: the `response.ok` check is missing |
| "... is not a function" | A missing `await`: you have a promise where you expected a value |
