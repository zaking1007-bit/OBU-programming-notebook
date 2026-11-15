# Security: Why It Matters and How Things Get Broken

This is your first look at **security**: protecting a system and the people who use it from someone trying to misuse it. You don't need any background. Every idea here is shown with something from **OBU Campus Odyssey**, the game you've been building: its two servers, its login, its saved games, and its web page.

Read this before the authentication tutorials. `AUTHENTICATION.md` (Milestone 7) and `FASTAPI_AUTHORIZATION.md` (Milestone 8) then have you try many of these attacks yourself, on your own servers, and fix some of them. Each section below says where.

**Version 1.0, 2026-11-15.** Later changes will be listed in the [Revision History](#revision-history) at the end.

**These concepts are on the final exam.** The questions at the end are good practice.

---

## 1. Why security matters, even for a class game

It's tempting to think "nobody is going to attack a campus text adventure." Here's why that's the wrong way to think about it.

**People reuse passwords.** When a classmate registers for your game, there's a good chance they type the same password they use for their email or their bank. If your game leaks that password, the damage isn't to the game. It's to their email. You're responsible for whatever your users trust you with, not just what *you* think it's worth.

**Attackers don't pick targets by hand.** Most attacks are automated. Programs scan the internet around the clock for servers with known weaknesses, and search public GitHub repositories for secret keys someone accidentally committed. They don't care whether the server runs a bank or a game.

**Habits carry over.** The way you write this project is the way you'll write the next one, which may hold medical records or payment details. Learning to ask "how could someone misuse this?" now is much cheaper than learning it after a breach.

**Security bugs are just bugs.** Almost every weakness in this document is an ordinary programming mistake: a missing `if`, an error message that says too much, a default value nobody changed. You don't need to be a hacker to find them or fix them. You need to know what to look for.

---

## 2. The words security people use

| Term | Meaning | Example in this project |
|---|---|---|
| **Asset** | Something worth protecting | Users' passwords, the `JWT_SECRET`, saved games |
| **Threat** | Someone or something that could cause harm | A classmate who wants to mess with your game |
| **Vulnerability** | A weakness that could be used to cause harm | The server accepts a save with `"hp": 9999` |
| **Attack** (or **exploit**) | Actually using a vulnerability | Sending that save with `curl` |
| **Attacker** | The person (or program) attacking | Also called an *adversary* or *threat actor* |
| **Attack surface** | Every place an attacker can try to get in | Every route on both servers, the web page, the `.env` files, your GitHub repo |
| **Risk** | How likely an attack is, times how bad it would be | A guessable password on an admin account is high risk |
| **Defense** (or **control**) | Something that stops or limits an attack | Hashing passwords, checking tokens |

### The three things you're protecting: C, I, A

Security people group almost every goal into three words, called the **CIA triad** (nothing to do with the spy agency):

| | Means | Broken when... | In this project |
|---|---|---|---|
| **Confidentiality** | Only the right people can **read** it | Someone sees data they shouldn't | Someone reads `users.json`, or another player's saved game |
| **Integrity** | Only the right people can **change** it, and changes are correct | Data is changed without permission, or corrupted | Someone moves your character, or saves `"hp": 9999` into your save |
| **Availability** | It **works** when the right people need it | The system is down or too slow to use | Someone floods your server with requests, or a bug wipes every account |

When you look at any attack below, ask: which of the three does it break?

### Authentication and authorization

Two words you'll use constantly, and that are easy to mix up:

- **Authentication** answers **"who are you?"** Logging in with a username and password is authentication.
- **Authorization** answers **"are you allowed to do this?"** Being logged in as `bison42` doesn't mean you may read `eagle7`'s saved game.

A system needs both. Many real breaches happen because a system checked the first and forgot the second.

---

## 3. Think like an attacker: a threat model of the game

A **threat model** is a structured way of asking "what could go wrong?" before an attacker answers it for you. It has four questions.

### Question 1: What are we building?

```mermaid
flowchart LR
    subgraph U["Untrusted: the player controls these"]
        B["Browser<br/>(your page, DevTools,<br/>sessionStorage)"]
        C["curl, scripts,<br/>any program"]
    end
    subgraph T["Trusted: you control these"]
        N["Node.js :3000<br/>login, saves"]
        F["FastAPI :8000<br/>the live game"]
        UJ[("users.json")]
        SJ[("sessions.json")]
        E[(".env files<br/>JWT_SECRET")]
    end
    B -->|HTTP| N
    B -->|HTTP| F
    C -->|HTTP| N
    C -->|HTTP| F
    N --> UJ
    N --> SJ
    N -.- E
    F -.- E
```

The line between the two boxes is a **trust boundary**: a place where data crosses from something you don't control into something you do. **Every request that crosses it must be checked**, because anything on the left can be anything at all.

Notice that the browser is on the **untrusted** side, even though you wrote the page. The page runs on the player's computer. They can open DevTools and change any variable, edit `sessionStorage`, or skip the page entirely and send requests with `curl`, which you've been doing since Milestone 1. Your servers can't tell the difference between your page and a script someone wrote to cheat.

### Question 2: What can go wrong?

Start with the **assets** and ask who would want each one.

| Asset | Where it lives | Why someone wants it | Which of C, I, A |
|---|---|---|---|
| Passwords | `users.json` (hashed) | Log in as that player, **or** try the same password on their email | C |
| Email addresses | `users.json` | Spam, phishing, or connecting a username to a real person | C |
| `JWT_SECRET` | Both `.env` files | Make a valid token for **any** user: the master key | C, I |
| A player's token | The browser's `sessionStorage` | Act as that player for up to 24 hours | C, I |
| Saved games | `sessions.json` | Read someone's progress, or overwrite it | C, I |
| Live game state | FastAPI's memory | Move someone's character, use up their items, restart their game | I |
| The servers themselves | Your laptop | Keep everyone from playing | A |

Then think about **who** might attack, because different attackers have different abilities:

| Attacker | Can do | Example |
|---|---|---|
| **A curious player** | Use DevTools and `curl` against the servers | Give themselves 8 Chapel Credits |
| **A classmate who knows your username** | Send requests naming *you* | Restart your game before you graduate |
| **Someone on the same Wi-Fi** | Read unencrypted traffic | Copy your password or token as it crosses the network |
| **Someone who finds your GitHub repo** | Read every file you ever committed | Find a `JWT_SECRET` you committed once and deleted later |
| **An automated bot** | Try thousands of requests a minute, forever | Guess passwords from a list of common ones |

### Question 3: What are we going to do about it?

That's most of the rest of this document, and most of Milestones 7 and 8.

### Question 4: Did we do a good job?

You check by **attacking your own system** (only your own: see Section 7). Both tutorials have you do exactly that, and from Milestone 8, `tests/test_auth.py` tries 70 bad-token attacks on your FastAPI server (7 kinds of bad token on each of the 10 player routes) every time you run `pytest`.

---

## 4. Rule number one: never trust the client

If you remember one thing from this document, make it this:

> **The server must check everything the client sends, because the client can send anything.**

The **client** is whatever sends the request: your page, `curl`, or a script. Checks in the page (a disabled button, a hidden field, a JavaScript `if`) are for **convenience**: they make the game pleasant to use. Checks on the server are for **security**: they're the only ones an attacker can't skip.

The game already shows this rule working, and not working.

**Where it works: the game engine.** FastAPI decides what happens: whether a move is to an adjacent room, how much damage an attack does, whether you have 8 Chapel Credits to graduate. The page only *asks*. Try to cheat with `curl`, starting a game at Bison Hill and then jumping straight to the Registrar's Office:

```bash
curl -X POST http://localhost:8000/api/game/start/bison42 -H "Authorization: Bearer $TOKEN"
curl -X POST http://localhost:8000/api/map/move/bison42 \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"destinationNode": "thurmond_hall"}'
```

(Before Milestone 8, leave out the `Authorization` lines. `$TOKEN` is your login token from the Milestone 7 tutorial.)

The answer is `400` with `"Cannot move directly from bison_hill to thurmond_hall"`, no matter what the page would have let you click. That's **server-side validation**, and it's the reason the PRD puts the game's rules in FastAPI instead of in JavaScript.

**Where it doesn't: saved games.** Node's save route stores whatever `gameState` the client sends. This is accepted with `200`:

```json
{"gameState": {"currentRoom": "nowhere", "hp": 9999, "chapelCredits": 8, "inventory": ["diploma"]}}
```

There's no room called `nowhere`, no item called `diploma`, and `hp` can't be above 100. The server never checked. Today that only spoils your own save, because saves are never loaded back into the game (PRD FR-AUTH-04). But if a later version restored saves, every player could graduate in one request. That's an **integrity** failure, caused by trusting the client.

**Where it was missing: who you are.** Before Milestone 8, FastAPI trusted the username in the URL. Anyone could play as anyone by typing a different name. Milestone 8 fixes that: FastAPI trusts only a username it has verified inside a signed token (`FASTAPI_AUTHORIZATION.md` Part 1).

---

## 5. How systems get attacked, with examples from this project

Each attack below has the same four parts: **what it is**, **how it would work here**, **how to defend against it**, and **where you'll see it** in the tutorials.

### 5.1 Guessing passwords

**What it is.** The attacker tries passwords until one works.

- **Brute force**: try every possible password: `a`, `b`, ... `aa`, `ab`, ...
- **Dictionary attack**: try the most common passwords first (`123456`, `password`, `qwerty`...). Lists of millions of real passwords from past breaches are freely available.
- **Credential stuffing**: take username/password pairs leaked from **another** site and try them on yours. It works because people reuse passwords.

**How it would work here.** Nothing slows it down. The login route answers every attempt, forever. On a laptop, a simple loop of `curl` commands tries about 15 passwords a second, over 50,000 an hour. The register route also accepts any password at all, including `a`.

**Defenses.**

- **Rate limiting**: allow only a few attempts per minute from one address or for one account.
- **Lockout or delay** after several failures.
- **Password rules**: a minimum length, and rejecting passwords known from breaches.
- **Multi-factor authentication (MFA)**: also require something the user *has*, such as a code from their phone, so a guessed password isn't enough.
- **The same error for every failure.** Login answers `Invalid credentials` whether the username doesn't exist or the password is wrong. If it said "no such user," an attacker could first find out which usernames exist (called **user enumeration**), then guess passwords only for those. This project already gets that right.

**Where you'll see it.** `AUTHENTICATION.md` Task 4.2 (two wrong answers, one error) and Part 12 (limits of this design).

### 5.2 Stealing the password file

**What it is.** The attacker gets a copy of the stored passwords, through a bug, a backup left somewhere public, or a file committed to GitHub.

**How it would work here.** `users.json` holds every account. If the passwords were stored as typed, one leak would give the attacker every password, ready to try on every player's email.

**Defenses.** Never store the password. Store a **hash**: the output of a one-way function that's easy to compute and practically impossible to reverse. When someone logs in, hash what they typed and compare.

A plain hash isn't enough, though. Two people with the same password get the same hash, and attackers keep huge precomputed tables of hashes of common passwords. So this project uses **bcrypt**, which adds two things:

- A **salt**: random data mixed into each password before hashing, so equal passwords get different hashes and precomputed tables are useless.
- A **cost factor**: bcrypt is deliberately slow. One hash takes a fraction of a second, which you never notice when logging in once, but an attacker trying a billion guesses has to pay that cost a billion times.

**Where you'll see it.** `AUTHENTICATION.md` Part 3: you hash passwords yourself, read a bcrypt hash apart, and time the cost factor.

### 5.3 Listening on the network (eavesdropping)

**What it is.** The attacker reads data as it travels between the browser and the server. On shared Wi-Fi (a café, a dorm) that can be surprisingly easy.

**How it would work here.** Local development uses plain **HTTP**, which sends everything as readable text: passwords at login, and tokens on every request after that. Anyone who can see the traffic can copy them. (When your browser talks to `localhost`, the traffic never leaves your laptop, which is why HTTP is acceptable for development. Both servers also **listen** only on `localhost` (address `127.0.0.1`), so no other computer can connect to them at all. That's a setting, not a law of nature: earlier versions of the Node server listened on every network the laptop was on, so anyone on the same campus Wi-Fi could reach its port 3000, in plain HTTP. Start a server with `HOST=0.0.0.0` (Node) or `--host 0.0.0.0` (uvicorn) and that's true again.)

**Defenses.** **HTTPS**: HTTP with encryption, so anyone in between sees only scrambled data. Every real deployment must use it. The project switches to HTTPS when it's deployed to AWS (PRD FR-AWS-05).

### 5.4 Stealing a token

**What it is.** After login, the token is the key. Whoever has it *is* that player as far as the servers are concerned. It's a **bearer token**: like a concert wristband, it works for whoever is wearing it.

**How it would work here.**

- **Over the network**, as in 5.3.
- **From the browser.** The page keeps the token in `sessionStorage`, which any JavaScript running on the page can read. If an attacker gets their own script onto your page (5.9), it can send them your token.
- **From a URL.** Node's test route `GET /api/auth/verify/:token` puts the token in the URL. URLs get written to server logs and browser history, where other people may read them.
- **Long life, no take-backs.** A stolen token works for 24 hours, and "logging out" only deletes the page's copy. The thief's copy still works.

**Defenses.** HTTPS; keeping tokens out of URLs (send them in the `Authorization` header, as the project does everywhere else); short expiry times with **refresh tokens**; storing tokens in `HttpOnly` cookies that JavaScript can't read; and preventing XSS (5.9).

**Where you'll see it.** `AUTHENTICATION.md` Task 8.2 (watch a token expire), Task 8.3 (does logout log you out?), and Part 9 (the token in the browser).

### 5.5 Forging a token

**What it is.** Instead of stealing a token, the attacker makes one.

**How it would work here.** A JWT's payload is just Base64-encoded JSON, not encrypted. Anyone can decode it, change `"username": "bison42"` to `"eagle7"`, and encode it again. What stops this is the **signature**: a code computed from the token's contents and the secret key. Change one character of the payload and the signature no longer matches, so the server rejects it.

That makes the secret key the whole game. Three ways it gets lost:

- **A secret written in the code.** Earlier versions of the Node server fell back to a fixed string when `JWT_SECRET` wasn't set. Everyone who read the code knew it, so anyone could sign a token for any player. Node now **refuses to start** without a real secret, and in Milestone 8 you make FastAPI do the same.
- **A secret committed to Git.** Deleting a file later doesn't help: it's still in the history, and bots scan public repositories for exactly this. That's why `.env` is in `.gitignore`.
- **Too many copies.** From Milestone 8, both servers hold the same secret. Anyone who steals it from **either** one can make tokens that **both** accept.

**Defenses.** A long, random secret, kept out of the code and out of Git; servers that refuse to run without one; and, in bigger systems, signing with a **private key** only the login service has, while other services check with a **public key** that can't sign (PRD FR-AWS-09).

**Where you'll see it.** `AUTHENTICATION.md` Part 7 (try to forge a token; the master key) and `FASTAPI_AUTHORIZATION.md` Tasks 3.4–3.5 (you hold the master key; the `alg: none` trick).

### 5.6 Broken access control: using someone else's stuff

**What it is.** The system checks **who** you are but not **what** you're allowed to touch. It's one of the most common serious weaknesses in real web applications, and it sits at the top of the **OWASP Top 10**, a widely used list of the most critical web security risks.

A common form is changing an ID in a request. If `GET /api/sessions/bison42` returns your save, what does `GET /api/sessions/eagle7` return? If the answer is "eagle7's save," the system has an **insecure direct object reference**.

**How it would work here.** Node's save routes check two things: that the token is genuine (authentication), **and** that the token's username matches the username in the URL (authorization). Remove the second check and `bison42` can read and overwrite `eagle7`'s save with a perfectly valid token. Before Milestone 8, FastAPI checked neither, so anyone could play anyone's game.

**Defenses.** Check authorization on **every** request that touches someone's data, on the server, using an identity you've verified (the signed token), never one the client simply states (the URL or body). Put the check in one place that every route uses (FastAPI's `dependencies=PLAYER_ONLY`) so it's hard to forget, and test it (`tests/test_auth.py` tries another player's token on every route).

**Where you'll see it.** `AUTHENTICATION.md` Task 8.1 (remove the authorization check) and `FASTAPI_AUTHORIZATION.md` Parts 1 and 6.

### 5.7 Saying too much: information leakage

**What it is.** The system hands out information that helps an attacker: in error messages, logs, or responses.

**How it would work here.** Send a register or login request with a field missing, and the error repeats back everything you sent, **including the password**:

```json
{"error": "Missing required fields", "fields": {"username": "bison42", "password": "hunter2"}}
```

Error responses get logged, shown on screen, and saved in browser history and DevTools, so that password can end up in places other people read.

Other common leaks: error pages that show the server's code or file paths, messages that reveal whether a username exists (5.1), and server logs that record passwords or tokens.

**Defenses.** Error messages that say what went wrong without repeating secrets ("`password` is required," not the password); generic messages to the client with details only in the server's own log; and never logging secrets.

**Where you'll see it.** `AUTHENTICATION.md` Task 11.1 (find and fix a password leak).

### 5.8 Breaking the data: integrity and availability bugs

Not every security problem involves a clever attacker. Some are bugs that destroy data on their own, and an attacker only has to trigger them.

**How it would work here.**

- **Corrupt file, total loss.** If `users.json` is damaged (a stray character, a half-written file), the server treats it as **empty** instead of stopping. The next person to register is saved into that empty list, and the server writes it over the real file. **Every other account is gone.** That's an availability and integrity failure caused by **failing open**: carrying on as if nothing were wrong.
- **Unchecked saves** (Section 4): the server stores nonsense as if it were real.
- **Two writes at once.** Node reads the whole file, changes it, and writes it back. If two saves arrive at the same moment, one can overwrite the other. A database prevents this; the AWS milestones replace the files with one (PRD FR-AWS-04).

**Defenses.** **Fail closed**: when something is wrong, stop and report an error rather than continue with bad data. Validate data before storing it. Keep backups. Use storage built for many users at once.

**Where you'll see it.** `AUTHENTICATION.md` Task 11.2 (find and fix a data-loss bug).

### 5.9 Injection and cross-site scripting (XSS)

**What it is.** **Injection** happens when data from a user is treated as **code**. The best-known web form is **cross-site scripting (XSS)**: an attacker gets text containing a `<script>` into a page, and other users' browsers run it.

**How it would work here.** Suppose someone registers the username `<img src=x onerror="alert(1)">`, and a page displays usernames with `element.innerHTML = username`. The browser treats the username as HTML, and the attacker's JavaScript runs on that page. From there it can read `sessionStorage` and send the token anywhere (5.4).

The provided UI shows the player's name with `textContent`, which displays text as text, never as HTML. That one choice blocks this attack.

You'll meet another famous injection, **SQL injection**, when you use a database: user input pasted into a database query can change what the query does.

**Defenses.** Treat user data as data: `textContent` instead of `innerHTML` in the browser, and parameterized queries in databases. Validate input where it arrives (for example, allow only letters, digits and `_` in usernames).

### 5.10 Overloading the system: denial of service

**What it is.** A **denial-of-service (DoS)** attack keeps real users from using the system, usually by sending far more requests than it can handle.

**How it would work here.**

- **Slow work on demand.** Every login runs bcrypt, which is deliberately slow (5.2). A flood of login attempts keeps the server busy hashing and makes it slow for everyone.
- **Memory that only grows.** FastAPI creates a new player session in memory for any username it's asked about. Before Milestone 8, a script could ask about millions of made-up usernames until the server ran out of memory. After Milestone 8, only the owner of a valid token can create their own session, which closes that door.

**Defenses.** Rate limiting, limits on request sizes and on how much a single user can create, and requiring authentication before expensive work.

### 5.11 Secrets, settings and other people's code

**What it is.** Many breaches come from how a system is **set up**, not from the code itself. Security people call this **security misconfiguration**.

**How it would work here.**

- **Secrets in the wrong place**: a `JWT_SECRET` committed to Git, pasted into a chat, or left as the placeholder from `.env.example`.
- **Permissive defaults**: both servers answer with `Access-Control-Allow-Origin: *`. That's their **CORS** setting, and it tells browsers that JavaScript on **any** website may read their responses. Be careful what you conclude from it, though. CORS is a rule that **browsers** enforce on web pages; it isn't a lock on the server. `curl`, scripts and every other non-browser program ignore it completely, so a strict CORS setting would not keep a single attacker out. What protects the servers is checking the token on every request (5.6). A deployed app should still allow only its own page's origin, so other websites can't use your API from their visitors' browsers. That matters most when logins use cookies, which browsers send along automatically.
- **Other people's code.** `npm install` and `pip install` download code written by strangers, and it runs with all your permissions. Attackers sometimes publish packages with names one letter off from popular ones, or take over a real package and add malicious code. That's called a **supply chain attack**.

**Defenses.** Keep secrets in `.env` (never in code or Git), and commit `.env.example` with placeholders instead. Change permissive defaults before deploying. Install only packages you need, double-check their names, pin their versions (`package-lock.json`, `requirements.txt` with `==`), and update them when security fixes come out.

---

## 6. Principles that defend against many attacks at once

You can't memorize every attack. These principles cover most of them.

| Principle | Means | In this project |
|---|---|---|
| **Never trust the client** | Check everything on the server | FastAPI validates every move; it trusts only usernames from a verified token |
| **Defense in depth** | Use several layers, so one failure isn't fatal | Passwords are hashed **and** salted **and** slow; the token is signed **and** expires **and** must match the URL |
| **Least privilege** | Give each part only the access it needs | FastAPI never reads `users.json`; only Node does. (FR-AWS-06 applies this to cloud permissions) |
| **Fail closed** (secure defaults) | When something is missing or wrong, refuse | Node refuses to start without `JWT_SECRET` (FastAPI too, from Milestone 8); a bad token gets `401`, never a guess |
| **Keep secrets secret** | Secrets live outside the code and out of Git | `.env` in `.gitignore`; `.env.example` holds placeholders |
| **Minimize the attack surface** | Fewer ways in means fewer things to defend | Both servers listen only on `localhost`, so other computers can't connect; catalog routes stay public; every route that touches a player is protected |
| **Don't invent your own cryptography** | Use well-tested libraries | bcrypt for passwords, `jsonwebtoken` and `python-jose` for tokens |
| **Say as little as possible in errors** | Help the user without helping the attacker | `Invalid credentials` for both wrong username and wrong password |
| **Test your defenses** | Attack your own system on purpose | `tests/test_auth.py`: 70 bad-token attacks (7 kinds × 10 player routes) on every `pytest` run |

---

## 7. Ethics and the law: attack only what you own

Everything in this course is practiced on **your own servers, on your own laptop**. That's not just a course rule.

- **Testing a system you don't own without permission can break the law**, even if you don't damage anything and even if you "just wanted to see." In the U.S. the main federal law is the **Computer Fraud and Abuse Act**; states and many other countries have their own. Whether a particular test is a crime depends on where you are and what you did, which is exactly why you shouldn't be the one guessing. It can also break the university's acceptable-use policy. The safe rule is simple: test only systems you own, or that you have explicit permission to test.
- **Classmates' servers are off-limits**, unless they and your instructor have both said yes, in writing. "It was only a class project" is not a defense.
- **Real security testers** (often called **penetration testers**) always work under a written agreement that says exactly what they may test and when.
- **If you find a weakness** in someone else's code, tell them or your instructor privately, and give them time to fix it before you tell anyone else. This is called **responsible disclosure**. Don't use it, and don't post it.

The skill you're learning is how to **build** systems that hold up. Knowing how attacks work is part of that, the same way a locksmith has to understand how locks are picked.

---

## 8. The project's weaknesses at a glance

Some of these are deliberate, so you can find them in the tutorials; some are accepted for a class project; some get fixed in later milestones.

| Weakness | Attack it allows | Status | Where |
|---|---|---|---|
| Error messages repeat the password | Information leakage (5.7) | Bug for you to fix | `AUTHENTICATION.md` Task 11.1 |
| A damaged `users.json` is treated as empty | Every account deleted (5.8) | Bug for you to fix | `AUTHENTICATION.md` Task 11.2 |
| FastAPI trusts the username in the URL | Play as anyone (5.6) | Fixed in Milestone 8 | `FASTAPI_AUTHORIZATION.md` |
| Saves aren't validated | Store impossible data (Section 4) | Accepted: saves are never loaded back | PRD FR-AUTH-04 |
| No rate limiting, no password rules | Password guessing (5.1) | Accepted for local development | `AUTHENTICATION.md` Part 12 |
| Plain HTTP | Eavesdropping (5.3) | Fixed when deployed | PRD FR-AWS-05 |
| Token in `sessionStorage`, 24-hour life, no real logout | Token theft (5.4) | Accepted for this project | `AUTHENTICATION.md` Parts 8–9 |
| Both servers hold the same secret | One leak breaks both (5.5) | Fixed when deployed | PRD FR-AWS-09 |
| CORS lets any website's scripts read responses | Misconfiguration (5.11) | Change before deploying (it's not what keeps attackers out: token checks are) | — |
| JSON files instead of a database | Lost updates (5.8) | Fixed when deployed | PRD FR-AWS-04 |
| Node listened on every network | Anyone on the same Wi-Fi could reach it (5.3) | **Fixed**: Node listens only on `localhost` unless `HOST` is set | Node `README.md` |
| A fallback secret in the code | Forge any token (5.5) | **Fixed** in Node; you remove FastAPI's in Milestone 8 | `AUTHENTICATION.md` Task 7.2, `FASTAPI_AUTHORIZATION.md` Task 2.3 |

---

## Vocabulary

| Term | Meaning |
|---|---|
| **Access control** | Deciding who may read or change what; authorization in practice |
| **Asset** | Something worth protecting |
| **Attack surface** | Every place an attacker can try to get in |
| **Authentication** | Proving who you are |
| **Authorization** | Deciding what you're allowed to do |
| **Bearer token** | A token that grants access to whoever holds it |
| **Brute force** | Trying every possibility until one works |
| **CIA triad** | Confidentiality, integrity, availability: the three main security goals |
| **Credential stuffing** | Trying username/password pairs leaked from other sites |
| **Defense in depth** | Several layers of defense, so one failure isn't fatal |
| **Denial of service (DoS)** | Keeping real users from using a system, often by flooding it |
| **Dictionary attack** | Trying the most common passwords first |
| **Fail closed / fail open** | On an error, refuse (closed) or carry on as if nothing happened (open) |
| **Hash** | The output of a one-way function; easy to compute, practically impossible to reverse |
| **HTTPS** | HTTP with encryption |
| **Injection** | User data treated as code |
| **Insecure direct object reference** | Getting someone else's data by changing an ID in a request |
| **Least privilege** | Giving each part only the access it needs |
| **MFA** | Multi-factor authentication: a password plus something you have, such as a phone |
| **OWASP Top 10** | A widely used list of the most critical web application security risks |
| **Rate limiting** | Limiting how many requests one user or address can make in a period of time |
| **Responsible disclosure** | Reporting a weakness privately so it can be fixed before it's made public |
| **Salt** | Random data added to a password before hashing |
| **Security misconfiguration** | A weakness in how a system is set up rather than in its code |
| **Supply chain attack** | Attacking a system through the libraries or tools it depends on |
| **Threat model** | A structured look at what could go wrong, who'd cause it, and what to do about it |
| **Trust boundary** | A place where data passes from something you don't control to something you do |
| **User enumeration** | Finding out which usernames exist |
| **Vulnerability** | A weakness that could be used to cause harm |
| **XSS (cross-site scripting)** | Getting your own script to run in other users' browsers on someone else's page |

---

## Check your understanding

1. Name the three parts of the CIA triad. For each, give one attack on OBU Campus Odyssey that breaks it.
2. Why is the browser on the **untrusted** side of the trust boundary, even though you wrote the page?
3. The game page only shows buttons for adjacent rooms. Why must FastAPI still check that a move is to an adjacent room?
4. A classmate says, "Nobody would bother attacking a class game, so I store passwords in plain text." Give two reasons that's wrong.
5. Why does bcrypt add a salt? Why is it deliberately slow?
6. What's the difference between a dictionary attack and credential stuffing? Name one defense that helps against both.
7. Login says `Invalid credentials` for both a wrong username and a wrong password. What attack does that make harder?
8. `bison42` sends `GET /api/sessions/eagle7` with `bison42`'s own valid token. What kind of weakness is it if this returns eagle7's save? Is the missing check authentication or authorization?
9. Why is it dangerous for a server to keep running with a secret key written in its source code? What does "fail closed" mean here?
10. You commit your `.env` by accident, then delete it in the next commit. Is the secret safe? What should you do?
11. Why does showing a username with `textContent` instead of `innerHTML` matter for security?
12. Your server answers a missing-field error by repeating every field it received. Name two places the user's password could end up.
13. Which principle from Section 6 is broken by each of these: (a) FastAPI can read `users.json` although it never needs to; (b) a server that treats a damaged data file as empty; (c) a page that hides the "Graduate" button until you have 8 credits, with no check on the server?
14. You notice a classmate's server answers requests from the campus network. Can you try your `curl` attacks on it to help them? What should you do instead?

---

## Where to learn more

- **OWASP** (the Open Worldwide Application Security Project, owasp.org) publishes the OWASP Top 10 and the **OWASP Cheat Sheet Series**, short practical guides on topics such as password storage, authentication, and JWTs.
- The authentication tutorials in this folder: `AUTHENTICATION.md` (Milestone 7) and `FASTAPI_AUTHORIZATION.md` (Milestone 8).

---

## Revision History

Newest version first.

| Version | Date | What Changed | What You Need to Do |
|---|---|---|---|
| 1.0 | 2026-11-15 | First version. | — |
