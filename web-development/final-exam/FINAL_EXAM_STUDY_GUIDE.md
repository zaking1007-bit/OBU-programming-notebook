# CIS 2623 Final Exam Study Guide (Under Construction)

> **🚧 Under Construction.** This study guide is still being written. Sections may be added or changed before the exam, including more cloud material.

The final exam is a **two-hour, pencil-and-paper exam**. You won't use a laptop and you won't run any code, and you won't write any code either. You'll read code, explain it, trace it, find bugs in it and read diagrams.

**You may bring one page of notes (both sides)**, written or printed by you. Section 2 has advice on what to put on it.

The exam covers three bodies of material:

1. **Security and authentication** (Milestones 7–8):
   - [`SECURITY_INTRODUCTION.md`](../authentication/SECURITY_INTRODUCTION.md): why security matters, the vocabulary, the threat model, common attacks and the principles that stop them.
   - [`AUTHENTICATION.md`](../authentication/AUTHENTICATION.md): passwords and hashing, JWTs, and how Node and FastAPI fit together.
   - [`FASTAPI_AUTHORIZATION.md`](../authentication/FASTAPI_AUTHORIZATION.md): making FastAPI check the token with a dependency.
2. **The OBU Campus Odyssey game UI and its servers** (Milestones 4–8):
   - The [PRD](../requirements/text-adventure-game-ui/PRD.md), especially §4 (architecture), §5.1 (FR-AUTH), §5.6 (routes) and §7 (data and responses).
   - The [`fetch()` integration tutorial](../requirements/text-adventure-game-ui/integration-tutorial/README.md) and the UI's `api.js` and `app.js`.
3. **The cloud unit, Weeks 1 and 2** (Milestones 9 and 11):
   - [`CONTAINERS.md`](../cloud/CONTAINERS.md): Docker images, containers, Dockerfiles, `.dockerignore` and `docker run`.
   - The cloud lectures: what the cloud is, the shared responsibility model, paying for the cloud, and why our FastAPI service can't scale yet.

It also builds on what you already know from the **midterm** (FastAPI routes, path parameters, JSON bodies, `HTTPException`, status codes) and the **oral exam** (`fetch()`, promises, `response.ok`, CORS). Expect some review questions from those, especially status codes and `fetch()`.

---

## Contents

1. [How the exam works](#1-how-the-exam-works)
2. [How to study](#2-how-to-study)
3. [Key ideas, topic by topic](#3-key-ideas-topic-by-topic)
4. [Practice: short-answer concept questions](#4-practice-short-answer-concept-questions)
5. [Practice: code explanation and tracing](#5-practice-code-explanation-and-tracing)
6. [Practice: debugging](#6-practice-debugging)
7. [Practice: interaction diagrams](#7-practice-interaction-diagrams)
8. [Answers](#8-answers)

---

## 1. How the exam works

The exam has four parts. The times are a guide for pacing yourself; the point values are approximate.

| Part | Kind of question | About how long | Points |
|---|---|---|---|
| 1 | **Short-answer concepts**: explain an idea in two to five sentences, or fill in a short table | 35 minutes | 35 |
| 2 | **Code explanation and tracing**: say what a piece of code does, line by line, or work out what it returns or prints | 30 minutes | 25 |
| 3 | **Debugging**: given code (or a configuration file) and a symptom, find the line that's wrong and explain how it causes the symptom. You don't write the fix | 30 minutes | 25 |
| 4 | **Interaction diagrams**: read a sequence diagram or flowchart, answer questions about it, find its mistakes, or fill in missing arrows | 20 minutes | 15 |
| | Check your work | 5 minutes | |
| | **Total** | **2 hours** | **100** |

### What a good answer looks like

- **Say why, not just what.** "401" earns part of the credit; "401, because the token's `username` is `bison42` but the URL names `eagle7`, so the authorization check fails" earns all of it.
- **Use the right word.** Authentication vs. authorization, encoding vs. encryption vs. hashing, and 401 vs. 400 vs. 422 are easy points to lose by mixing them up.
- **Name the line.** In code questions, quote the line or name the variable you're talking about.
- **For debugging, give two things:** the line that's wrong, and a step-by-step explanation of how it causes the symptom. Saying what the line *should* do, in words, can help your explanation, but you don't need to write corrected code.
- **If you're stuck, write what you know.** A correct partial explanation earns partial credit. A blank earns none.

### Diagrams on the exam

The exam uses the same kinds of diagrams as the tutorials: **sequence diagrams** (who sends what to whom, in order) and **flowcharts** (decisions such as "does the token's username match?"). Section 7 explains how to read each one. On paper, the arrows will be numbered so questions can refer to them.

---

## 2. How to study

1. **Re-read the "Check your understanding" questions** at the end of each of the three authentication tutorials and the containers tutorial. Many exam questions are variations of them.
2. **Re-do the "Predict" steps** in the tutorials without looking at the "Check" answers. Good ones: Tasks 3.2, 4.2, 7.1 and 8.3 in `AUTHENTICATION.md`; Tasks 3.3, 6.1, 6.2 and 7.1 in `FASTAPI_AUTHORIZATION.md`; Tasks 1.4, 1.5 and 1.6 in `CONTAINERS.md`.
3. **Explain each code listing out loud**, line by line: `require_player` and `PLAYER_ONLY`, the code that loads `JWT_SECRET` in `main.py`, `request()` in `api.js`, and the FastAPI Dockerfile.
4. **Draw the whole lifecycle from memory** as a sequence diagram: register, log in, start a game, move, log out. Label every arrow with its method, path, server and whether it carries the token. Then check it against `AUTHENTICATION.md` Part 10.
5. **Work through sections 4–7 of this guide** on paper, under time. Then check yourself with section 8. If you got one wrong, find out *why* in the tutorial before moving on.
6. **Review the oral exam study guides** on status codes, promises and CORS (in [`oral-exams/`](../oral-exams/)), and the oral exam question pool's B and F questions.

### Your page of notes

You may bring **one page of notes, both sides**. Making it is good studying in itself: deciding what fits forces you to decide what matters. Some suggestions:

- **Don't copy whole tutorials.** The exam asks you to explain and reason, and a crowded page is hard to use under time.
- **Put tables you'd otherwise have to memorize:** the status codes and when each one is sent; which server and route each player action uses; Node vs. FastAPI; encoding vs. encryption vs. hashing; what each Dockerfile instruction does.
- **Put the shapes of things:** the four checks in `require_player` (in order); the parts of a JWT; the parts of a bcrypt hash.
- **Put your own reminders of mistakes you made** while working through this guide.

---

## 3. Key ideas, topic by topic

Use this as a checklist. You should be able to explain each line in your own words and give an example from the game.

### 3.1 HTTP, routes and status codes (review)

- A **request** has a method, a path, headers and an optional body. A **response** has a status code, headers and a body.
- **HTTP is stateless**: the server remembers nothing between requests. That's why every protected request must carry the token.
- In this project, the **path** names the thing (`/api/map/move/bison42`), the **JSON body** carries the action's data (`{"destinationNode": "raley_chapel"}`), and the **token goes in a header** (`Authorization: Bearer <token>`).
- Express writes a path parameter as `:username`; FastAPI writes it as `{username}`.
- Node's error bodies look like `{"error": "..."}`; FastAPI's look like `{"detail": "..."}`.

| Code | Meaning | Where you saw it in this project |
|---|---|---|
| 200 | OK | Login, any FastAPI route that ran |
| 201 | Created | Node: registering a new user |
| 400 | Bad request: the server understood it and refused it | Node: register with a missing field. FastAPI: a game rule refused the action (not adjacent, in combat...) |
| 401 | Unauthorized | Node: wrong or missing login credentials. Both servers: missing, forged, garbled or expired token, or another player's token |
| 403 | Forbidden: "I know who you are, and you still can't" | Not used. A genuine token for the wrong player is strictly a 403 case, but this project answers 401 for every token failure |
| 404 | Not found | FastAPI: unknown landmark |
| 405 | Method not allowed | A GET to a route that only accepts POST |
| 409 | Conflict | Node: username already taken |
| 422 | FastAPI couldn't read the request | A missing `Content-Type` header, or a body that isn't valid JSON |
| 500 | The server itself failed | A crash inside a route, such as a `KeyError` |

### 3.2 `fetch()`, promises and the page (review)

- `fetch()` returns a **promise**. `await` pauses the `async` function until the promise settles. `response.json()` returns a promise too, so it needs its own `await`.
- `fetch()` **doesn't throw** on 400, 401, 404 or 500. It returns a response with `response.ok === false`, and your code must check. It throws only when there's **no response at all**: the server is down, the address is wrong, or CORS blocked it.
- A POST needs `method`, a `Content-Type: application/json` header, and a body made with `JSON.stringify`.
- Anything a user typed that goes into a URL goes through `encodeURIComponent()`.
- `request()` in `api.js` does every step once: build the options, `fetch()`, turn "no response" into a clear message, check `response.ok` and throw an `ApiError` with the status and `detail`.
- `USE_SERVER` picks the mock backend or the real server for **every** call, never a mix.
- **`textContent`** shows text as text; **`innerHTML`** treats it as HTML, which lets a username like `<img src=x onerror=...>` run code (XSS).

### 3.3 Origins and CORS

- An **origin** is scheme + host + port. `http://localhost:5500` and `http://localhost:8000` are different origins.
- **CORS** is the browser rule that decides whether a page may read a response from a different origin. **The server decides** (with headers such as `Access-Control-Allow-Origin`); **the browser enforces**.
- CORS is **not a lock on the server**. `curl` and scripts ignore it. What protects the routes is the token check.
- Each origin has its **own** `sessionStorage`.

### 3.4 The two servers

| | Node.js (Express) | FastAPI (Python) |
|---|---|---|
| Port | 3000 | 8000 |
| Job | **Who you are**: register, log in, and sign the token | **The live game**: map, items, combat |
| Stores data in | `users.json`, on disk | The `user_sessions` dictionary, **in memory** |
| Survives a restart? | Yes | **No**: every player starts over at Bison Hill |
| Checks the token? | It signs the token at login | From Milestone 8: yes, on every route ending in `/{username}` |

- **The two servers never talk to each other.** The browser is the only thing that talks to both. The dotted line between them in the diagrams is a **shared setting** (the same `JWT_SECRET`), not a connection.

### 3.5 Security fundamentals

- **Vocabulary**: asset, threat, vulnerability, attack (exploit), attack surface, risk, defense (control).
- **CIA triad**: **confidentiality** (only the right people can read it), **integrity** (only the right people can change it, correctly), **availability** (it works when needed).
- **Authentication** = *who are you?* **Authorization** = *are you allowed to do this?* Many real breaches check the first and forget the second.
- **Threat model**: what are we building, what can go wrong, what will we do about it, did we do a good job?
- **Trust boundary**: where data crosses from something you don't control into something you do. The **browser is untrusted**, even though you wrote the page: the player can change any variable, edit `sessionStorage`, or skip the page and use `curl`.
- **Never trust the client.** Client-side checks (a disabled button) are for convenience; server-side checks are for security.
- **Attacks**: guessing passwords (brute force, dictionary, credential stuffing), stealing the password file, eavesdropping, stealing a token, forging a token, broken access control (insecure direct object reference), information leakage, data-destroying bugs, injection and XSS, denial of service, misconfiguration and supply chain attacks.
- **Principles**: never trust the client, defense in depth, least privilege, fail closed, keep secrets secret, minimize the attack surface, don't invent your own cryptography, say as little as possible in errors, test your defenses.
- **Ethics**: attack only systems you own or have written permission to test. Report weaknesses privately (**responsible disclosure**).

### 3.6 Passwords and hashing

- A **hash** is a one-way fingerprint: same input gives the same output; you can't reverse it; a tiny change gives a completely different hash.
- The server stores the **hash**, never the password. At login it hashes what you typed and compares.
- A plain fast hash (SHA-256) isn't enough: lookup tables of common passwords, equal passwords get equal hashes, and it's fast to guess.
- **bcrypt** adds a random **salt** (equal passwords get different hashes; lookup tables are useless) and a **cost factor** (deliberately slow; each +1 doubles the work).
- A bcrypt hash such as `$2b$10$07xZL/nfqrz3ozSWxbK8g.hYGHySJ2y5Vjg/PLvaW9IbZIRYyeJqO` holds the version (`2b`), the cost (`10`), the 22-character salt and the 31-character hash. `compareSync` reads the salt and cost back out, hashes the typed password the same way, and compares.
- Login answers `Invalid credentials` for **both** an unknown user and a wrong password, so an attacker can't find out which usernames exist (**user enumeration**).

| | Reversible? | Needs a key? | Purpose | In this project |
|---|---|---|---|---|
| **Encoding** | Yes, by anyone | No | Change the form so data travels safely | Base64URL inside a JWT |
| **Encryption** | Yes, with the key | Yes | Keep data secret | HTTPS (when deployed) |
| **Hashing** | No | No (bcrypt adds a salt) | Fingerprint data and check it later | Stored passwords |

### 3.7 Tokens and JWTs

- After login the server hands out a **token**; the client sends it back on later requests instead of the password (the concert wristband).
- A **JWT** is `header.payload.signature`. The header and payload are **Base64URL-encoded JSON**: anyone can read them without the secret. **Never put secrets in the payload.**
- **Claims** in our payload: `username`, `iat` (issued at) and `exp` (expires), as Unix times. Tokens last 24 hours (`JWT_EXPIRY=24h`).
- The **signature** is HMAC-SHA256 (**HS256**) of the header and payload, mixed with `JWT_SECRET`. Change one character of the payload and the signature no longer matches. Without the secret you can't make a valid signature.
- **Verifying** (`jwt.verify` in Node, `jwt.decode` in Python) recomputes the signature, compares it, and checks `exp`. That's all it needs: a JWT **proves itself**, so the server keeps no list of logged-in users.
- **Bearer token**: whoever holds it can use it until it expires. "Logging out" only deletes the page's copy; any other copy still works.
- **`JWT_SECRET` is the master key.** Whoever has it can sign a valid token for any user. It lives in `.env` (listed in `.gitignore`, never committed); `.env.example` holds a placeholder and is committed. Once committed, a secret stays in Git history even if you delete the file.
- **Fail closed**: both servers refuse to start without `JWT_SECRET`. A fallback secret written in the code is a secret everyone who reads the code knows.
- Keep tokens **out of URLs** (logs, history). Node's `GET /api/auth/verify/:token` is the one test-only exception.

### 3.8 FastAPI authorization (Milestone 8)

- FastAPI checks the token **itself**, with the same `JWT_SECRET`, and never calls Node (option 2). Compared with asking Node's verify route (option 1): no extra request per game action, works when Node is down, keeps the token out of URLs; but FastAPI now holds the secret.
- `require_player(username, authorization = Header(default=""))` makes four checks, all answering `401 {"detail": "Valid authentication token required"}`:
  1. the header starts with `Bearer `;
  2. and 3. `jwt.decode(token, JWT_SECRET, algorithms=["HS256"])` succeeds: the signature matches and `exp` is in the future (any failure raises `JWTError`, including `ExpiredSignatureError`, which is a subclass);
  4. `payload.get("username") == username`.
- Checks 1–3 are authentication; check 4 is authorization.
- A **dependency** (`dependencies=PLAYER_ONLY`, where `PLAYER_ONLY = [Depends(require_player)]`) runs **before** the route. If it **raises** `HTTPException`, the route never runs, so **a refused request changes nothing**. A dependency's return value is ignored, so `return` can't stop a request; only `raise` can.
- FastAPI fills `username` from `{username}` in the path (same name) and `authorization` from the `Authorization` header.
- The **10 player routes** (every path ending in `/{username}`) are protected. The **5 catalog routes** (`/`, `/api/map/landmarks`, `/api/map/landmark/{landmark_id}`, `/api/items`, `/api/enemies`) stay public because they hold no player's data.

- **One shared secret = one trust boundary.** Whoever can check HS256 tokens can also make them, so stealing the secret from either server breaks both. 

### 3.9 Containers (cloud Week 1)

- An **image** is a read-only package: your code, the runtime (Python or Node), the libraries and the start command. A **container** is a running copy of an image; one image can run as many containers. A **Dockerfile** is the recipe for building an image.
- A container isn't a virtual machine. A VM includes a whole operating system of its own; a container is an ordinary program, fenced off so it sees only its own files, libraries and ports, and shares the host's kernel.

| Dockerfile instruction | What it does | When |
|---|---|---|
| `FROM python:3.12-slim` | The **base image** to start from | Build |
| `WORKDIR /app` | The current folder inside the image | Build |
| `COPY <from> <to>` | Copy files from your folder into the image | Build |
| `RUN pip install ...` | Run a command **while building** | Build |
| `ENV DATA_DIR=/app/data` | Set an environment variable in the image | Build (used at run time) |
| `USER appuser` / `USER node` | Run everything after this, including the server, as an ordinary user, not `root` | Build (applies at run time) |
| `EXPOSE 8000` | **Documents** the port; opens nothing | — |
| `CMD [...]` | The command that runs **when a container starts** | Run |

- **Layers and the build cache.** `RUN` and `COPY` each make a layer. Docker reuses a step's cached result if the step, its inputs and **every step before it** are unchanged. That's why `COPY requirements.txt` and `RUN pip install` come **before** `COPY . .`: editing `main.py` reruns only the steps from `COPY . .` on, not the slow install.
- **`--host 0.0.0.0`** (and `ENV HOST=0.0.0.0` for Node): inside a container, `127.0.0.1` means the container itself, so forwarded traffic from outside could never reach a server listening only there. `0.0.0.0` means "listen on all the container's network connections." Who can actually reach it is still decided by published ports (and on AWS, security groups).
- **No `--reload`** in an image: nobody edits files inside it.
- **`.dockerignore`** keeps files out of the image, like `.gitignore` keeps them out of Git. It must list `.env` (secrets never go in an image; images get copied and uploaded), plus caches, `node_modules/` (`npm ci` installs a fresh copy), tests and the Node data files.
- **Settings arrive at run time** as environment variables: `docker run --env-file .env`, or `env_file:` in Compose. Write `.env` values without quotes: Docker reads quotes as part of the value.
- **`docker run --rm -p 8000:8000 --env-file .env --name fastapi odyssey-fastapi`**: `--rm` deletes the container when it stops; `-p laptop:container` **publishes** a port; `--name` names the container. Anything after the image name replaces the `CMD`.
- The frontend isn't in a container and doesn't need to know the servers are: it still calls `localhost:8000` and `localhost:3000`, which the published ports forward.

### 3.10 Cloud concepts from the lectures

- **The cloud**: computers, storage and services from a provider, used on demand through an API and paid for by use (by the hour, second, request or month). **IaaS** (you manage the machine: EC2), **PaaS** (you bring code or containers: Fargate), **SaaS** (you use finished software: Gmail).
- **Regions** (we use `us-east-1`, N. Virginia), **availability zones** inside a region, and **edge locations**.
- **Shared responsibility model**: AWS secures the hardware, data centers and the services themselves; **we** secure our code, data, IAM settings and secrets.
- **Paying**: things you forget to turn off keep costing money. Budgets, billing alerts, and the `owner` tag on everything a student creates.
- **Why the FastAPI service runs exactly one task**: player state lives in that task's memory. With two tasks behind the load balancer, a player's requests alternate between two different games. To scale, game state would have to move to a database (sticky sessions are a stopgap).
- **Ways to run containers on AWS**: EC2, ECS on Fargate, Elastic Beanstalk, App Runner, Lambda. Trade-offs are control, cost and effort; Fargate means no servers to manage.

---

## 4. Practice: short-answer concept questions

Answer each in two to five sentences, or fill in the table. Answers are in [section 8.1](#81-short-answer).

### HTTP, `fetch()` and CORS

**S1.** HTTP is **stateless**. What does that mean, and why does it force the game to use a token instead of logging in once?

**S2.** For `POST /api/map/move/bison42` sent with a token, where does each of these travel: the username, the destination, the token? Why is the token never put in the URL?

**S3.** `fetch()` sends a request to FastAPI, which answers `401`. Does `fetch()` throw? How does `request()` in `api.js` find out the request failed, and what does it do?

**S4.** What is an origin? Which side **decides** whether a page may read a cross-origin response, and which side **enforces** it? Why doesn't `allow_origins=["*"]` let attackers into the game?

### The two servers

**S5.** Fill in the table:

| The player... | Server (Node or FastAPI) | Method and route | Sends the token? |
|---|---|---|---|
| creates an account | | | |
| logs in | | | |
| moves to Raley Chapel | | | |
| looks up the item catalog | | | |
| logs out | | | |

**S6.** You restart uvicorn in the middle of a game, then restart Node. What happens to your live game, and to your account? Explain why the two differ.

**S7.** FastAPI could check a token by asking Node (`GET /api/auth/verify/:token`) or by checking it itself. Give two advantages of checking it itself, and the one new risk it creates.

### Security fundamentals

**S8.** Name the three parts of the CIA triad. For each, give one attack on Campus Odyssey that breaks it.

**S9.** The game page shows move buttons only for adjacent rooms. Why must FastAPI still check that a move is to an adjacent room? Use the words **trust boundary** and **client** in your answer.

**S10.** Login answers `Invalid credentials` for both "no such user" and "wrong password." What attack does that make harder, and how?

**S11.** Explain **fail closed** and **fail open**. Give one example of each from this project.

**S12.** You notice a classmate's server answers requests from the campus Wi-Fi. Can you try your `curl` attacks on it "to help"? What should you do instead?

### Passwords and hashing

**S13.** Someone steals `data/users.json`. Can they log in as `bison42`? What can they still try, and what makes it slow?

**S14.** Two students both choose `password123`. Why are their stored hashes different? How does login still work for each of them?

**S15.** In the hash `$2b$12$...`, what does the `12` mean? Would hashing take more or less time than at `10`, and about how much? Why does a slow hash barely affect a player but badly hurt an attacker?

**S16.** Fill in: encoding, encryption or hashing?
(a) A JWT's payload. (b) A stored password. (c) HTTPS traffic. (d) Which of the three can anyone reverse without a key?

### Tokens and JWTs

**S17.** Name the three parts of a JWT. Which can you read without the secret key? What does that mean for what you may put in the payload?

**S18.** You decode your token, change `"username": "bison42"` to `"eagle7"`, re-encode it and send it to `GET /api/game/session/eagle7`. What happens, and exactly why? What would an attacker need to make it work?

**S19.** What does **bearer** mean in "bearer token"? What does it imply about a stolen token?

**S20.** A player clicks **Log out**, and the page deletes its copy of the token. Earlier, someone else copied that token. Does the copy still work? Why? What do real systems do so a token can be cancelled?

### FastAPI authorization

**S21.** What is a FastAPI **dependency**? What happens to the route when the dependency raises an `HTTPException`? Why does that guarantee "a refused request changes nothing"?

**S22.** In `def require_player(username: str, authorization: str = Header(default=""))`, where does FastAPI get each parameter's value?

**S23.** `GET /api/map/landmark/{landmark_id}` has a path parameter, but it stays public. Why?

### Containers

**S24.** What's the difference between an image, a container and a Dockerfile? Can two containers run from one image?

**S25.** A container and a virtual machine both keep programs apart. What does a virtual machine include that a container doesn't?

**S26.** Why do settings such as `JWT_SECRET` arrive with `--env-file` at run time instead of being written into the image? What does `.dockerignore` have to do with it?

**S27.** Why does uvicorn need `--host 0.0.0.0` inside a container but not on your laptop? Does `0.0.0.0` put your server on the internet?

### Cloud concepts

**S28.** What is "the cloud"? Give one example each of IaaS, PaaS and SaaS.

**S29.** In the **shared responsibility model**, name two things AWS is responsible for and two things **you** are responsible for in our deployment.

**S30.** The cloud is "paid for by use." Why does that make it important to turn things off? Name two things that help a class keep track of what it's spending.

**S31.** Name three ways to run containers on AWS. What do the trade-offs between them come down to, and what does Fargate save you from doing?

**S32.** What is a **region**, and what is an **availability zone**? Which region does the course use?

**S33.** Why does the course run exactly one copy (task) of the FastAPI server on AWS? What would a player see with two copies behind the load balancer?

---

## 5. Practice: code explanation and tracing

Answers are in [section 8.2](#82-code-explanation-and-tracing).

### E1. `require_player` (FastAPI)

```python
def require_player(username: str, authorization: str = Header(default="")):
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Valid authentication token required")

    token = authorization[len("Bearer "):]
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
    except JWTError:
        raise HTTPException(status_code=401, detail="Valid authentication token required")

    if payload.get("username") != username:
        raise HTTPException(status_code=401, detail="Valid authentication token required")

PLAYER_ONLY = [Depends(require_player)]

@app.post("/api/map/move/{username}", dependencies=PLAYER_ONLY)
def move_to_room(username: str, request: dict = Body(...)):
    ...
```

(a) The function never says `return`. What does FastAPI do when it reaches the end?
(b) Here are seven kinds of bad request. For each, name the `raise` that stops it (first, second or third):
  no `Authorization` header; `Authorization: <token>` with no `Bearer `; a garbled token; a token signed with a different secret; a token whose payload was edited; an expired token; another player's genuine token.
(c) Why does one `except JWTError:` catch an expired token too?
(d) Why do all three `raise` lines send the **same** message?
(e) The player sends `POST /api/map/move/bison42` with bison42's valid token and the body `{"destinationNode": "thurmond_hall"}` while standing on Bison Hill (not adjacent). Which runs: `require_player`, `move_to_room`, both? What status comes back?

### E2. Loading the secret (FastAPI)

```python
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))
JWT_SECRET = os.environ.get("JWT_SECRET")
if not JWT_SECRET:
    raise RuntimeError(
        "JWT_SECRET is not set. Copy .env.example to .env and paste in the same "
        "JWT_SECRET as backend/node/.env."
    )
```

(a) What does `load_dotenv` do? Why build the path from `__file__` instead of just writing `".env"`?
(b) What happens if you start uvicorn with no `.env` file? With `JWT_SECRET=` and nothing after it?
(c) Many tutorials write `os.environ.get("JWT_SECRET", "some-default")` instead. Explain why that's dangerous, using what you did in `AUTHENTICATION.md` Task 7.2.
(d) You change one character of the secret in this `.env` and save. `uvicorn --reload` is running. Does anything change? Why or why not?

### E3. Predict the status code

`$TOKEN` is bison42's genuine token. `$EAGLE` is eagle7's. Both users exist. Both servers run Milestone 8 code, with matching secrets. bison42's live game is on Bison Hill, not in combat.

| # | Request | Status |
|---|---|---|
| 1 | `POST :3000/api/auth/login` with `{"username": "bison42", "password": "password123"}` | |
| 2 | `POST :3000/api/auth/login` with `{"username": "bison42"}` | |
| 3 | `POST :3000/api/auth/register` with `{"username": "bison42", "password": "x", "email": "b@okbu.edu"}` | |
| 4 | `POST :3000/api/auth/register` with `{"username": "carol", "password": "x"}` | |
| 5 | `GET :8000/api/items`, no token | |
| 6 | `POST :8000/api/game/start/bison42` with `Authorization: bearer $TOKEN` | |
| 7 | `GET :8000/api/game/session/eagle7` with `Authorization: Bearer $EAGLE` | |
| 8 | `POST :8000/api/map/move/bison42` with `Authorization: Bearer $TOKEN` and `{"destinationNode": "thurmond_hall"}` | |
| 9 | `POST :8000/api/map/move/eagle7` with `Authorization: Bearer $TOKEN` and `{"destinationNode": "raley_chapel"}` | |

### E4. In what order? (review: promises)

`GameApi.getLandmarks()` sends `GET /api/map/landmarks` to FastAPI and returns a promise of the list of landmarks.

```js
async function loadMap() {
    console.log("A");
    const landmarks = await GameApi.getLandmarks();
    console.log("B");
    return landmarks;
}

async function startUp() {
    console.log("1");
    const promise = loadMap();
    console.log("2");
    const landmarks = await promise;
    console.log("3", landmarks.length);
}

startUp();
console.log("4");
```

(a) Assuming the request succeeds and returns 9 landmarks, in what order are `1`, `2`, `3`, `4`, `A` and `B` printed?
(b) What is `promise` right after `loadMap()` is called? What is `landmarks` in `startUp` after the `await`?
(c) The `await` is removed from `const landmarks = await promise;`. What is `landmarks` now, and what does the last line of `startUp` print?
(d) Instead, uvicorn isn't running, so `getLandmarks()` throws. Which of the six lines still print? What does the browser console show?

### E5. The FastAPI Dockerfile

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN useradd --no-create-home appuser
USER appuser
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

(a) Which lines run when the image is **built**, and which runs when a container **starts**?
(b) You add a comment to `main.py` and build again. Which steps say `CACHED`, and which run again? Why?
(c) Now you add a library to `requirements.txt` and build again. Which steps run again?
(d) Does `EXPOSE 8000` let your laptop reach the server? What does?
(e) `COPY . .` copies the whole folder. Name two things that must **not** end up in the image, and the file that keeps them out.

### E6. Running containers

```bash
docker run --rm -p 9000:8000 --env-file .env --name fastapi odyssey-fastapi
```

(a) Explain each part of the command.
(b) Which URL do you use on your laptop to reach the server, and which port is it listening on inside the container?
(c) You add `uvicorn main:app --port 8000` after the image name. What does that change, and what happens when you `curl` the server?

---

## 6. Practice: debugging

For each one: **find the line that's wrong, and explain step by step how it causes the symptom.** You don't need to write the corrected code. Answers are in [section 8.3](#83-debugging); they also show the correct version, for reference.

### G1. Bad tokens get through (FastAPI)

```python
def require_player(username: str, authorization: str = Header(default="")):
    if not authorization.startswith("Bearer "):
        return HTTPException(status_code=401, detail="Valid authentication token required")
    token = authorization[len("Bearer "):]
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
    except JWTError:
        return HTTPException(status_code=401, detail="Valid authentication token required")
    if payload.get("username") != username:
        return HTTPException(status_code=401, detail="Valid authentication token required")
```

**Symptoms:** every player route is attached with `dependencies=PLAYER_ONLY`, but a request with no token, a forged token or another player's token is never refused with `401`. It gets `200`, or a game `400`, as if the token were fine.

### G2. Good tokens get refused (FastAPI)

```python
def require_player(username: str, authorization: str = Header(default="")):
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Valid authentication token required")
    token = authorization.split(" ")[0]
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
    except JWTError:
        raise HTTPException(status_code=401, detail="Valid authentication token required")
    if payload.get("username") != username:
        raise HTTPException(status_code=401, detail="Valid authentication token required")
```

**Symptoms:** requests with no token, a forged token or another player's token are refused with `401`, as they should be. But a request with the player's own valid token is refused with `401` too, so real players can't play at all.

### G3. A server that always starts (Node)

```js
const JWT_SECRET = process.env.JWT_SECRET || 'obu-campus-adventure-secret-key-2024';
```

**Symptom:** none that anyone notices. The server starts and every login works, even on a laptop where `.env` was never created.

Explain what's wrong with this line, and what an attacker who has read the course's Git history can do to this server. What should the server do instead when `JWT_SECRET` is missing?

### G4. A successful registration shown as a failure (review: `fetch()`)

```js
const response = await fetch(`${NODE_BASE}/api/auth/register`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username, password, email }),
});
if (response.status !== 200) {
    showError("Registration failed.");
    return;
}
showMessage("Account created. Log in below.");
```

**Symptom:** every registration shows "Registration failed." Clicking Register again shows "Registration failed." too. Which line is wrong? Was the account created? What status does the second click get?

### G5. Slow builds (Dockerfile)

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
RUN useradd --no-create-home appuser
USER appuser
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Symptom:** the image works, but every time you change one line of `main.py` and rebuild, the build reinstalls every library and takes over a minute. A classmate's builds take two seconds.

### G6. The server is running, but nobody can reach it (Dockerfile)

```dockerfile
CMD ["uvicorn", "main:app", "--port", "8000"]
```

**Symptom:** `docker run --rm -p 8000:8000 --env-file .env odyssey-fastapi` starts, and the log says `Uvicorn running on http://127.0.0.1:8000`. But `curl http://localhost:8000/` from your laptop fails with `Connection reset by peer`.

### G7. A secret in the image (`.dockerignore`)

```
__pycache__/
*.pyc
.venv/
tests/
.git
```

**Symptom:** nothing goes wrong when you run it. But when you open a shell inside the running container (`docker exec -it fastapi sh`), `ls -la /app` lists a `.env` file. Which line is **missing**, and why does it matter once this image is uploaded or shared?

### G8. Undefined on the screen (review: `fetch()`)

```js
async getSession(username) {
    const response = await fetch(`${API_BASE}/api/game/session/${user(username)}`);
    const data = response.json();
    if (!response.ok) {
        throw new ApiError(response.status, data.detail);
    }
    return data;
},
```

**Symptom:** the game loads, but the header shows `undefined` for HP and Chapel Credits, and the Adventure log says "Something went wrong. Check the browser console."

### G9. An error shown as a player (review: `fetch()`)

```js
async function getPlayer(username) {
    const response = await fetch(`${API_BASE}/api/players/${encodeURIComponent(username)}`);
    const data = await response.json();
    return data;
}
```

**Symptom:** looking up `senior` works. Looking up `nobody` shows "undefined has undefined points." instead of an error, and the Network tab shows the request got `404`.

### G10. A 422 from a POST (review: `fetch()`)

```js
const response = await fetch(`${API_BASE}/api/points/${encodeURIComponent(username)}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: { points },
});
```

**Symptom:** every request gets `422`. In the Network tab, the request's **Payload** shows `[object Object]`.

### G11. One route left open (FastAPI)

```python
@app.post("/api/items/use/{username}", dependencies=PLAYER_ONLY)
def use_item(username: str, request: dict = Body(...)):
    ...

@app.post("/api/game/graduate/{username}")
def graduate(username: str):
    ...
```

`require_player` is correct. **Symptom:** `POST /api/game/graduate/bison42` with **no token** answers `400` ("not at the Registrar's Office...") instead of `401`. Every other player route answers `401` without a token.

---

## 7. Practice: interaction diagrams

### How to read the diagrams

**Sequence diagrams** show messages between participants, in time order from top to bottom.

| You see | It means |
|---|---|
| A box at the top (`Browser`, `Node :3000`) | A participant: something that sends or receives messages |
| Solid arrow `->>` | A **request** (or a call) |
| Dashed arrow `-->>` | A **response** (or a return) |
| An arrow from a participant to itself | Work it does on its own, such as hashing a password |
| `Note over` | A comment, often what the browser stores |
| `alt` / `else` | Only **one** of the branches happens |
| `opt` | This part may or may not happen |
| `loop` | This part repeats |
| Numbers on arrows | Step numbers, so questions can refer to them |

**Flowcharts** show decisions. A diamond is a yes/no question; follow the arrow for the answer.

Answers are in [section 8.4](#84-interaction-diagrams).

### D1. The whole lifecycle

```mermaid
sequenceDiagram
    autonumber
    participant B as Browser
    participant N as Node :3000
    participant F as FastAPI :8000

    B->>N: POST /api/auth/login {username, password}
    N->>N: compare password with the bcrypt hash
    N-->>B: 200 {token, user}
    Note over B: ???
    B->>F: POST /api/game/start/bison42
    F-->>B: 200 {message, location}
    B->>F: POST /api/map/move/bison42 {destinationNode}
    F-->>B: 200 room
    B->>F: GET /api/game/session/bison42
    F-->>B: 200 {inventory, hp, maxHp, chapelCredits, currentLocation}
```

(Arrow 2, Node checking the password, counts as a numbered arrow.)

(a) Which numbered arrows must carry `Authorization: Bearer <token>`? Which request must not, and why?
(b) What does the browser keep in the `???` note after arrow 3, and where?
(c) There is no arrow between Node and FastAPI. How does FastAPI check the token in arrow 4 without asking Node?
(d) Between arrows 7 and 8, the FastAPI server restarts. What does arrow 9 contain, and why?
(e) The token expired just before arrow 6. What is arrow 7 instead, and which check in `require_player` produced it?

### D2. Find the mistakes

A student drew this diagram of Milestone 8. It has **five** mistakes. Find each one, say why it's wrong, and say what the arrow should be.

```mermaid
sequenceDiagram
    autonumber
    participant B as Browser
    participant N as Node :3000
    participant F as FastAPI :8000

    B->>F: POST /api/auth/login {username, password}
    F->>N: GET /api/auth/verify/:token
    N-->>B: 201 {token}
    B->>F: POST /api/map/move/bison42 {destinationNode, token}
    F-->>B: 200 room
    B->>N: POST /api/auth/logout {token}
    N-->>B: 200 logged out
```

### D3. A dependency at work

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

(a) Where does FastAPI get the two values it passes to `require_player`?
(b) In the `else` branch, why can't the player's location change?
(c) Suppose instead the check were written as the **last** lines inside `move_to_room`, after it updates `user["current_location"]`. Redraw (or describe) how the `else` branch would change. What would the client see, and what would have happened to the game anyway?
(d) The client calls `GET /api/items` instead. Which participants appear in that diagram?

### D4. The decision, as a flowchart

```mermaid
flowchart TD
    R["Request to a /{username} route"] --> A{"A: Authorization header<br/>starts with 'Bearer '?"}
    A -->|no| X1["401"]
    A -->|yes| SIG{"B: signature matches<br/>JWT_SECRET?"}
    SIG -->|no| X2["401"]
    SIG -->|yes| EXP{"C: exp still in<br/>the future?"}
    EXP -->|no| X3["401"]
    EXP -->|yes| U{"D: payload username<br/>== {username} in the URL?"}
    U -->|no| X4["401"]
    U -->|yes| OK["Run the route"]
```

For each request to `GET /api/game/session/bison42`, write the diamond that stops it (A, B, C or D), or "runs":

| # | Request | Stopped at |
|---|---|---|
| 1 | No `Authorization` header | |
| 2 | `Authorization: bearer <bison42's token>` (lowercase b) | |
| 3 | bison42's token with one extra character on the end | |
| 4 | A token signed with `"obu-campus-adventure-secret-key-2024"` (the server uses a random secret) | |
| 5 | bison42's token, 25 hours after login | |
| 6 | eagle7's genuine token | |
| 7 | bison42's token with the payload edited to say `"exp": 9999999999` | |
| 8 | bison42's genuine token | |

Which diamonds are **authentication**, and which is **authorization**?

### D5. Why one copy of the game?

```mermaid
sequenceDiagram
    autonumber
    participant B as Browser
    participant ALB as Load balancer
    participant F1 as FastAPI task 1
    participant F2 as FastAPI task 2

    B->>ALB: POST /api/game/start/bison42
    ALB->>F1: forward
    F1-->>B: 200 (new game at bison_hill)
    B->>ALB: POST /api/map/move/bison42 {raley_chapel}
    ALB->>F2: forward
    F2-->>B: 200 (F2 made a new game at bison_hill, then moved it)
    B->>ALB: GET /api/game/session/bison42
    ALB->>F1: forward
    F1-->>B: 200 currentLocation: ???
```

(a) What is `currentLocation` in arrow 9, and why?
(b) Why did arrow 6 succeed even though task 2 never saw arrow 1?
(c) How many copies of the FastAPI server does the course run, and why?
(d) Name one way to make two copies safe.

---

## 8. Answers

These are model answers. Yours don't have to use the same words, but they should contain the same ideas.

### 8.1 Short answer

**S1.** The server keeps no memory between requests; each one arrives on its own. So every protected request has to carry proof of who sent it. Sending the password every time would expose it constantly, so the client sends a token instead, which it got once at login.

**S2.** Username: the URL path. Destination: the JSON body. Token: the `Authorization: Bearer <token>` header. URLs get written to server logs, browser history and network logs, where other people can read them; headers such as `Authorization` aren't normally logged.

**S3.** No. A 401 is still a response, so `fetch()` returns it with `response.ok` set to `false`. `request()` checks `response.ok`, and when it's false throws an `ApiError` with the status (401) and FastAPI's `detail` message.

**S4.** An origin is the scheme, host and port together. The **server decides** (its CORS headers, such as `Access-Control-Allow-Origin`), and the **browser enforces** (it refuses to hand a page a response it isn't allowed to read). CORS only restrains pages in browsers; `curl` and scripts ignore it. What keeps attackers out of player routes is the token check.

**S5.**

| The player... | Server | Method and route | Token? |
|---|---|---|---|
| creates an account | Node | `POST /api/auth/register` | No: they don't have one yet |
| logs in | Node | `POST /api/auth/login` | No: this is where they get it |
| moves to Raley Chapel | FastAPI | `POST /api/map/move/{username}` | Yes |
| looks up the item catalog | FastAPI | `GET /api/items` | No (public; sending it is harmless) |
| logs out | Neither | Remove `token` and `username` from `sessionStorage` | — |

**S6.** The live game is gone: FastAPI keeps it in memory, so after the restart the player is back at Bison Hill with 100 HP. The account survives: Node writes it to `users.json` on disk, and reads the file again after a restart.

**S7.** Advantages: no extra network request for every game action; the game still works if Node is down; the token never goes into a URL. Risk: FastAPI now holds `JWT_SECRET`, so there are two copies of the master key, and a leak from either lets an attacker sign tokens both servers accept.

**S8.** Confidentiality: reading `users.json` (emails and password hashes). Integrity: moving someone else's character, or restarting their game. Availability: flooding the login route so bcrypt keeps the server busy, or a bug that wipes every account.

**S9.** The browser is on the untrusted side of the trust boundary: the player controls it, and can skip the page entirely and send any request with `curl`. The client's check (showing only adjacent rooms) is a convenience. Only the server's check is security, because it's the only one the player can't bypass.

**S10.** User enumeration. If the messages differed, an attacker could first find out which usernames exist, then spend their guesses only on those. With one message, a failed login tells them nothing about whether the account exists.

**S11.** Fail closed: when something is missing or wrong, refuse. Fail open: carry on as if nothing were wrong. Fail closed: both servers refuse to start without `JWT_SECRET`; a bad token gets 401. Fail open: a fallback secret written in the code, which lets the server run (with a secret everyone knows) when `JWT_SECRET` is missing.

**S12.** No. Testing a system you don't own without written permission can break the law (in the U.S., the Computer Fraud and Abuse Act) and university policy, even with good intentions. Tell the classmate (or the instructor) privately: responsible disclosure.

**S13.** Not directly: the file holds bcrypt hashes, not passwords, and a hash can't be reversed. They can still guess: hash a guess with each user's salt and compare. bcrypt's cost factor makes each guess slow, and the salt means each user must be attacked separately.

**S14.** bcrypt makes up a new random salt for each password, so the hashes differ. The salt is stored inside the hash string, so at login `compareSync` reads it back out, hashes the typed password with that salt and cost, and compares.

**S15.** `12` is the cost factor. Each +1 doubles the work, so 12 is about 4 times slower than 10. A player pays the cost once per login (a fraction of a second); an attacker trying a billion guesses pays it a billion times.

**S16.** (a) Encoding (Base64URL). (b) Hashing (bcrypt). (c) Encryption. (d) Encoding.

**S17.** Header, payload, signature. The header and payload are only Base64URL-encoded, so anyone can read them. So nothing secret goes in the payload: no passwords, no private information.

**S18.** 401. The signature was computed from the **original** header and payload with `JWT_SECRET`. When the server recomputes it from the edited payload, it doesn't match (any change gives a completely different HMAC), so `require_player`'s `jwt.decode` raises `JWTError` and FastAPI answers 401 before the route runs. An attacker would need `JWT_SECRET` to compute a valid signature for the new payload.

**S19.** Whoever holds (bears) the token gets in; the server doesn't check who is sending it. A stolen token works for the thief exactly as for the owner, until it expires.

**S20.** Yes. The token stays valid until its `exp` time: the servers check only the signature and `exp`, and keep no list of tokens to cross off. Logging out only removed the page's copy. Real systems use short-lived tokens with refresh tokens, or a blocklist of cancelled tokens.

**S21.** A function FastAPI runs before the route, attached with `Depends(...)`. If it raises an `HTTPException`, FastAPI sends that error and never calls the route. Since all the code that changes the game is inside the route, nothing changes.

**S22.** `username` from the `{username}` in the route's path (the names match). `authorization` from the request's `Authorization` header; it's `""` if there isn't one.

**S23.** It holds no player's data. It returns the starting map from `landmarks.json`, which is the same for everyone. Routes are protected because they act on one player, not because they have a path parameter.

**S24.** A Dockerfile is the recipe; an image is the read-only package built from it (code, runtime, libraries, start command); a container is a running copy of an image. Yes: one image can run as many containers as you like.

**S25.** A virtual machine includes a whole operating system of its own (its own kernel) on imitated hardware. A container is an ordinary program on the host, sharing the host's kernel, fenced off so it sees only its own files, libraries and ports.

**S26.** Images get copied, pushed to registries and run on other machines, so anything in one is readable by anyone who has it. Secrets stay outside and arrive as environment variables when the container starts. `.dockerignore` makes sure `COPY . .` doesn't copy `.env` into the image by accident.

**S27.** By default uvicorn listens on `127.0.0.1`, which accepts connections only from the same computer. Inside a container, "the same computer" is the container, so traffic forwarded from your laptop can't get in. `0.0.0.0` listens on all the container's network connections. No: who can reach it is still decided by published ports (`-p`) and, on AWS, security groups.

**S28.** Computers, storage and other services you use on demand from a provider, through an API, paid for by use. IaaS: EC2 (you manage the virtual machine). PaaS: Fargate (you bring a container; AWS runs it). SaaS: Gmail (you just use it).

**S29.** AWS: the data centers, the hardware, and the security of the services themselves. You: your code, your data, your IAM roles and policies, your secrets.

**S30.** You pay for what's running whether or not anyone is using it, so anything you forget to turn off keeps costing money. Budgets and billing alerts warn you when spending passes a limit, and the `owner` tag on everything a student creates shows whose resources are whose on the bill.

**S31.** Any three of: EC2, ECS on Fargate, Elastic Beanstalk, App Runner, Lambda. The trade-offs are control, cost and effort. With Fargate, AWS supplies and manages the machines, so there are no servers to set up or patch.

**S32.** A region is a geographic area with its own AWS data centers (the course uses `us-east-1`, N. Virginia). An availability zone is one of the separate groups of data centers inside a region; spreading across zones keeps a service running if one fails.

**S33.** Game state lives in each task's memory. With two copies, the load balancer sends a player's requests to either one, so they alternate between two different games: the player jumps between rooms, and moves fail as "not adjacent."

### 8.2 Code explanation and tracing

**E1.** (a) It returns `None`, and FastAPI goes on to run the route. (b) First `raise`: no header; no `Bearer `. Second `raise` (`JWTError`): garbled; other secret; edited payload; expired. Third `raise`: another player's token. (c) `ExpiredSignatureError` is a subclass of `JWTError`. (d) So the client can't tell which check failed, and the page handles every refusal the same way. (e) Both: `require_player` passes, then `move_to_room` runs and refuses the move with 400 (`Cannot move directly from bison_hill to thurmond_hall`).

**E2.** (a) It reads `.env` and puts each `NAME=value` into `os.environ`. Building the path from `__file__` finds the `.env` next to `main.py` no matter which folder uvicorn starts in. (b) Both raise `RuntimeError` and the server refuses to start (`if not JWT_SECRET` catches `None` and `""`). (c) A default written in the code is known to everyone who reads the code. If `.env` is missing, the server quietly runs with it, and anyone can sign a token for any player with it, as in Task 7.2. (d) No. `--reload` watches `.py` files, not `.env`, and the secret is read only at startup. Restart uvicorn.

**E3.** 1: 200. 2: 401 (login answers 401 for a missing field). 3: 409. 4: 400. 5: 200. 6: 401 (`startswith("Bearer ")` is case-sensitive). 7: 200. 8: 400 (token is fine; the move isn't adjacent). 9: 401 (genuine token, wrong player).

**E4.** (a) `1`, `A`, `2`, `4`, `B`, `3 9`. Calling `loadMap()` runs it right away until its first `await`, so `A` prints before `2`. At the `await`, `loadMap` hands back a promise and `startUp` goes on to print `2`. At `startUp`'s own `await`, `startUp` pauses and returns, so the last line of the file prints `4`. When the response arrives, `loadMap` resumes (`B`) and returns the landmarks, which settles the promise, so `startUp` resumes (`3 9`). (b) A pending promise (an `async` function always returns a promise). After the `await`, `landmarks` is the array of 9 landmarks. (c) `landmarks` is the promise itself, not the array. A promise has no `length` property, so the line prints `3 undefined`. (d) `1`, `A`, `2` and `4`. The error rejects `loadMap`'s promise, so `B` never prints; the `await` in `startUp` throws the same error, so `3` never prints either. Nothing catches it, so the console shows an **"Uncaught (in promise)"** error.

**E5.** (a) Every line except `CMD` runs at build time (`EXPOSE` and `USER` just record settings). `CMD` runs when a container starts. (b) `FROM`, `WORKDIR`, `COPY requirements.txt` and `RUN pip install` are `CACHED`: they and every step before them are unchanged. `COPY . .` copies a changed `main.py`, so it and every step after it run again. (c) Everything from `COPY requirements.txt .` on, including the slow `pip install`. (d) No; `EXPOSE` only documents the port. Publishing it with `-p 8000:8000` does. (e) Any two of: `.env`, `tests/`, `.venv/`, `__pycache__/`, `.git`. `.dockerignore` keeps them out.

**E6.** (a) `--rm`: delete the container when it stops. `-p 9000:8000`: forward port 9000 on the laptop to port 8000 in the container. `--env-file .env`: hand in the settings as environment variables. `--name fastapi`: name the container. `odyssey-fastapi`: the image. (b) `http://localhost:9000`; the server listens on 8000 inside. (c) Anything after the image name replaces the `CMD`, so uvicorn starts without `--host 0.0.0.0` and listens only on `127.0.0.1` inside the container. `curl` fails with `Connection reset by peer` (or `Empty reply from server`).

### 8.3 Debugging

**G1.** All three lines use `return HTTPException(...)` instead of `raise`. A dependency's return value is ignored, so the route always runs. Correct version, for reference: `raise HTTPException(status_code=401, detail="Valid authentication token required")` in all three places.

**G2.** `authorization.split(" ")[0]` is the word `"Bearer"`, not the token. `jwt.decode("Bearer", ...)` always fails, so every request, even a valid one, gets 401. Correct version, for reference: `token = authorization[len("Bearer "):]` (or `authorization.split(" ")[1]`).

**G3.** The fallback string is in the course's Git history, so everyone knows it. On any laptop without `.env`, the server signs and verifies with it, so an attacker can sign `{ username: "eagle7" }` with that string and the server accepts it as eagle7's genuine token. Correct version, for reference: remove the fallback (`const JWT_SECRET = process.env.JWT_SECRET;`) and make the server refuse to start when it's missing (fail closed), as `server.js` does.

**G4.** Register answers **201 Created**, not 200, so `response.status !== 200` is true even on success. The account **was** created. The second click gets **409** (username taken), which also shows "Registration failed." Correct version, for reference: `if (!response.ok) {` (any 2xx is success).

**G5.** `COPY . .` comes **before** `RUN pip install`. Changing `main.py` changes what `COPY . .` copies, so its cached result can't be reused, and neither can any step after it, including the install. Correct version, for reference: `COPY requirements.txt .` and `RUN pip install ...` first, then `COPY . .`.

**G6.** The `CMD` has no `--host 0.0.0.0`, so uvicorn listens on `127.0.0.1`, which inside the container means only the container itself. Docker forwards your request into the container, but nothing is listening for it there, so the connection is reset. Correct version, for reference: `CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]`.

**G7.** `.env` is missing from `.dockerignore`, so `COPY . .` copies it, with `JWT_SECRET`, into the image. Once the image is uploaded to a registry or shared, anyone who can pull it can read the secret and sign a token for any player. Images are made to be copied; secrets must arrive at run time instead.

**G8.** `const data = response.json();` is missing `await`. `response.json()` returns a promise, so `data` is a promise, not the session: `data.hp` and `data.chapelCredits` are `undefined`, and the page fails when it tries to use them. Correct version, for reference: `const data = await response.json();`.

**G9.** There's no `response.ok` check between reading the body and returning it. `fetch()` doesn't throw on a 404, so the function returns the error body `{"detail": "No player named 'nobody'"}` as if it were a player; it has no `username` or `points`. Correct version, for reference: `if (!response.ok) { throw new Error(data.detail); }` before `return data;`.

**G10.** `body: { points }` passes an object instead of JSON text. A request body has to be text, so the browser turns the object into the string `[object Object]`, which isn't valid JSON, and FastAPI answers 422. Correct version, for reference: `body: JSON.stringify({ points })`.

**G11.** The graduate route's decorator has no `dependencies=PLAYER_ONLY`, so `require_player` never runs for it. Requests with no token, or a bad one, reach the route; only its game rules turn them away (400). Writing the check once in a dependency doesn't help a route it isn't attached to. Correct version, for reference: `@app.post("/api/game/graduate/{username}", dependencies=PLAYER_ONLY)`.

### 8.4 Interaction diagrams

**D1.** (a) Must carry the token: 4, 6 and 8 (every FastAPI player route). Must not: arrow 1, the login, because the player doesn't have a token yet (they send the password instead). (b) The token (and the username), in `sessionStorage`. (c) It verifies the signature with its own copy of `JWT_SECRET`, the same secret Node signed with; a JWT proves itself. (d) A fresh game: Bison Hill, 100 HP, no credits, empty inventory. FastAPI keeps games in memory, so the restart lost bison42's game, and the session route creates a default one. (e) Arrow 7 is `401 {"detail": "Valid authentication token required"}`, from the `jwt.decode` check (the `exp` claim is in the past, so it raises `JWTError`).

**D2.**
1. **Arrow 1:** login goes to **Node**, not FastAPI: `B->>N: POST /api/auth/login`.
2. **Arrow 2:** FastAPI never calls Node. The servers never talk; FastAPI checks the token itself with the shared secret. Remove the arrow.
3. **Arrow 3:** login answers **200**, not 201: `N-->>B: 200 {token, user}`, in reply to the browser's own request.
4. **Arrow 4:** the token goes in the `Authorization: Bearer` **header**, never in the body: `{destinationNode}` plus the header.
5. **Arrow 6:** there's no logout route, and no request at all. Logging out is the browser removing the token from `sessionStorage`; the token itself stays valid until it expires. (Arrow 7 goes too.)

**D3.** (a) `username` from the `{username}` in the path; `authorization` from the `Authorization` header. (b) `move_to_room` never runs, and it's the only code that changes the player's location. (c) The route would run first: the location would change, and only then would the check send 401. The client would see a 401, but the move would already have happened: a refused request would still change the game. (d) Only the client and FastAPI (and the route function). `/api/items` has no dependency, so `require_player` doesn't appear.

**D4.** 1: A. 2: A (case-sensitive). 3: B. 4: B. 5: C. 6: D. 7: B (editing the payload breaks the signature, so it never reaches C). 8: runs. A, B and C are authentication; D is authorization.

**D5.** (a) `bison_hill`. Task 1 only saw the start; the move happened in task 2's memory. (b) Task 2 had no game for `bison42`, so FastAPI created a default one at Bison Hill (create-on-read), and Raley Chapel is next to Bison Hill. (c) Exactly one, because each copy keeps its own games in memory. (d) Move game state out of memory into a database every task shares (sticky sessions are a stopgap).
