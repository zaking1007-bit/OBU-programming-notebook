# FastAPI Authorization Tutorial: Using Your Token in the Game Engine

In Milestone 7 you built and studied the Node.js login service. It checks a password once and hands out a **JWT** (the wristband), and its `/api/sessions` routes refuse anyone without a valid one.

But the game itself doesn't run on Node. It runs on your **FastAPI** server, and right now FastAPI lets anyone play as anyone. In **Milestone 8** you close that hole: every FastAPI route that acts on one player will demand the same token Node handed out, and will check it **on its own**, without ever asking Node.

This tutorial assumes you finished the Milestone 7 authentication tutorial (`AUTHENTICATION.md`). It reuses its words (token, JWT, claim, signature, secret key, authentication, authorization) without explaining them again. If one is fuzzy, look it up in Part 12 of that tutorial.

**Version 1.1, 2026-11-15.** What changed in each version is in the [Revision History](#revision-history) at the end.

| When | Parts | What you'll do |
|---|---|---|
| **In class** (one 50-minute period) | 0–4 | Start both servers, see the hole, share the secret, check a Node token by hand in Python, and wire a "spy" dependency into your routes |
| **Milestone 8 work** | 5–8 | Turn the spy into the real check, run the tests, break it on purpose, try it with real servers, and check that your game page sends the token |
| Any time | 9 | Wrap up: status codes, limits, vocabulary and practice questions |

**The concepts in this tutorial are on the final exam.** The **Write down** questions and Part 9's Check Your Understanding questions are good practice.

### How each task works

The same four steps as the Milestone 7 tutorial:

- **Do:** run a command or change some code.
- **Predict:** before you run it, write down what you think will happen.
- **Check:** what you should see.
- **Write down:** a short question to answer in your notes.

### What you'll have when you're done (PRD FR-AUTH-05 and FR-INT-04)

- Every FastAPI route whose path ends in `/{username}` needs an `Authorization: Bearer <token>` header holding a JWT **for that same player**. Otherwise it answers `401` with `{"detail": "Valid authentication token required"}` and **changes nothing**.
- The catalog routes (`/`, `/api/map/landmarks`, `/api/map/landmark/{landmark_id}`, `/api/items`, `/api/enemies`) stay **public**. They're public because they hold no player's data (PRD FR-AUTH-05), not because of the shape of their URL.
- FastAPI checks the token with the same `JWT_SECRET` as Node, read from its own `.env`. FastAPI never sends a request to Node.
- The provided `tests/test_auth.py` passes, and your earlier tests still pass.
- Your game page sends the token with every request to a player route, and a `401` sends the player back to the login screen.

### Who does what in Milestone 8

| | What | Where it's described |
|---|---|---|
| **You write** | The token check in your FastAPI server: `.env`, `require_player`, `PLAYER_ONLY` on every player route, the test setup | This tutorial, Parts 2–5 |
| **You test** | Your FastAPI check (`pytest`, `curl`), and the page changes below | Parts 5–7; Part 8 and the Part 3 checklist of `M8_UI_AND_NODE_CHANGES.md` |
| **You explain** | Where the page adds the token and handles a `401`, and why the token goes to both servers | Part 8 |
| **Provided** | The page changes (login screen, sending the token, saves): from your instructor or an AI assistant. The Node.js update: from your instructor | `M8_UI_AND_NODE_CHANGES.md`, in the course materials at `web-development/requirements/text-adventure-game-ui/` |
| **Out of scope** | Loading a save back into FastAPI; making Node and FastAPI call each other | PRD FR-AUTH-04, §4 |

### Words this tutorial uses for routes

| Term | Meaning |
|---|---|
| **Player route** | A FastAPI route whose path ends in `/{username}`: it reads or changes one player's game. There are 10. A **player request** is a request to one of them |
| **Public route** | A FastAPI route that anyone may call without a token. In this project these are the catalog routes: `/`, `/api/map/landmarks`, `/api/map/landmark/{landmark_id}`, `/api/items` and `/api/enemies` |
| **Protected route** | Any route that refuses a request without a valid token. After this milestone, every player route is protected, and so is every Node `/api/sessions` route |

---

## Before You Start: Prerequisites

| You need | How to check |
|---|---|
| Your **Node.js server from Milestone 7** in `backend/node`, with a real `JWT_SECRET` in `backend/node/.env`, and the Node.js update your instructor pushed for M8 pulled (`M8_UI_AND_NODE_CHANGES.md` Part 1) | `npm start` prints `Node.js Backend running on port 3000` and **no** `WARNING` line |
| The two users from Milestone 7, `bison42` and `eagle7`, both with password `password123` | Part 0 re-registers them if they're missing |
| Your **FastAPI server** from Milestones 1–6 in `backend/fastapi`, with its **virtual environment** | `uvicorn main:app --reload` starts it; `pytest` runs your tests |
| A Bash terminal (Git Bash on Windows), `curl`, and a browser with DevTools | Same as Milestone 7 |

A **virtual environment** ("venv") is the folder that holds the Python libraries for one project. You made it in Milestone 1. Activate it in every new terminal before running `python`, `pip`, `pytest` or `uvicorn` in `backend/fastapi`:

```bash
source .venv/bin/activate        # macOS / Linux
source .venv/Scripts/activate    # Windows (Git Bash)
```

(Use your venv's folder name if it isn't `.venv`. When it's active, your prompt starts with its name in parentheses.)

In this tutorial, `python` means the Python in your venv. If `python` isn't found on macOS, use `python3`.

---

## Part 0: Set Up

You'll use **three terminals** today. Give each one a job and keep it:

| Terminal | Folder | Runs |
|---|---|---|
| **Node terminal** | `backend/node` | `npm start` (leave it running) |
| **FastAPI terminal** | `backend/fastapi`, venv active | `uvicorn main:app --reload` (leave it running) |
| **Client terminal** | `backend/fastapi`, venv active | `curl`, `python` and `pytest` commands |

### Task 0.1: Start both servers

**Do:** in the Node terminal:

```bash
cd backend/node
npm start
```

In the FastAPI terminal:

```bash
cd backend/fastapi
source .venv/bin/activate     # or .venv/Scripts/activate on Windows
uvicorn main:app --reload
```

**Check:** Node prints `Node.js Backend running on port 3000`. uvicorn prints `Uvicorn running on http://127.0.0.1:8000`. (`127.0.0.1` is the number form of `localhost`.)

`--reload` makes uvicorn restart by itself whenever you save a `.py` file. It does **not** notice changes to `.env`. After you change `.env`, stop uvicorn with **Ctrl+C** and start it again.

### Task 0.2: Get a token for each player

**Do:** in the client terminal, make sure both users exist. (If a user already exists you'll get `409 Conflict`. That's fine.)

```bash
curl -X POST http://localhost:3000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"bison42","password":"password123","email":"bison42@okbu.edu"}'

curl -X POST http://localhost:3000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"eagle7","password":"password123","email":"eagle7@okbu.edu"}'
```

Then log in as both and keep each token in a shell variable. This is the Milestone 7 Task 4.1 one-liner, run twice:

```bash
TOKEN=$(curl -s -X POST http://localhost:3000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"bison42","password":"password123"}' \
  | node -pe 'JSON.parse(require("fs").readFileSync(0)).token')

EAGLE_TOKEN=$(curl -s -X POST http://localhost:3000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"eagle7","password":"password123"}' \
  | node -pe 'JSON.parse(require("fs").readFileSync(0)).token')

export TOKEN EAGLE_TOKEN
echo $TOKEN
echo $EAGLE_TOKEN
```

`export` hands the two variables to programs you start from this terminal, such as `python`. You'll use that in Part 3.

**Check:** both `echo` lines print a long string starting with `eyJ`, and the two strings are different.

> Shell variables last only as long as the terminal. If you close the client terminal, run Task 0.2 again.

### Task 0.3: Find out what your `main.py` already has

Depending on when you started your FastAPI project, your `main.py` may already have some of the pieces this tutorial adds. The course starter added them as placeholders that do nothing yet.

**Do:** in the client terminal:

```bash
grep -n -e "load_dotenv" -e "JWT_SECRET" -e "def require_player" -e "PLAYER_ONLY" main.py
grep -n -e "require_player" -e "skip_token_check" tests/conftest.py
ls tests/test_auth.py .env.example
```

(`grep -n` prints each line that contains one of the `-e` patterns, with its line number. No output means none of them are there.)

Write down which ones you found. Each part below tells you what to do if you already have that piece. Usually it's "read it, don't add it twice."

---

## Part 1: The Hole

### Task 1.1: Play as someone else

**Do:** with **no token at all**, start a game for `eagle7` and move them:

```bash
curl -X POST http://localhost:8000/api/game/start/eagle7

curl -X POST http://localhost:8000/api/map/move/eagle7 \
  -H "Content-Type: application/json" \
  -d '{"destinationNode": "mabee_library"}'
```

**Check:** both answer `200`. You moved eagle7's character, and nobody asked who you were.

(If your `main.py` already had a `require_player` placeholder, this still works: the placeholder allows everything until you fill it in.)

**Write down:** name two things a classmate could do to your game if they knew your username. Which FastAPI routes would they use?

### Two questions, two servers

Remember the two questions from Milestone 7:

| Question | Name | Who answers it today |
|---|---|---|
| **Who are you?** | **Authentication** | Node, once, at login. The answer is the token |
| **Are you allowed to do this?** | **Authorization** | Node, on `/api/sessions`. **Nobody**, on FastAPI |

Milestone 8 adds the second question to FastAPI: "does this request carry a genuine token, and is it **for the player in the URL**?"

### Two ways to close the hole

1. **FastAPI asks Node.** On every request, FastAPI sends the token to Node's `GET /api/auth/verify/:token` and trusts the answer.
2. **FastAPI checks the token itself.** A JWT carries its own proof: a signature that only someone with `JWT_SECRET` could have made. Give FastAPI the same secret, and it can check the signature with no help from Node.

| | Option 1: ask Node | Option 2: check it yourself |
|---|---|---|
| Extra network request per game action | **Yes**, every move, every attack | No |
| Works if Node is down | No: no Node, no game | **Yes** |
| Token ends up in a URL (and in logs) | Yes (`/verify/:token`) | No |
| FastAPI needs the secret | No | **Yes** |

The project uses **option 2** (PRD FR-AUTH-05). This is one of the main reasons JWTs exist: one service **issues** tokens, and any number of other services can **check** them on their own.

```mermaid
flowchart LR
    B["Browser<br/>(holds the token)"] -->|"1. login"| N["Node :3000<br/>signs the token"]
    N -->|"2. token"| B
    B -->|"3. move, fight...<br/>Authorization: Bearer token"| F["FastAPI :8000<br/>checks the token"]
    N -.-|"same JWT_SECRET<br/>(a setting, not a connection)"| F
```

There's still no arrow between Node and FastAPI. The dotted line is a shared **setting**: the same secret in two `.env` files.

> **What a token does and doesn't prove.** A JWT's payload holds a **claim**, such as `"username": "bison42"`. Anyone can write that claim. FastAPI trusts it only **after** verifying the signature, which proves the claim was signed with `JWT_SECRET` and hasn't changed. Even then, it proves "Node logged in bison42 and issued this token," not "the person sending it is bison42." It's a **bearer** token: whoever holds a copy can use it until it expires. That's why tokens must be kept secret, in transit (HTTPS) and in the browser.

---

## Part 2: Share the Secret

### Task 2.1: Copy the secret into FastAPI's `.env`

**Do:** open `backend/node/.env`. Copy the whole `JWT_SECRET=...` line. Create a new file, `backend/fastapi/.env`, and paste it in, so the two values match **character for character**:

```env
JWT_SECRET=3f9c0a...the same 128 hex characters as backend/node/.env...
```

If you don't already have `backend/fastapi/.env.example`, create it too. This one holds a **placeholder**, not the real secret:

```env
# Settings for the FastAPI game server. Copy this file to .env (never commit .env).

# Must be EXACTLY the same as JWT_SECRET in backend/node/.env, or FastAPI will
# reject every token the Node.js service hands out (PRD FR-AUTH-05).
JWT_SECRET=paste-the-same-secret-as-backend-node-.env-here
```

**Do:** run `git status`.

**Check:** `.env.example` can appear, but `.env` must **not**. Your repository's `.gitignore` ignores it. If `.env` does appear, stop and ask your instructor before you commit anything.

**Write down:** `.env.example` gets committed and `.env` doesn't. What is each one for?

### Task 2.2: Install the libraries

**Do:** in the client terminal (venv active):

```bash
python -m pip install python-jose python-dotenv
```

Make sure both are in `requirements.txt` (`python-jose` may already be there):

```
python-jose==3.3.0
python-dotenv==1.0.1
```

| Python library | Does what | The Node library you used for the same job |
|---|---|---|
| **python-jose** | Makes and checks JWTs | `jsonwebtoken` |
| **python-dotenv** | Reads `.env` into `os.environ` | `dotenv` |

### Task 2.3: Load the secret in `main.py`

**If Task 0.3 found `load_dotenv` and `JWT_SECRET` in your `main.py`,** the imports and the `load_dotenv` line are already there. Your file probably reads the secret with a **fallback** (`os.environ.get("JWT_SECRET", "obu-campus-adventure-secret-key-2024")`) and only prints a warning when `.env` is missing. **Replace** that part with the version below, which refuses to start instead.

**Do:** add these imports at the top of `main.py`, merging them with the imports you already have (don't import `FastAPI` twice):

```python
from fastapi import Body, Depends, FastAPI, Header, HTTPException
from dotenv import load_dotenv
from jose import JWTError, jwt
import os
```

Then, just after `app = FastAPI(...)`, add:

```python
# The secret that signs tokens. It must match JWT_SECRET in the Node.js
# service's .env, or every token Node hands out will fail here.
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))
JWT_SECRET = os.environ.get("JWT_SECRET")
if not JWT_SECRET:
    raise RuntimeError(
        "JWT_SECRET is not set. Copy .env.example to .env and paste in the same "
        "JWT_SECRET as backend/node/.env."
    )
```

Line by line:

- `load_dotenv(...)` reads `.env` and puts each `NAME=value` into `os.environ`, the dictionary of **environment variables**. It doesn't replace a variable that's already set; Part 5 uses that.
- `os.path.dirname(os.path.abspath(__file__))` is the folder `main.py` is in, so `.env` is found no matter which folder you start uvicorn from.
- `os.environ.get("JWT_SECRET")` reads the secret. It gives `None` if there isn't one; `if not JWT_SECRET` also catches an empty `JWT_SECRET=` line.
- `raise RuntimeError(...)` stops the server before it starts. That's called **failing closed**: with no secret, the server refuses to run at all, rather than running with a weak one.

**Why not a fallback?** A fallback secret written in the code is a secret everyone who reads the code knows. Milestone 7's Task 7.2 showed what that means: anyone who knows the secret can sign tokens. A server that keeps running with that secret looks like it works, so the mistake is easy to miss. A server that won't start can't be missed. Node's `server.js` refuses to start without `JWT_SECRET` the same way. (The tests still run: `conftest.py` sets `JWT_SECRET` before importing `main`, Task 4.4.)

**Do:** save. uvicorn restarts by itself.

**Check:** uvicorn starts normally. If it stops with `RuntimeError: JWT_SECRET is not set`, `.env` is missing, misnamed (`.env.txt` on Windows), in the wrong folder, or has nothing after `JWT_SECRET=`.

**Predict, then do:** rename `.env` to `env.bak` and restart uvicorn. What happens? Rename it back and restart.

---

## Part 3: Check a Node Token by Hand in Python

Before you put the check into FastAPI, try it yourself in the **Python REPL** (Read-Eval-Print Loop: type a line of Python, press Enter, see the result).

**Do:** in the client terminal, from `backend/fastapi` with the venv active, start Python:

```bash
python
```

The prompt changes to `>>>`. Paste these lines:

```python
import os, time
from dotenv import load_dotenv
from jose import jwt, JWTError

load_dotenv(".env")
secret = os.environ["JWT_SECRET"]
token = os.environ["TOKEN"]          # bison42's token from Task 0.2
eagle_token = os.environ["EAGLE_TOKEN"]
```

**Check:** no errors. A `KeyError: 'TOKEN'` means you didn't `export` the variables in Task 0.2 in **this** terminal. Type `exit()`, run Task 0.2 again, and restart `python`.

### Task 3.1: Read the token without the secret

```python
jwt.get_unverified_header(token)
jwt.get_unverified_claims(token)
```

**Check:** `{'alg': 'HS256', 'typ': 'JWT'}` and `{'username': 'bison42', 'iat': ..., 'exp': ...}`.

You just read the token with **no secret at all**. Milestone 7 Part 5 showed why: the header and payload are only Base64URL-**encoded**, not encrypted. "Unverified" is the warning in the function name: these functions **don't check the signature**, so a forged token reads just as nicely.

**Write down:** why must FastAPI never decide who the player is with `get_unverified_claims`?

### Task 3.2: Verify it with the secret

```python
jwt.decode(token, secret, algorithms=["HS256"])
```

**Check:** the same payload, `{'username': 'bison42', 'iat': ..., 'exp': ...}`.

`jwt.decode` is Python's version of Node's `jwt.verify`. It:

1. recomputes the signature from the header and payload with `secret`, and compares it with the token's signature;
2. checks that `exp` is still in the future;
3. if both pass, returns the payload as a Python dictionary.

Stop and think about what just happened. **Node** made this token. **Python** has never talked to Node. Yet Python just proved the token is genuine, because it has the one thing it needed: the same secret.

### Task 3.3: Make it fail three ways

**Predict:** for each line, will `decode` return the payload or raise an error? If it raises one, what will the message say?

```python
jwt.decode(token, "guess", algorithms=["HS256"])          # 1. wrong secret
jwt.decode(token + "x", secret, algorithms=["HS256"])     # 2. one character added to the signature

now = int(time.time())
old = jwt.encode({"username": "bison42", "iat": now - 120, "exp": now - 60}, secret, algorithm="HS256")
jwt.decode(old, secret, algorithms=["HS256"])             # 3. expired a minute ago
```

**Check:**

| # | Error | Message |
|---|---|---|
| 1 | `JWTError` | `Signature verification failed.` |
| 2 | `JWTError` | `Signature verification failed.` |
| 3 | `ExpiredSignatureError` | `Signature has expired.` |

`ExpiredSignatureError` is a **kind of** `JWTError` (a **subclass**), so `except JWTError:` catches all three. That's why one `except` is enough in `require_player`. You can check it:

```python
from jose import ExpiredSignatureError
issubclass(ExpiredSignatureError, JWTError)
```

**Write down:** in #3 you **made** a token with `jwt.encode`. What did you need to make it? Keep that answer for the next task.

### Task 3.4: You hold the master key

You just signed a token in Python. Can you sign one Node will believe?

**Do:** still in Python, make a token for **eagle7**, signed with the secret from FastAPI's `.env`:

```python
now = int(time.time())
print(jwt.encode({"username": "eagle7", "iat": now, "exp": now + 3600}, secret, algorithm="HS256"))
```

Copy the printed token. Open a **fourth** terminal (or type `exit()` and come back later) and use it on **Node's** protected route:

```bash
curl http://localhost:3000/api/sessions/eagle7 -H "Authorization: Bearer PASTE-IT-HERE"
```

**Check:** `200` and eagle7's save. You never typed eagle7's password. Node can't tell your token from one it made itself.

This isn't a bug in your code. It's what a **shared secret** means: **anyone who can check tokens with it can also make them.** Once FastAPI holds `JWT_SECRET`, Node and FastAPI are **one trust boundary**: if an attacker steals the secret from **either** `.env`, they can be anyone on **both** servers. The PRD says this in FR-AUTH-05, and Part 9 explains how big systems avoid it.

**Write down:** your project now has two copies of the master key. Name both places it lives, and one rule that protects both.

### Task 3.5: Why `algorithms=["HS256"]`? (optional)

A JWT's header names its own signing method (`"alg": "HS256"`). Some early JWT libraries simply believed the header. An attacker could send a token whose header said `"alg": "none"` ("no signature needed"), with no signature at all, and get in as anyone.

**Do:** build such a token by hand and try it:

```python
import base64, json
b64 = lambda d: base64.urlsafe_b64encode(json.dumps(d).encode()).rstrip(b"=").decode()
none_token = b64({"alg": "none", "typ": "JWT"}) + "." + b64({"username": "eagle7", "exp": 9999999999}) + "."
jwt.decode(none_token, secret, algorithms=["HS256"])
```

**Check:** `JWTError: The specified alg value is not allowed`. `algorithms=["HS256"]` is a list of the **only** methods you'll accept. The server decides, not the token. Always pass it.

Type `exit()` to leave Python.

---

## Part 4: Dependencies: Code That Runs Before Your Route

You need the same check in front of **10 routes**. In Node, the check was a `verifyToken` call plus an `if` copied into every route, and in Milestone 7 Task 8.1 you saw what happens when one copy is wrong. FastAPI has a better tool for this.

### What a dependency is

A **dependency** is a function FastAPI runs **before** a route function. You attach it in the route's decorator:

```python
@app.post("/api/map/move/{username}", dependencies=[Depends(require_player)])
async def move_to_room(username: str, request: dict = Body(...)):
    ...
```

- `Depends(require_player)` means "before this route runs, call `require_player`."
- If the dependency **returns**, FastAPI goes on and runs the route.
- If the dependency **raises an `HTTPException`**, FastAPI sends that error as the response and **the route never runs**. Nothing in the route can change the game, so a refused request changes nothing.

```mermaid
sequenceDiagram
    participant C as Client
    participant FA as FastAPI
    participant D as require_player
    participant R as move_to_room

    C->>FA: POST /api/map/move/bison42
    FA->>D: username="bison42", authorization="Bearer ..."
    alt the token is fine
        D-->>FA: returns
        FA->>R: run the route
        R-->>C: 200 + the room
    else anything is wrong
        D-->>FA: raise HTTPException(401)
        FA-->>C: 401 {"detail": "Valid authentication token required"}
        Note over R: never runs
    end
```

### How FastAPI fills in a dependency's parameters

FastAPI looks at each parameter of `require_player` and fills it from the request, the same way it fills a route's parameters:

```python
def require_player(username: str, authorization: str = Header(default="")):
```

| Parameter | Where FastAPI gets it | Why |
|---|---|---|
| `username: str` | The `{username}` in the URL path | Its name matches `{username}` in the route's path |
| `authorization: str = Header(default="")` | The request's `Authorization` header | `Header(...)` means "read a header with this name." `default=""` is the value when there's no such header |

(Header names aren't case-sensitive, and FastAPI turns `_` in a parameter name into `-` in the header name. So `user_agent: str = Header()` would read `User-Agent`.)

### Task 4.1: Wire in a spy

You'll build `require_player` in two steps. First, a **spy** that only prints what it's given and lets everyone in. Then, in Part 5, the real check. Wiring first means you can see that the dependency runs before you trust it to protect anything.

**Do:** if your `main.py` **doesn't** have `require_player` yet, add this after the `JWT_SECRET` code from Task 2.3. If it **does** (Task 0.3), replace the body of yours with the two lines below:

```python
def require_player(username: str, authorization: str = Header(default="")):
    """FR-AUTH-05: allow the request only if it carries a valid JWT for {username}."""
    # SPY (Task 4.1): print what FastAPI passed in, and let everyone in.
    print(f"require_player: username={username!r} authorization={authorization[:20]!r}")
```

(`!r` prints the value with quotes, so an empty string shows as `''`. `authorization[:20]` is the first 20 characters, enough to see `Bearer eyJ...` without filling your screen.)

Below it, unless Task 0.3 found it already:

```python
# Add to a route as dependencies=PLAYER_ONLY to protect it
PLAYER_ONLY = [Depends(require_player)]
```

`PLAYER_ONLY` is just a name for a one-item list, so every player route can say the same short thing.

### Task 4.2: Protect the 10 player routes

**Do:** add `dependencies=PLAYER_ONLY` to the decorator of **every route whose path ends in `/{username}`**, and **only** those. For example:

```python
@app.post("/api/map/move/{username}", dependencies=PLAYER_ONLY)
async def move_to_room(username: str, request: dict = Body(...)):
```

Don't change the route functions themselves.

Use this list. Tick each one as you do it:

| # | Route | FR | Protect? |
|---|---|---|---|
| 1 | `GET /api/game/session/{username}` | FAST-04 | ✅ |
| 2 | `POST /api/map/move/{username}` | FAST-05 | ✅ |
| 3 | `POST /api/combat/start/{username}` | FAST-06 | ✅ |
| 4 | `POST /api/combat/turn/{username}` | FAST-07 | ✅ |
| 5 | `POST /api/combat/end/{username}` | FAST-08 | ✅ |
| 6 | `POST /api/game/start/{username}` | FAST-09 | ✅ |
| 7 | `POST /api/items/collect/{username}` | FAST-10 | ✅ |
| 8 | `POST /api/items/drop/{username}` | FAST-13 | ✅ |
| 9 | `POST /api/items/use/{username}` | FAST-14 | ✅ |
| 10 | `POST /api/game/graduate/{username}` | FAST-15 | ✅ |
| — | `GET /`, `GET /api/map/landmarks`, `GET /api/map/landmark/{landmark_id}`, `GET /api/items`, `GET /api/enemies` | FAST-01, 02, 03, 11, 12 | **No**: public |

**Do:** count them:

```bash
grep -c "dependencies=PLAYER_ONLY" main.py
```

**Check:** `10`.

**Write down:** `GET /api/map/landmark/{landmark_id}` has a path parameter too. Why does it stay public?

### Task 4.3: Watch the spy

**Do:** in the client terminal, send one request with a token and one without, and watch the **FastAPI terminal** after each:

```bash
curl -X POST http://localhost:8000/api/game/start/bison42 -H "Authorization: Bearer $TOKEN"
curl -X POST http://localhost:8000/api/game/start/bison42
curl http://localhost:8000/api/items
```

**Check:** the FastAPI terminal prints

```
require_player: username='bison42' authorization='Bearer eyJhbGciOiJIU'
require_player: username='bison42' authorization=''
```

and **nothing** for `/api/items`, because it has no dependency. All three requests still answer `200`: the spy lets everyone in.

**Do:** open `http://localhost:8000/docs` in your browser and expand `POST /api/game/start/{username}`.

**Check:** under **Parameters** there's now an `authorization` box (marked **header**) next to `username` (marked **path**). FastAPI's docs page found the parameter in your dependency by itself.

### Task 4.4: Get your existing tests ready

In Part 5 the real check will refuse every request without a valid token. Your existing tests from Milestones 1–6 call player routes **without** tokens, so they'd all fail with `401`. Fix that now, while the spy still lets everything through.

**If Task 0.3 found `skip_token_check` in your `tests/conftest.py`, read it and skip to Task 4.5.**

**Do:** in `tests/conftest.py`, set a test secret **before** the line that imports `main`, and import `require_player` along with `app`:

```python
# A known secret for the tests, set before main.py reads it (FR-AUTH-05)
os.environ["JWT_SECRET"] = "test-secret"

from main import app, require_player
```

Then add this fixture:

```python
@pytest.fixture(autouse=True)
def skip_token_check(request):
    """
    Let the game-logic tests call player routes without a token.

    FastAPI's dependency_overrides swaps require_player for a function that
    allows everything. Tests marked @pytest.mark.auth (tests/test_auth.py)
    keep the real token check.
    """
    if request.node.get_closest_marker("auth"):
        yield
        return
    app.dependency_overrides[require_player] = lambda: None
    yield
    app.dependency_overrides.pop(require_player, None)
```

How it works:

- `autouse=True` means pytest runs this fixture around **every** test, without the test asking for it.
- `app.dependency_overrides` is FastAPI's built-in way to swap a dependency in tests. Here it swaps `require_player` for `lambda: None`, a function that does nothing, so every request is allowed.
- Tests marked `auth` skip the swap and get the **real** check. That's how `test_auth.py` tests your real code while your game tests ignore tokens.
- Why set `JWT_SECRET` before importing `main`? `main.py` reads the secret once, when it's imported. `load_dotenv` doesn't replace a variable that's already set, so the tests use `"test-secret"` instead of your real secret. `test_auth.py` signs its tokens with `"test-secret"` too.

**Do:** in `pytest.ini`, add the `auth` marker to the `markers =` list, and a `filterwarnings` setting that hides a warning from inside the `python-jose` library (it's not your code):

```ini
markers =
    ...your existing markers...
    auth: tests that keep the real JWT check (tests/test_auth.py)

filterwarnings =
    ignore:datetime.datetime.utcnow:DeprecationWarning:jose
```

### Task 4.5: Copy in the auth tests and run everything

**Do:** if `tests/test_auth.py` isn't there yet, copy it from the course materials:

```
web-development/requirements/text-adventure-game-ui/backend/fastapi/tests/test_auth.py
```

into your own `backend/fastapi/tests/`. If you already have one, compare its first lines with the course copy and use the course copy if they differ (an older version had 32 tests; the current one has 86).

**Predict:** the spy lets everyone in. Which tests in `test_auth.py` will pass now, and which will fail?

**Do:**

```bash
pytest
```

**Check:** your **old** tests pass exactly as before. In `test_auth.py`, the public-route and valid-token tests pass, and all **70** `test_bad_token_is_refused_and_changes_nothing` tests **fail** (each one expected `401` and got `200`). That's the right result for a spy: it lets bad tokens in. Part 5 turns those 70 red tests green.

---

## Part 5: Write the Real Check

### Task 5.1: Turn the spy into `require_player`

You've done every piece of this already. Node's version (Milestone 7 Task 6.2) and Part 3's REPL session have all four checks. Here they are side by side:

| Step | Node: `verifyToken` + the guard in `sessions.js` | FastAPI: `require_player` |
|---|---|---|
| Read the header | `req.headers.authorization` | `authorization: str = Header(default="")` |
| Must start with `Bearer ` | `!authHeader.startsWith('Bearer ')` | `not authorization.startswith("Bearer ")` |
| Cut off `Bearer ` | `authHeader.substring(7)` | `authorization[len("Bearer "):]` |
| Check signature and expiry | `jwt.verify(token, JWT_SECRET)` | `jwt.decode(token, JWT_SECRET, algorithms=["HS256"])` |
| A bad token | `catch (error)` → `return null` | `except JWTError:` → raise a 401 |
| Wrong player | `decoded.username !== username` | `payload.get("username") != username` |
| Refuse | `return res.status(401).json({...})` | `raise HTTPException(status_code=401, detail="...")` |
| Put the check in front of a route | Copy the guard into each route | `dependencies=PLAYER_ONLY` on each route |

The four checks answer the two questions from Part 1:

| Checks | Question | Name |
|---|---|---|
| 1–3: a `Bearer ` header, a valid signature, an unexpired `exp` | Is this a genuine token, and whose username does it claim? | **Authentication** |
| 4: the token's `username` equals the `{username}` in the URL | Is that user allowed to act on **this** player's game? | **Authorization** |

A request can pass authentication and still fail authorization: bison42's genuine token on eagle7's game (Task 6.1 shows what happens without check 4).

**Do:** replace the spy's `print` line with the real check. Here's the outline:

```python
def require_player(username: str, authorization: str = Header(default="")):
    """FR-AUTH-05: allow the request only if it carries a valid JWT for {username}."""
    # TODO 1: if authorization doesn't start with "Bearer ", raise a 401
    # TODO 2: token = everything after "Bearer "
    # TODO 3: payload = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
    #         inside try/except JWTError; on JWTError, raise a 401
    # TODO 4: if payload.get("username") != username, raise a 401
```

Every 401 is the same line:

```python
raise HTTPException(status_code=401, detail="Valid authentication token required")
```

Return nothing when everything checks out. The route then runs.

Three details matter:

- **`raise`, not `return`.** A dependency listed in `dependencies=` can't stop the route by returning something; FastAPI ignores the return value. Only raising stops it.
- **`payload.get("username")`, not `payload["username"]`.** A genuine token with no `username` claim would make `payload["username"]` raise a `KeyError`, and FastAPI would answer `500 Internal Server Error`. `.get` returns `None` instead, which never equals a username, so you get the `401` you want.
- **The same message for every failure.** Like Node, FastAPI doesn't tell the client *which* check failed. A client trying to break in learns nothing from the difference.

<details>
<summary>One way to write it (try it yourself first)</summary>

```python
def require_player(username: str, authorization: str = Header(default="")):
    """FR-AUTH-05: allow the request only if it carries a valid JWT for {username}."""
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Valid authentication token required")

    token = authorization[len("Bearer "):]
    try:
        # Checks the signature with JWT_SECRET and that exp is in the future
        payload = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
    except JWTError:  # forged, changed, expired or garbled
        raise HTTPException(status_code=401, detail="Valid authentication token required")

    # Authorization: a genuine token for someone else is still refused
    if payload.get("username") != username:
        raise HTTPException(status_code=401, detail="Valid authentication token required")
```

</details>

The whole decision, as a picture. It's the same flowchart as Node's in Milestone 7, which is the point:

```mermaid
flowchart TD
    R["Request to a /{username} route"] --> A{"Authorization header<br/>starts with 'Bearer '?"}
    A -->|no| X1["401"]
    A -->|yes| SIG{"jwt.decode: signature<br/>matches JWT_SECRET?"}
    SIG -->|"no: forged, changed, garbled"| X2["401"]
    SIG -->|yes| EXP{"exp still in<br/>the future?"}
    EXP -->|"no: expired"| X3["401"]
    EXP -->|yes| U{"payload username<br/>== {username} in the URL?"}
    U -->|"no: another player"| X4["401"]
    U -->|yes| OK["Run the route"]
```

### Task 5.2: Run the tests

**Do:**

```bash
pytest
```

**Check:** everything passes: all your old tests and all 86 tests in `test_auth.py`.

If some `test_auth.py` tests fail, read the test name. Each one says which route and which bad token, for example:

```
test_bad_token_is_refused_and_changes_nothing[post-/api/items/use/{u}-body8-expired]
```

means "the use route, with an expired token." Common causes:

| Symptom | Likely cause |
|---|---|
| All 7 bad-token tests for **one** route fail | That route is missing `dependencies=PLAYER_ONLY` |
| A route's tests fail with `404` instead of `401` | That route doesn't exist yet. It's missing from an earlier milestone, not a token problem |
| Only the `another player` tests fail | TODO 4 (the username check) is missing or compares the wrong things |
| Only the `no Bearer prefix` tests fail | TODO 1 is missing, or TODO 2 cuts off the wrong number of characters |
| Every test in the file fails with `401`, including the valid-token ones | `conftest.py` doesn't set `JWT_SECRET = "test-secret"` **before** importing `main` |
| Your **old** tests fail with `401` | The `skip_token_check` fixture is missing, or isn't `autouse=True` |

### Task 5.3: Read the "changes nothing" test

Open `tests/test_auth.py` and find `test_bad_token_is_refused_and_changes_nothing`. It does three things for every route and every bad token:

1. takes a **copy** of every player's state before the request (`copy.deepcopy`);
2. sends the request with the bad token and checks for `401` and the exact `detail`;
3. checks that every player's state is **exactly** what it was before.

Now find `BAD_HEADERS` near the top. It lists the seven bad tokens.

**Write down:** match each of the seven `BAD_HEADERS` entries to the diamond in the flowchart above that stops it.

**Write down:** step 3 would catch a route that checks the token **after** changing the game. Why can't that happen when the check is a dependency?

---

## Part 6: Break It on Purpose

Each task here removes one piece and lets the tests tell you what went wrong. Put each piece back before the next task. `git diff main.py` shows what you've changed.

### Task 6.1: Remove the authorization check

**Do:** in `require_player`, comment out TODO 4 (put `#` in front of both lines):

```python
    # if payload.get("username") != username:
    #     raise HTTPException(status_code=401, detail="Valid authentication token required")
```

**Predict:** how many tests in `test_auth.py` will fail, and which bad token will they all have in their names?

**Do:** `pytest tests/test_auth.py -q`

(`-q` is "quiet": one line per failure instead of one per test.)

**Check:** exactly **10** fail, one per route, all named `...-another player]`. Every other bad token is still stopped, because `jwt.decode` still catches it.

**Do:** with the check still commented out, use **bison42's** token to play **eagle7's** game:

```bash
curl -X POST http://localhost:8000/api/map/move/eagle7 \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"destinationNode": "bison_hill"}'
```

**Check:** `200`, or a game `400`/`404` (such as "not adjacent"), but **not** `401`. Either way, your genuine token for bison42 got into eagle7's game.

**Do:** put the two lines back. Run `pytest tests/test_auth.py -q` again and see all 86 pass.

**Write down:** with TODO 4 gone, the server still **authenticates** every request. What does it no longer do?

### Task 6.2: Forget one route

**Do:** remove `, dependencies=PLAYER_ONLY` from **only** the graduate route's decorator.

**Predict:** how many tests fail, and what status code will they get instead of `401`?

**Do:** `pytest tests/test_auth.py -q`

**Check:** **7** fail: every bad token, on the graduate route only. They get `400` ("not at the Registrar's Office..."), not `401`: the route **ran** with no token at all, and only its game rules turned the request away.

**Do:** put `dependencies=PLAYER_ONLY` back.

**Write down:** a dependency means you write the check once, but you still have to attach it to each route. Which test caught the forgotten route? Would you have noticed it by playing the game?

### Task 6.3: Mismatch the secret

**Do:** in `backend/fastapi/.env`, change the **last** character of `JWT_SECRET`. Save, then **restart uvicorn** (Ctrl+C, then `uvicorn main:app --reload`): `--reload` doesn't watch `.env`.

**Predict:** will bison42's genuine token from Node still work on FastAPI? Will it still work on Node?

**Do:**

```bash
curl -s -o /dev/null -w "FastAPI: %{http_code}\n" http://localhost:8000/api/game/session/bison42 -H "Authorization: Bearer $TOKEN"
curl -s -o /dev/null -w "Node:    %{http_code}\n" http://localhost:3000/api/sessions/bison42 -H "Authorization: Bearer $TOKEN"
```

(`-o /dev/null` throws the body away, and `-w` prints just the status code.)

**Check:** FastAPI `401`, Node `200`. A one-character difference in the secret makes every signature FastAPI computes different from Node's.

**Do:** put the secret back exactly, restart uvicorn, and run the first command again to see `200`.

**Write down:** a classmate says "my login works but every game request is 401." Name the first file you'd ask them to check, and what you'd compare.

> **Why does `pytest` still pass with the wrong secret?** The tests never read your `.env`: `conftest.py` sets `JWT_SECRET` to `"test-secret"` first, and `test_auth.py` signs with the same value. The tests check your **code**; Task 6.3 checks your **settings**. You need both.

---

## Part 7: Try It With the Real Servers

The tests use tokens made in Python. Now use real tokens from your real Node server.

### Task 7.1: Predict the table

**Predict:** copy this table into your notes. Before running each command, fill in the status code you expect and which check (flowchart diamond) decides it.

| # | Request | Status? | Decided by? |
|---|---|---|---|
| 1 | bison42's token, bison42's session | | |
| 2 | No token | | |
| 3 | bison42's token without the word `Bearer ` | | |
| 4 | `bearer ` in lowercase | | |
| 5 | bison42's token with one extra character | | |
| 6 | bison42's token, **eagle7's** session | | |
| 7 | eagle7's token, eagle7's session | | |
| 8 | No token, the item catalog | | |

**Do:**

```bash
S='-s -o /dev/null -w %{http_code}\n'
curl $S http://localhost:8000/api/game/session/bison42 -H "Authorization: Bearer $TOKEN"        # 1
curl $S http://localhost:8000/api/game/session/bison42                                          # 2
curl $S http://localhost:8000/api/game/session/bison42 -H "Authorization: $TOKEN"               # 3
curl $S http://localhost:8000/api/game/session/bison42 -H "Authorization: bearer $TOKEN"        # 4
curl $S http://localhost:8000/api/game/session/bison42 -H "Authorization: Bearer ${TOKEN}x"     # 5
curl $S http://localhost:8000/api/game/session/eagle7 -H "Authorization: Bearer $TOKEN"         # 6
curl $S http://localhost:8000/api/game/session/eagle7 -H "Authorization: Bearer $EAGLE_TOKEN"   # 7
curl $S http://localhost:8000/api/items                                                         # 8
```

(`S` holds the curl options that print only the status code, so each line stays short. `$S` is left **without** quotes on purpose, so the shell splits it back into separate options.)

**Check:** `200 401 401 401 401 401 200 200`.

#4 surprises people. `startswith("Bearer ")` is case-sensitive, so `bearer` fails. The PRD and the tests say `Bearer `, and Node checks it the same way. Always send it with a capital B.

### Task 7.2: Use the docs page with a token

**Do:** open `http://localhost:8000/docs`, expand `GET /api/game/session/{username}`, and click **Try it out**. Enter `bison42` as the username, leave `authorization` empty, and click **Execute**.

**Check:** `401` and `{"detail": "Valid authentication token required"}`.

**Do:** in the client terminal, run `echo "Bearer $TOKEN"` and copy the whole line. Paste it into the `authorization` box and **Execute** again.

**Check:** `200` and bison42's session. The **Curl** box above the response shows the exact `curl` command the page sent, with your `authorization` header in it.

### Task 7.3: Whose game is it?

**Do:** start a game for each player and move only bison42:

```bash
curl -s -X POST http://localhost:8000/api/game/start/bison42 -H "Authorization: Bearer $TOKEN" > /dev/null
curl -s -X POST http://localhost:8000/api/game/start/eagle7 -H "Authorization: Bearer $EAGLE_TOKEN" > /dev/null
curl -s -X POST http://localhost:8000/api/map/move/bison42 \
  -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"destinationNode": "mabee_library"}' > /dev/null

curl http://localhost:8000/api/game/session/bison42 -H "Authorization: Bearer $TOKEN"
curl http://localhost:8000/api/game/session/eagle7 -H "Authorization: Bearer $EAGLE_TOKEN"
```

**Check:** bison42 is at `mabee_library`; eagle7 is still at `bison_hill`. Now try Task 1.1 again, with no token: both commands get `401`. The hole is closed.

**Write down:** the username appears in two places in each request: the URL and the token. Which one does FastAPI **trust**, and what does it do with the other one?

---

## Part 8: From the Game Page (FR-INT-04)

Your server is locked. Now the game page needs the key. After Part 5, your page's server mode gets `401` on every player route, because the page doesn't send a token yet.

In Milestone 8 you **don't write** the page changes yourself. They come from your instructor or from an AI assistant you give `M8_UI_AND_NODE_CHANGES.md` (in the course materials). You **are** responsible for two things:

- **Testing them** with that file's Part 3 checklist.
- **Explaining them.** You should be able to point to where the page adds the `Authorization` header, where it handles a `401`, and why the token goes to both servers.

This part shows what the FastAPI side of those changes looks like in the provided UI (`api.js` and `app.js`), and how to check each piece. The section numbers in brackets, such as [2.4], are sections of `M8_UI_AND_NODE_CHANGES.md`. If you use your own UI, the same pieces are wherever your UI makes requests and handles errors.

### Task 8.1: Find where the token is added [2.4]

Every FastAPI call in the provided `api.js` except the hand-written `getItems()` and `getSession()` goes through one function, `request()`. That's the place to add the header, so almost every route gets it from one line. Expect something like this:

```js
// The Authorization header for FastAPI's player routes (FR-INT-04, FR-AUTH-05).
// The login screen saves the token in sessionStorage. No token: no header.
function authHeaders() {
    const token = sessionStorage.getItem("token");
    return token ? { "Authorization": `Bearer ${token}` } : {};
}

async function request(method, path, body) {
    const options = { method, headers: { ...authHeaders() } };
    ...
```

(`{ ...authHeaders() }` copies the header from `authHeaders()` into a new object. `request()` then adds `Content-Type` to it when there's a body.)

The same token also goes to the public routes (`getLandmarks`, `getEnemies`). That's harmless: they have no dependency, so FastAPI ignores the header.

**Do:** find the line in your `api.js` that adds the `Authorization` header. Write down its line number.

### Task 8.2: Check `getSession()` [2.4]

In Milestone 5 you wrote `getSession()` with `fetch()` by hand (TODO 1), so it **doesn't** go through `request()`. It needs the header too:

```js
const response = await fetch(`${API_BASE}/api/game/session/${user(username)}`, {
    headers: authHeaders(),
});
```

**Predict:** if the change to `request()` had been made but `getSession()` had been missed, which part of the game would still fail with `401`?

**Do:** check that your `getSession()` sends the header.

**Write down:** this is Task 6.2 again, on the client side: a check (or a header) that has to be added in many places is easy to miss in one. How does `request()` help?

### Task 8.3: The URL must name the logged-in player [2.2, 2.3]

Before Milestone 8, `app.js` played as a fixed player:

```js
const USERNAME = "freshman"; // Milestone 8 replaces this with the logged-in user.
```

**Predict:** you log in as `bison42`, so your token's verified `username` claim is `bison42`, but the page still requests `/api/game/session/freshman`. What status code comes back?

So at login, the page saves the username next to the token, under the keys `token` and `username`:

```js
sessionStorage.setItem("token", data.token);
sessionStorage.setItem("username", data.user.username);
```

and `app.js` plays as that username instead of `"freshman"` (in server mode; mock mode still plays as `freshman`).

The page **choosing** the username is fine, because FastAPI doesn't trust it. If a player edits `sessionStorage` to say `eagle7`, the token's signed claim still says `bison42`, and every request gets `401`. The Part 3 checklist item "Other player's name" tests exactly that.

### Task 8.4: Find where a 401 is handled [2.5]

A `401` from a request that **sends the token** means the token is missing, expired (after 24 hours), or not for this player. FR-INT-04 says to send the player back to the login screen. In the provided UI, `request()` turns every error into an `ApiError` with a `status`, and `run()` in `app.js` catches every game action's errors. So one check there covers every action. Expect something like:

```js
        } catch (error) {
            if (error && error.status === 401) {
                sessionStorage.removeItem("token");
                sessionStorage.removeItem("username");
                showLogin("Please log in again.");
                return;
            }
            // ...the existing error handling stays below...
```

(`showLogin` stands for however the login screen appears in your UI.)

**One exception: logging in.** A `401` from `POST /api/auth/login` means a wrong or missing username or password, not a bad token. That one shows "Invalid username or password." on the login screen, never "Please log in again."

**Do:** find where your page handles a `401` from a player route, and where it handles a `401` from login. Write down both locations.

**Write down:** why would it be a bug to treat the login `401` like any other `401`?

### Task 8.5: Check it in the browser

**Do:** with both servers running and `USE_SERVER = true`, open your game page, open DevTools (F12) and log in as `bison42`.

**Check:** in the **Network** tab, click a `move` request. Under **Request Headers** you'll find `Authorization: Bearer eyJ...`. Do the same for the `session/bison42` request.

> **Where is `sessionStorage`?** Each **origin** (scheme + host + port) has its own. A token in the storage for `http://127.0.0.1:5500` isn't visible on `http://localhost:3000`. In the **Application** tab (**Storage** in Firefox), look under **Session Storage** for **your game page's** origin.

**Do:** in the Network tab, find the `OPTIONS` request just before a player request.

That's the CORS **preflight** from Milestone 7 Part 9: the browser asks FastAPI "may this page send an `Authorization` header?" before sending the real request. FastAPI's `CORSMiddleware` answers yes (`allow_headers=["*"]`). If it didn't, the browser would refuse to send the real request, and you'd see a CORS error in the console even though nothing is wrong with your token.

**Do:** in the Console, run `sessionStorage.setItem("token", "garbage")`, then click any move.

**Check:** the move gets `401`, and the page goes back to the login screen with "Please log in again."

Then work through the rest of the Part 3 checklist in `M8_UI_AND_NODE_CHANGES.md`. It also covers registering, saves and logging out.

---

## Part 9: Wrap Up

### Status codes FastAPI can now send

| Code | When |
|---|---|
| 200 | The route ran |
| 400 | The route ran, and a game rule refused the action (not adjacent, in combat, no such item...) |
| 404 | Unknown landmark or room |
| **401** | **The route never ran**: no `Bearer ` header, a forged, changed, garbled or expired token, or another player's token |
| 422 | FastAPI couldn't read the request body (for example, a missing JSON field) |

> **401 vs. 403, again.** A genuine token for the wrong player is strictly a **403 Forbidden** case: "I know who you are, and you still can't do this." The PRD uses `401` for every case so the client can't tell which check failed and every refusal is handled the same way (back to login). Real APIs often split them.

### What you built, and what it doesn't do

FastAPI now authorizes every player action without talking to Node. It's a sound design, and a common one. These are its limits, and how larger systems handle them:

1. **One secret, two servers, one trust boundary.** You proved in Task 3.4 that whoever holds `JWT_SECRET` can **make** tokens, not just check them. Big systems sign with a **private key** that only the login service has, and give every other service a matching **public key**, which can check signatures but can't make them. That's **RS256**, and it's PRD **FR-AWS-09** in Milestone 10.
2. **A token can't be taken back.** FastAPI never asks Node anything, so if Node wanted to cancel a token (a stolen laptop, a password change), FastAPI wouldn't know. The token works until `exp`, 24 hours. Real systems use short-lived tokens (minutes) plus **refresh tokens**, or a shared list of cancelled tokens. This is the price of option 2 in Part 1.
3. **Tokens cross the network in plain text.** Local development uses HTTP. Anyone who can watch the network can copy a bearer token and use it. HTTPS (FR-AWS-05) fixes that.
4. **The token sits in `sessionStorage`.** Any script on your page can read it (an **XSS** attack). Production apps often use `HttpOnly` cookies.
5. **`allow_origins=["*"]`.** FastAPI tells browsers that JavaScript on **any** website may read its responses. CORS is a rule browsers enforce, not a lock on the server: `curl` and scripts ignore it, which is why the token check, not CORS, is what protects the player routes. With tokens in `sessionStorage` (which another site's page can't read) the risk is small, but a deployed app should list its own page's origin only.

### Vocabulary

| Term | Meaning |
|---|---|
| **Dependency** (FastAPI) | A function FastAPI runs before a route, attached with `Depends(...)`. If it raises an `HTTPException`, the route never runs |
| **`dependency_overrides`** | FastAPI's dictionary for swapping a dependency for another function, usually in tests |
| **`Header(...)`** | Tells FastAPI to fill a parameter from a request header |
| **`HTTPException`** | The FastAPI exception that becomes an error response, such as `401` with a `detail` message |
| **Fixture** (pytest) | A function pytest runs around a test to set something up and clean up after. `autouse=True` runs it for every test |
| **Marker** (pytest) | A label on a test, such as `@pytest.mark.auth`, that fixtures and options can check |
| **Preflight** | The `OPTIONS` request a browser sends first to ask whether a cross-origin request (here, one with an `Authorization` header) is allowed |
| **python-jose** | The Python library that makes and checks JWTs (`jwt.encode`, `jwt.decode`) |
| **REPL** | Read-Eval-Print Loop: an interactive prompt such as Python's `>>>` |
| **Shared secret (HS256)** | One key that both signs and checks tokens. Whoever can check can also sign |
| **Public/private key pair (RS256)** | Two keys: the private one signs, the public one only checks |
| **Subclass** | A more specific kind of exception (or class). `ExpiredSignatureError` is a subclass of `JWTError`, so `except JWTError` catches it |
| **Trust boundary** | The set of parts that trust each other completely. Breaking into any one of them breaks all of them |
| **Virtual environment** | A folder holding one Python project's own libraries |

### Check your understanding

1. FastAPI never sends a request to Node, yet it rejects a forged token. What does it compare, and what does it need to compare it?
2. `jwt.get_unverified_claims(token)` and `jwt.decode(token, JWT_SECRET, algorithms=["HS256"])` both return `{"username": "bison42", ...}` for a genuine token. What's the difference, and when would they give different answers?
3. List the four checks in `require_player` in order. For each, name one request that fails it.
4. bison42 sends `POST /api/items/use/eagle7` with bison42's own genuine, unexpired token. Which check stops it? Is that authentication or authorization?
5. Why does a refused request change nothing? What would go wrong if the check were the **last** line of each route instead of a dependency?
6. Your old tests call player routes without tokens and still pass. Explain how, naming the fixture and the FastAPI feature it uses.
7. Every request from your game page gets `401`, but `curl` with the same token works. Name two things in the browser you'd check.
8. Every request gets `401`, from both the page and `curl`, but Node accepts the token. What's the most likely cause, and why doesn't `pytest` catch it?
9. In Task 3.4 you used FastAPI's `.env` to read eagle7's save on Node. Why is that possible, and what does RS256 change about it?
10. Node wants to cancel bison42's token right now. Will FastAPI stop accepting it? Why or why not?
11. Why does `GET /api/map/landmark/{landmark_id}` stay public when every route with `{username}` is protected?
12. Why should `require_player` use `payload.get("username")` instead of `payload["username"]`? What status code would the second one cause, and for what token?
13. Your page sends every `401` to the login screen with "Please log in again.", including the one from `POST /api/auth/login`. What does a player who mistypes their password see, and why is that wrong?

### Milestone 8 checklist (FastAPI authorization)

- [ ] `backend/fastapi/.env` has the same `JWT_SECRET` as `backend/node/.env`, and `git status` doesn't show it
- [ ] `backend/fastapi/.env.example` is committed with a placeholder
- [ ] `python-jose` and `python-dotenv` are in `requirements.txt`
- [ ] `require_player` makes all four checks and raises a `401` with `"Valid authentication token required"`
- [ ] All 10 player routes have `dependencies=PLAYER_ONLY`; the 5 public routes don't
- [ ] `pytest` passes: your old tests and all 86 in `test_auth.py`
- [ ] `main.py` has no fallback secret: uvicorn refuses to start without `JWT_SECRET`, and Task 7.1 gives `200 401 401 401 401 401 200 200`
- [ ] The page sends `Authorization: Bearer <token>` on every FastAPI player request, including `getSession()`, and plays as the logged-in user
- [ ] A `401` from a player route goes back to the login screen; a `401` from login shows "Invalid username or password."
- [ ] The Part 3 checklist in `M8_UI_AND_NODE_CHANGES.md` passes, and you can point to where the page adds the header and handles a `401`

---

## Revision History

Newest version first.

| Version | Date | What Changed | What You Need to Do |
|---|---|---|---|
| 1.1 | 2026-11-15 | Part 9, limit 5: corrected what CORS does. It's a rule browsers enforce, not a lock on the server, so it never stops `curl` or scripts; the token check is what protects the player routes. Added this revision history. | Nothing to change in your code. |
| 1.0 | 2026-11-11 | First version. | — |
