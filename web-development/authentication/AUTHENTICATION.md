# Authentication Tutorial: Passwords, Tokens, and Protected Routes

In this tutorial you run the Node.js service in `backend/node`, send it requests, and break it on purpose to see how **registration** (creating an account), **login**, and **protected routes** (pages of the API you can only use while logged in) work.

It assumes you have never built a login system before. Every new word is explained the first time it appears, and Part 12 has a vocabulary table you can come back to.

**Version 1.6, 2026-11-15.** What changed in each version is in the [Revision History](#revision-history) at the end.

You'll do this tutorial **in class, over two 50-minute class periods**. Your instructor presents short sections of slides, and you do the matching tasks in between. Do the parts in order, because later parts use the users and tokens you create in earlier ones. Finish the [Prerequisites](#before-you-start-prerequisites) **before Day 1**: installing Node.js can take 10 minutes, and that time isn't built into the schedule.

**The concepts in this tutorial are on the final exam.** The **Write down** questions and the Check Your Understanding questions in Part 12 are good practice.

| Day | Parts | What you'll do |
|-----|-------|----------------|
| **Day 1** | 0–4 | Set up and start the server, read a raw HTTP request, learn how passwords are hashed and stored, register two users, and log in to get a token |
| **Day 2** | 5–8, 11 | Take a token apart, use it on protected routes, try to forge one, remove the authorization check, and fix two bugs in the server |
| Milestones 7–8 | 9–10 | How the browser and the FastAPI server fit in. Part 10 ends with **Task 10.4, your Milestone 8 change to your FastAPI server**: making it check the token. That's milestone work, outside the two class days |

Tasks marked **(optional)** are for when you finish a day's other tasks early. Everything else is part of the day's work.

Your users stay in `data/users.json` between days, but your token doesn't: at the start of Day 2, start the server again and log in again (Task 4.1).

All the code is in three files:

| File | What it does |
|------|--------------|
| [src/server.js](../text-adventure-game-ui/backend/node/src/server.js) | Starts the web server. It uses **Express**, a Node.js library (code someone else wrote that you install with `npm`) for building web servers |
| [src/routes/auth.js](../text-adventure-game-ui/backend/node/src/routes/auth.js) | `register`, `login`, and `verify`: the code that creates users and hands out tokens |
| [src/routes/sessions.js](../text-adventure-game-ui/backend/node/src/routes/sessions.js) | Save and load a player's game. This code **requires** a token |

### How each task works

Each task has up to four steps:

- **Do:** run a command or change some code.
- **Predict:** before you run it, write down what you think will happen. Being wrong here is how you learn the most.
- **Check:** what you should see.
- **Write down:** a short question to answer in your notes. The questions in Part 12 are the same kind.

When a task asks you to change code, it also tells you how to put it back. Run `git diff src` at any time to see what you've changed.

---

## Before You Start: Prerequisites

Check these before class. Installing Node.js takes about 10 minutes, so don't leave it for the start of the tutorial.

| You need | Used for | How to check |
|----------|----------|--------------|
| **Node.js 18 or newer** (comes with `npm`) | Running the server and the `node -e` commands | `node -v` and `npm -v` |
| **A Bash terminal**: Terminal on macOS or Linux, **Git Bash** on Windows | Every command in this tutorial | Open it and run `echo $SHELL` |
| **curl** | Sending requests to the server | `curl --version` |
| **Your project repository** on your laptop | The code in `backend/node` | `ls backend/node` from the project folder shows `package.json` |
| A browser with DevTools (Chrome, Edge, or Firefox) | Part 9 | Press F12 on any page |
| Your FastAPI server from earlier milestones | Part 10 only (Task 10.4 is Milestone 8) | `uvicorn main:app --reload` starts it |

**Node.js** runs JavaScript outside the browser, which is how you write a server in JavaScript. **npm** (Node Package Manager) downloads the libraries a project needs. **curl** is a command-line program that sends a web request and prints the answer, like a browser with no window.

### Check what you already have

Open your terminal (Git Bash on Windows) and run:

```bash
node -v
npm -v
curl --version
```

**Check:** `node -v` prints a version such as `v22.11.0`. The first number must be **18 or higher**. `npm -v` and `curl --version` each print a version too.

If you see `command not found` (or `'node' is not recognized`), or your Node version is below 18, install Node.js as described below.

### Install Node.js

1. Go to [nodejs.org](https://nodejs.org) and download the installer marked **LTS** (Long-Term Support). Don't pick the "Current" version.
2. Run the installer and accept the defaults. It installs both `node` and `npm`.
   - **Windows:** leave **Add to PATH** checked. You do **not** need the optional "Tools for Native Modules" (Chocolatey, Visual Studio build tools); this project doesn't use them.
   - **macOS:** if you already use Homebrew, `brew install node` works too.
   - **Linux:** use the instructions for your distribution on the nodejs.org download page. The version in some distributions' default package lists is too old.
3. **Close every terminal window and open a new one.** A terminal that was already open won't see the new `node` command.
4. Run `node -v` and `npm -v` again to confirm.

### Windows: install Git Bash

The commands in this tutorial use Bash syntax (`$TOKEN`, `\` line breaks, `cp`, `mv`), which PowerShell and Command Prompt don't understand. Git Bash comes with **Git for Windows**. If you already use Git, you probably have it: look for **Git Bash** in the Start menu. If not, install it from [git-scm.com](https://git-scm.com/downloads) with the default options. Git Bash includes `curl`.

> **Using VS Code?** Open its terminal (**Terminal → New Terminal**), then use the **+** drop-down to choose **Git Bash**. You can make it the default with **Terminal: Select Default Profile**.

---

## Part 0: Set Up

### Task 0.1: Start the server

**Do:** open a terminal (Git Bash on Windows) in the project folder and run these three commands:

```bash
cd backend/node
npm install
cp .env.example .env
```

What they do:

- `cd backend/node` moves into the Node.js project folder. Every command in this tutorial runs from here.
- `npm install` reads `package.json`, which lists the libraries this project uses (Express, bcryptjs, jsonwebtoken, and others), and downloads them into a folder named `node_modules`.
- `cp .env.example .env` copies the example settings file to a new file named `.env`.

**`.env` holds settings for the server**, one per line, written `NAME=value`. These are called **environment variables**: values handed to a program from outside its code, so you can change them without editing the code. Your `.env` stays on your laptop; Git is set up to never commit it (Part 7 shows why that matters).

One of the settings is `JWT_SECRET`, the **secret key**. It's a long random string that only the server knows. Part 5 explains exactly what it does; for now, think of it as the server's private stamp. Make a strong random one:

```bash
node -e "console.log(require('crypto').randomBytes(64).toString('hex'))"
```

(`node -e "..."` runs the JavaScript inside the quotes and exits. This one asks Node's built-in `crypto` library for 64 random bytes and prints them as 128 hexadecimal characters, the digits 0–9 and letters a–f.)

Open `.env` in your editor and replace the value after `JWT_SECRET=` with the string you just printed. Your `.env` should look like this, with your own long random string:

```env
NODE_ENV=development
PORT=3000
JWT_SECRET=3f9c0a...your 128 hex characters...
JWT_EXPIRY=24h
```

Start the server:

```bash
npm start
```

**Check:** the terminal prints `Node.js Backend running on port 3000` and then waits. The server is now running, waiting for requests.

If it prints `ERROR: JWT_SECRET is not set` and stops, the server didn't find a secret in your `.env`. Check that the file is named exactly `.env` (with the dot, and no `.txt` on the end), that it's in `backend/node`, and that there's a value after `JWT_SECRET=`, then start it again. Part 7 shows why the server refuses to run without one.

Leave this terminal open. This is your **server terminal**. Watch it during the tutorial, because the server prints messages there when something goes wrong.

> **Stopping and restarting.** Press **Ctrl+C** in the server terminal to stop the server. Run `npm start` again to start it. The server only reads its code and `.env` when it starts, so **every time you change code or `.env`, restart the server.** Each task that needs a restart reminds you.

> **Why `npm start` and not `npm run dev`?** `npm run dev` uses a tool called `nodemon`, which restarts the server whenever a `.js` or `.json` file changes. This server writes `data/users.json` every time someone registers or logs in, so `nodemon` would restart after almost every request. In this tutorial you restart by hand.

### Task 0.2: Say hello

**Do:** open a **second terminal**. This is your **client terminal**: you send requests from here. Move into the same folder and send your first request:

```bash
cd backend/node
curl -k https://localhost:3000/
```

**Check:** you get back some text that starts with `{"message":"OBU Campus Adventure Node.js Backend","status":"running"`. The server answered.

> **Windows:** run every command in **Git Bash**, not PowerShell or Command Prompt (see [Prerequisites](#before-you-start-prerequisites)).

---

## Part 1: How a Web Request Works

Before looking at logins, you need a few words for how a browser (or curl) talks to a server. You'll use every one of them in the rest of the tutorial.

### Clients and servers

- A **server** is a program that waits for requests and answers them. Your Node.js backend is a server.
- A **client** is a program that sends requests. Your browser is a client. So is `curl`.
- **`localhost`** means "this same computer." Both your client and your server are running on your laptop.
- A **port** is a numbered door on a computer. One computer can run many servers, each listening on its own port. Your Node server listens on port **3000** (that's the `PORT=3000` in `.env`); your FastAPI server listens on port **8000**.

So `https://localhost:3000/` means: "use HTTPS, talk to this computer, knock on door 3000, and ask for the path `/`."

### HTTP: requests and responses

The client and server talk using **HTTP** (HyperText Transfer Protocol), a set of rules for the format of each message. Every conversation is one **request** from the client followed by one **response** from the server.

A **request** has four parts:

| Part | What it is | Example |
|------|-----------|---------|
| **Method** | The kind of action. **GET** = read something. **POST** = create or send something. **PUT** = update something. **DELETE** = remove something | `POST` |
| **Path** | Which thing on the server you mean | `/api/auth/login` |
| **Headers** | Extra labeled information about the request, one `Name: value` per line | `Content-Type: application/json` |
| **Body** | The data you're sending (optional; GET requests usually have none) | `{"username":"bison42","password":"password123"}` |

A **response** has three parts:

| Part | What it is | Example |
|------|-----------|---------|
| **Status code** | A three-digit number saying how it went | `200` |
| **Headers** | Extra labeled information about the response | `Content-Type: application/json` |
| **Body** | The data sent back | `{"message":"Login successful", ...}` |

The first digit of the status code tells you the category:

| Codes | Meaning | Ones you'll see here |
|-------|---------|----------------------|
| **2xx** | Success | `200 OK`, `201 Created` |
| **4xx** | Something is wrong with **the request** | `400 Bad Request` (something's missing), `401 Unauthorized` (we don't know who you are, or you're not allowed), `404 Not Found`, `409 Conflict` (it already exists) |
| **5xx** | Something went wrong **on the server** | `500 Internal Server Error` |

### JSON

Almost every body in this project is written in **JSON** (JavaScript Object Notation), a text format for data. It looks like a JavaScript object, with the names in double quotes:

```json
{ "username": "bison42", "hp": 90, "inventory": ["mug_of_coffee"] }
```

The header `Content-Type: application/json` tells the other side "the body is JSON."

### Task 1.1: Watch a request and response

`curl` normally prints only the response body. The `-v` ("verbose") option makes it show the whole conversation.

**Do:** in the client terminal:

```bash
curl -k -sv https://localhost:3000/
```

**Check:** among the output, find these lines (some details, like the date, will differ):

```
> GET / HTTP/1.1
> Host: localhost:3000
> User-Agent: curl/8.7.1
> Accept: */*
>
< HTTP/1.1 200 OK
< X-Powered-By: Express
< Content-Type: application/json; charset=utf-8
< Content-Length: 384
<
{"message":"OBU Campus Adventure Node.js Backend","status":"running", ...}
```

Lines starting with `>` are the **request** curl sent: the method and path (`GET /`), then the headers. Lines starting with `<` are the **response**: the status code (`200 OK`), the headers, then, after a blank line, the body. (Lines starting with `*` are curl's own notes; ignore them. Among them you may see `connect to ::1 port 3000 ... failed: Connection refused`, then `Trying 127.0.0.1:3000...` and a connection. That's normal: `localhost` has two addresses, curl tries the newer IPv6 one (`::1`) first, and the server listens only on `127.0.0.1` so that no other computer can reach it.)

**Write down:** which method, path, and status code did you see? What is the response's `Content-Type`?

### Reading the curl commands in this tutorial

Most commands in this tutorial look like this:

```bash
curl -k -X POST https://localhost:3000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"bison42","password":"password123"}'
```

| Piece | Meaning |
|-------|---------|
| `-X POST` | Use the **POST** method. Without `-X`, curl uses GET |
| `https://localhost:3000/api/auth/login` | Where to send it: server, port, and path |
| `-H "Content-Type: application/json"` | Add a **header** to the request |
| `-d '{...}'` | The request **body** ("d" for data) |
| `\` at the end of a line | "This command continues on the next line." It must be the very last character on the line |
| `-s` | "Silent": hide curl's progress meter |
| `-v` | "Verbose": show the whole request and response |

The single quotes around the body keep the shell from changing anything inside them.

### Routes in Express

On the server, each combination of method and path is handled by a **route**: a function that runs when a matching request arrives. A set of routes is called an **API** (Application Programming Interface): the list of requests a server understands. Each method-and-path pair is also called an **endpoint**.

Here's the shape of every route in this project, simplified from the register route in [src/routes/auth.js](../text-adventure-game-ui/backend/node/src/routes/auth.js#L65):

```js
router.post('/register', (req, res) => {
  const { username, password, email } = req.body;   // read the JSON body

  if (!username || !password || !email) {
    return res.status(400).json({ error: 'Missing required fields' });
  }

  // ...do the work...

  res.status(201).json({ message: 'User registered successfully' });
});
```

- `router.post('/register', ...)` means "when a **POST** request arrives for this path, run this function." There's also `router.get`, `router.put`, and `router.delete`.
- **`req`** (the request) holds everything the client sent: `req.body` is the JSON body, `req.headers` the headers, and `req.params` the parts of the path that change (below).
- **`res`** (the response) is how you answer. `res.status(400).json({...})` sets the status code and sends a JSON body.
- `return res.status(...)...` sends the answer **and stops the function**, so nothing after it runs. You'll see this pattern for every error.
- `const { username, password, email } = req.body;` pulls three properties out of the body into three variables. It's short for `const username = req.body.username;` and so on.

The file [src/server.js](../text-adventure-game-ui/backend/node/src/server.js) adds a prefix to each group of routes, so the `/register` route above is reached at `/api/auth/register`.

Some paths have a **path parameter**, a part that changes from request to request. In Express it's written with a colon: `/api/sessions/:username`. A request for `/api/sessions/bison42` runs that route with `req.params.username` equal to `"bison42"`.

> **A naming warning.** In this project, `/api/sessions` means **saved games**. In many other systems, a "session" means "the time you're logged in." Here, being logged in is handled by tokens (Part 2), and the "sessions" routes just store each player's saved game.

---

## Part 2: The Big Idea: Who Are You?

### Authentication vs. authorization

These two words sound alike, and they answer two different questions:

- **Authentication** asks *who are you?* You prove it with something only you know, such as a password.
- **Authorization** asks *are you allowed to do this?* For example, is `bison42` allowed to load `bison42`'s saved game? (Yes.) Is `bison42` allowed to load `eagle7`'s saved game? (No.)

This backend does both. `POST /api/auth/login` handles authentication. Every `/api/sessions` route handles authorization.

### The problem: HTTP forgets you

HTTP is **stateless**: the server keeps no memory of earlier requests. Every request arrives on its own, and the server does not remember that the same browser logged in two seconds ago.

So how does the server know that the next request comes from someone who already proved who they are? You *could* send your password with every request, but then your password travels across the network constantly and has to be stored in the browser the whole time. That's risky.

### The answer: a token

A **token** is a piece of text the server gives you after you prove who you are. You send it back with each later request instead of your password. Think of a wristband at a concert:

1. At the gate, you show your ID (**username + password**) once.
2. The staff give you a wristband (**token**) that is hard to fake.
3. For the rest of the night you show the wristband, not your ID, to get into each area (**protected routes**).
4. The wristband stops working at the end of the night (**expiry**).

### What is a JWT?

This backend's tokens are **JSON Web Tokens**, or **JWT**s (pronounced "jot"). A JWT is a standard format for tokens, used by thousands of websites. It is one long line of text that:

- **says who you are**: it contains a little JSON, such as `{"username": "bison42"}`;
- **says when it expires**: also in that JSON;
- **is signed**: it ends with a code that only the server can produce, so if anyone changes the token, the server can tell.

A JWT looks like this (one line, split into three parts by dots):

```
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VybmFtZSI6ImJpc29uNDIiLCJpYXQiOjE3OTIzNjE3MzQsImV4cCI6MTc5MjQ0ODEzNH0.brj8rs-Xtq6J0g_FpBjmOzaPNIVwwLsAiQOWir39YZw
```

You'll get your own in Part 4 and take it apart in Part 5.

### The whole flow at a glance

```mermaid
sequenceDiagram
    participant B as Browser
    participant N as Node.js backend
    participant U as users.json

    Note over B,U: Step 1: Register
    B->>N: POST /api/auth/register<br/>{username, password, email}
    N->>N: hash the password
    N->>U: save the new user
    N-->>B: 201 Created

    Note over B,U: Step 2: Log in
    B->>N: POST /api/auth/login<br/>{username, password}
    N->>U: look up the user
    N->>N: compare password to the stored hash
    N-->>B: 200 OK { token: "eyJhbGci..." }
    Note over B: store the token

    Note over B,U: Step 3: Use a protected route
    B->>N: GET /api/sessions/bison42<br/>Authorization: Bearer eyJhbGci...
    N->>N: check signature and expiry<br/>check token's username is bison42
    N-->>B: 200 OK { gameState: {...} }
```

Read it top to bottom. Each arrow is a request (solid) or a response (dashed). Don't worry about "hash," "signature," or "Bearer" yet; Parts 3 through 6 explain each one with your own server.

---

## Part 3: Passwords and Hashing

**The server never stores your actual password.** It stores a *hash* of it. This part explains what that means.

### What is a hash?

A **hash function** takes any input, such as a password, and turns it into a scrambled-looking string of a fixed length, called a **hash**. Think of it like a fingerprint: every input has one, it's much shorter than a whole person, and you can't rebuild the person from it.

Hash functions have three important properties:

1. **Same input, same output.** Hashing `password123` today and tomorrow gives the same hash.
2. **One-way.** There's no way to compute the input from the hash. (An attacker *can* still guess: hash a guess and see whether it matches. That's why weak passwords are still dangerous, and why this part ends with making hashing slow.)
3. **A tiny change gives a completely different hash.** `password123` and `password124` have hashes that look nothing alike.

### Task 3.1: Try a plain hash function

Node includes a common hash function called **SHA-256**.

**Do:**

```bash
node -e "const c = require('crypto'); for (const s of ['password123', 'password123', 'password124']) console.log(s, c.createHash('sha256').update(s).digest('hex'))"
```

**Check:**

```
password123 ef92b778bafe771e89245b89ecbc08a44a4e166c06659911881f383d4473e94f
password123 ef92b778bafe771e89245b89ecbc08a44a4e166c06659911881f383d4473e94f
password124 33631376724e5d5480fa397dfcf03b66ad47b934ab495174d7058c38f2bb0087
```

The two `password123` lines match (property 1). One changed character gives a totally different hash (property 3).

**So why store a hash?** When you log in, the server hashes what you typed and checks whether it matches the stored hash. It never needs the real password. And if someone steals the file of stored hashes, they can't turn them back into passwords (property 2). Since people reuse passwords, that also protects their email and bank accounts.

### Why a plain hash isn't good enough

Look at your output again. Notice that **anyone** who hashes `password123` with SHA-256 gets `ef92b778...`. That causes three problems:

- **Lookup tables.** An attacker can hash the million most common passwords once, save the results in a table ("hash → password"), and then look up every stolen hash instantly.
- **Matching users.** Two users with the same password have the same hash, so cracking one cracks both.
- **Speed.** SHA-256 is designed to be *fast*. An attacker with a good graphics card can try billions of guesses per second.

Password storage fixes all three with a different kind of hash function.

### bcrypt: salt and cost

**bcrypt** is a hash function designed for passwords. This project uses it through the `bcryptjs` library. It adds two things:

- A **salt**: a random string that bcrypt makes up for each password and mixes in before hashing. Because the salt is different every time, the same password gives a different hash every time. That makes lookup tables useless, and two users with the same password get different hashes.
- A **cost factor**: a number that controls how much work each hash takes. bcrypt is *deliberately slow*. Each +1 in cost doubles the work.

### Task 3.2: Hash the same password twice with bcrypt

**Predict:** SHA-256 gave the same hash twice. What will bcrypt do?

**Do:**

```bash
node -e "const b = require('bcryptjs'); console.log(b.hashSync('password123', 10)); console.log(b.hashSync('password123', 10))"
```

(`hashSync(password, 10)` hashes `password` with cost factor 10. "Sync" means the function finishes before the next line runs.)

**Check:** two **different** strings, both starting with `$2b$10$`. The difference comes from the random salt.

### Task 3.3: Read the pieces of a bcrypt hash

A bcrypt hash isn't just a hash. It is one string that packs together **four** pieces of information, with a **`$` character between each piece**, the way a comma separates items in a list. Here is one bcrypt hash of `password123`:

```
$2b$10$07xZL/nfqrz3ozSWxbK8g.hYGHySJ2y5Vjg/PLvaW9IbZIRYyeJqO
```

Reading from left to right:

| Piece | Value | Meaning |
|-------|-------|---------|
| 1 | `2b` | The version of bcrypt that made it |
| 2 | `10` | The cost factor |
| 3 | `07xZL/nfqrz3ozSWxbK8g.` | The salt: the first 22 characters after the third `$` |
| 4 | `hYGHySJ2y5Vjg/PLvaW9IbZIRYyeJqO` | The actual hash: the last 31 characters |

(The salt and hash are run together with no `$` between them; bcrypt knows the salt is always exactly 22 characters.)

```mermaid
flowchart LR
    V["<b>2b</b><br/>bcrypt version"] --- C["<b>10</b><br/>cost factor"] --- S["<b>07xZL/nfqrz3ozSWxbK8g.</b><br/>salt (22 characters)"] --- X["<b>hYGHySJ2y5Vjg/PLvaW9IbZIRYyeJqO</b><br/>the hash itself (31 characters)"]
```

Because the salt is stored *inside* this string, the server doesn't need to save the salt anywhere else. When you log in, bcrypt reads the salt back out of the stored string, hashes what you typed **with that same salt** and the same cost, and checks whether the result matches piece 4.

**Do:** check two passwords against that hash. (`compareSync(typed, stored)` returns `true` if they match.)

```bash
node -e "const b = require('bcryptjs'); const h = '\$2b\$10\$07xZL/nfqrz3ozSWxbK8g.hYGHySJ2y5Vjg/PLvaW9IbZIRYyeJqO'; console.log(b.compareSync('password123', h), b.compareSync('Password123', h))"
```

(The `\$` keeps the shell from treating `$2b` as a variable name.)

**Check:** `true false`. Capital P is a different password.

**Write down:** the server can't "unhash" the stored password. In your own words, how did `compareSync` decide that `password123` matches?

### Task 3.4: Feel the cost factor

**Predict:** cost 10 takes some number of milliseconds on your laptop. Each +1 doubles the work. About how long will cost 14 take?

**Do:** this loop hashes the same password at costs 8, 10, 12, and 14 and prints how long each took in milliseconds (thousandths of a second):

```bash
node -e "const b = require('bcryptjs'); for (const c of [8, 10, 12, 14]) { const t = Date.now(); b.hashSync('password123', c); console.log('cost', c, ':', Date.now() - t, 'ms') }"
```

**Check:** each row takes roughly 4 times as long as the one before (+2 in cost is two doublings). On a typical laptop cost 10 takes well under a tenth of a second. You'd never notice that when you log in once.

**Write down:** an attacker with a stolen `users.json` wants to try one billion guesses against one hash. At cost 10, about how long would that take on your laptop? Why does a "slow" hash barely affect *you* but hurt *them*?

### Task 3.5: Register two users through the API

Now see the server use bcrypt. Open [src/routes/auth.js](../text-adventure-game-ui/backend/node/src/routes/auth.js) and find the register route at [line 65](../text-adventure-game-ui/backend/node/src/routes/auth.js#L65). It does four things in order:

1. **Validate** (check the input): if `username`, `password`, or `email` is missing, answer **400 Bad Request** and stop.
2. **Reject duplicates:** the users are stored in `data/users.json` as one object whose property names are usernames, so `usersData.users[username]` finds a user in one step. If the name is taken, answer **409 Conflict**.
3. **Hash** the password ([lines 88-89](../text-adventure-game-ui/backend/node/src/routes/auth.js#L88-L89)):
   ```js
   const salt = bcrypt.genSaltSync(10);                 // make a random salt, cost 10
   const hashedPassword = bcrypt.hashSync(password, salt);
   ```
4. **Save** the user with the hash, never the plain password, and answer **201 Created**.

**Do:** register two users. You'll use both later.

```bash
curl -k -X POST https://localhost:3000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"bison42","password":"password123","email":"bison42@okbu.edu"}'

curl -k -X POST https://localhost:3000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"eagle7","password":"password123","email":"eagle7@okbu.edu"}'
```

**Check:** each one answers `"User registered successfully"`. The response includes `username`, `email`, and `createdAt`, but **no password field**. Never send a password, even a hashed one, back to the client.

**Do:** open `data/users.json` in your editor. **Look, but don't type in it.** One stray character can break the file, and Task 11.2 shows what the server does then.

**Check:** both users are there, and each `password` field is a `$2b$10$...` bcrypt hash. Both students chose `password123`, but their hashes are different, because each got its own salt.

**Predict, then do:** run the first `curl` command again. What status code do you expect? (Add `-v` after `curl` if you want to see it.)

> Registration does **not** log you in. You get no token from `/register`. The client must call `/login` next (Part 4).

> The register route has two bugs in it. You'll find and fix them in Part 11, once you've seen the whole system.

---

## Part 4: Login

The login route is at [src/routes/auth.js:121](../text-adventure-game-ui/backend/node/src/routes/auth.js#L121). It:

1. Looks up the user by username.
2. Checks the password with `bcrypt.compareSync`, the same call you used in Task 3.3.
3. If both pass, makes a token and sends it back.

### Task 4.1: Log in and keep your token

**Do:**

```bash
curl -k -X POST https://localhost:3000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"bison42","password":"password123"}'
```

**Check:** a response like this, with a very long `token` string:

```json
{
  "message": "Login successful",
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VybmFtZSI6ImJpc29uNDIi...",
  "user": { "username": "bison42", "email": "bison42@okbu.edu", "lastLogin": "..." }
}
```

That `token` string is your JWT: the wristband.

You'll paste this token into many commands, so store it in a **shell variable**: a name the terminal remembers. In Bash, `TOKEN="..."` creates a variable named `TOKEN` (no spaces around `=`), and `$TOKEN` uses its value inside a later command.

**Do:** copy the token from the response (the part between the quotes, without the quotes) and run:

```bash
TOKEN="paste-your-token-here"
echo $TOKEN
```

Or let this command log in and pull the token out of the response for you. `$( ... )` runs the command inside and uses its output; the `|` ("pipe") sends curl's output into a small `node` program that reads the JSON and prints the `token` property:

```bash
TOKEN=$(curl -k -s -X POST https://localhost:3000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"bison42","password":"password123"}' \
  | node -pe 'JSON.parse(require("fs").readFileSync(0)).token')
echo $TOKEN
```

**Check:** `echo $TOKEN` prints a long string starting with `eyJ`.

A shell variable lasts only as long as that terminal window. If you close it, log in again.

**Do:** open `data/users.json` again. `bison42` now has a `lastLogin` time. `eagle7`'s is still `null` (JSON for "no value").

### Task 4.2: Two wrong answers, one error

**Predict:** will these two requests get the same response or different ones?

```bash
# Real user, wrong password
curl -k -X POST https://localhost:3000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"bison42","password":"nope"}'

# User who doesn't exist
curl -k -X POST https://localhost:3000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"ghost","password":"nope"}'
```

(Lines starting with `#` are **comments**: the shell ignores them.)

**Do:** run both.

**Check:** both answer `401` with exactly `{"error":"Invalid credentials"}`. ("Credentials" means the username and password together.)

**Write down:** suppose the server said "no such user" for the second one and "wrong password" for the first. How could an attacker use that difference?

### Task 4.3: Read `generateToken`

The token is made by `generateToken` at [src/routes/auth.js:52](../text-adventure-game-ui/backend/node/src/routes/auth.js#L52). It uses the `jsonwebtoken` library, loaded as `jwt`:

```js
function generateToken(username) {
  return jwt.sign(
    { username },              // the payload: what the token says
    JWT_SECRET,                // the secret key used to sign it
    { expiresIn: JWT_EXPIRY }  // how long it lasts: "24h" by default
  );
}
```

`jwt.sign` takes three inputs and returns the token string:

1. **The payload**: the data the token carries. `{ username }` is short for `{ username: username }`, so the payload is `{ "username": "bison42" }`.
2. **The secret key** from `.env`.
3. **Options**: here, when the token expires. `JWT_EXPIRY` comes from `.env` and is `24h` (24 hours).

Part 5 opens up the result.

---

## Part 5: What Is a JWT, Really?

Recall from Part 2: a JWT is a token that says who you are, says when it expires, and is signed. Here is how it does each of those.

A JWT is **three pieces of text joined by dots**: `header.payload.signature`.

```
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VybmFtZSI6ImJpc29uNDIiLCJpYXQiOjE3OTIzNjE3MzQsImV4cCI6MTc5MjQ0ODEzNH0.brj8rs-Xtq6J0g_FpBjmOzaPNIVwwLsAiQOWir39YZw
```

```mermaid
flowchart LR
    H["<b>1. Header</b><br/>eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9"] -->|decode| HD["alg: HS256<br/>typ: JWT"]
    P["<b>2. Payload</b><br/>eyJ1c2VybmFtZSI6ImJpc29uNDIi..."] -->|decode| PD["username: bison42<br/>iat: 1792361734<br/>exp: 1792448134"]
    S["<b>3. Signature</b><br/>brj8rs-Xtq6J0g_FpBjmOzaPN..."] -->|"can't be decoded"| SD["proof that the header and<br/>payload weren't changed"]
```

| Piece | What it holds |
|-------|---------------|
| **1. Header** | A little JSON naming the signing method |
| **2. Payload** | A little JSON with the facts the token states: who you are and when it expires |
| **3. Signature** | A code computed from pieces 1 and 2 plus the secret key. Proves nobody changed them |

The header and payload are JSON, but they don't look like JSON, because they've been **Base64URL-encoded**. That needs explaining first.

### What is Base64?

**Encoding** means rewriting data in a different form so it can travel safely, with a rule anyone can reverse. **Base64** is an encoding that rewrites any data using only 64 "safe" characters: `A`–`Z`, `a`–`z`, `0`–`9`, `+`, and `/` (plus `=` at the end as padding). **Base64URL** is the same thing with `-` and `_` in place of `+` and `/`, and no `=`, so the result can sit in a web address without causing trouble. JWTs use Base64URL so the token is a single line with no spaces, quotes, or other characters that might break a header or a URL.

### Task 5.1: Encode and decode by hand

**Do:**

```bash
node -e "console.log(Buffer.from('hi').toString('base64')); console.log(Buffer.from('aGk=', 'base64').toString())"
node -e "console.log(Buffer.from('{\"alg\":\"HS256\",\"typ\":\"JWT\"}').toString('base64url'))"
```

(`Buffer.from(...)` turns text into raw bytes; `.toString('base64')` writes those bytes as Base64.)

**Check:**

```
aGk=
hi
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9
```

`hi` encodes to `aGk=`, and `aGk=` decodes straight back to `hi`. No key or password is needed in either direction. The third line is the **exact first piece** of the JWT above: the header is just `{"alg":"HS256","typ":"JWT"}`, encoded.

### Encoding, encryption, and hashing are different things

People mix these up all the time:

| | Reversible? | Needs a key? | Purpose | Example in this project |
|---|---|---|---|---|
| **Encoding** | Yes, by anyone | No | Change the form so data travels safely | Base64URL in a JWT |
| **Encryption** | Yes, but only with the key | Yes | Keep data secret | HTTPS (Part 12). Not used inside a JWT |
| **Hashing** | **No** | No (bcrypt adds a salt) | Fingerprint data, check it later | Stored passwords |

**A JWT is encoded, not encrypted.** Anyone who has your token can read what it says.

### Task 5.2: Decode your own token

**Predict:** you don't have the secret key. Can you still read what's inside your token?

**Do:** this splits your token at the dots and decodes piece 0 (the header) and piece 1 (the payload):

```bash
node -e "const p = process.argv[1].split('.'); console.log(Buffer.from(p[0], 'base64url').toString()); console.log(Buffer.from(p[1], 'base64url').toString())" $TOKEN
```

(`process.argv[1]` is the first value given after the quoted program, here your token.)

**Check:** something like:

```
{"alg":"HS256","typ":"JWT"}
{"username":"bison42","iat":1793366113,"exp":1793452513}
```

Each property in the payload is called a **claim**: a fact the token states.

| Claim | Meaning |
|-------|---------|
| `username` | Who this token belongs to. `generateToken` put this in |
| `iat` | "Issued at": when the token was created |
| `exp` | "Expires": when the token stops working |

`jwt.sign` adds `iat` and `exp` for you. In the header, `alg` is the signing method (**HS256**, explained below) and `typ` says this is a JWT.

### Task 5.3: Read the times (optional)

`iat` and `exp` are written as **Unix time**: the number of seconds since midnight, January 1, 1970 (UTC). Computers often store times this way because it's a single number.

**Do:** turn your token's `exp` into a date. Replace `1793452513` with the `exp` number from your own payload:

```bash
node -e "console.log(new Date(1793452513 * 1000).toString())"
```

(JavaScript's `Date` counts milliseconds, so the command multiplies seconds by 1000.)

**Check:** a date and time about 24 hours from when you logged in.

**Write down:** subtract `iat` from `exp`. What number do you get? How many hours is that, and which line of `.env` set it?

You can also paste a token into [jwt.io](https://jwt.io) to see it decoded. Only do that with tokens from your own laptop, never with a real system's tokens.

**Because anyone can read a token, never put secrets in a JWT payload**: no passwords, no private information. A JWT is like a wristband with your name printed on it.

### So what stops me from faking one? The signature

If anyone can read and write Base64, what stops you from writing your own payload that says `"username": "eagle7"`? The third piece: the **signature**.

A signature is like a wax seal on a letter. Anyone can read the letter, but only the sender has the stamp that makes the seal, and if someone opens the letter and changes it, the seal is broken.

The server makes the signature like this:

```mermaid
flowchart LR
    H["header"] --> J["header.payload"]
    P["payload"] --> J
    J --> F["HMAC-SHA256"]
    K["JWT_SECRET<br/>(only the server knows it)"] --> F
    F --> S["signature"]
```

**HMAC-SHA256** (that's what `HS256` in the header means) is a way of hashing a message **together with a secret key**. Think of it as "the SHA-256 from Task 3.1, but the secret key is mixed in." Two things follow from what you already know about hashes:

- **Change one character of the header or payload** and the signature comes out completely different (hash property 3).
- **Without the secret key, you can't compute the right signature** for a new payload. The key is a required ingredient, and only the server has it.

When a token comes back, the server recomputes the signature from the header and payload it received, using its secret key, and compares that with the signature on the token. If you edited the payload to say `eagle7`, the signatures don't match, and the server rejects the token. You'll try exactly that in Part 7.

That's also why the server needs no list of logged-in users. The token **proves itself**. The server only has to check the signature and the `exp` time.

---

## Part 6: Using the Token on Protected Routes

A **protected route** is one that only answers if you send a valid token. Every route in [src/routes/sessions.js](../text-adventure-game-ui/backend/node/src/routes/sessions.js) is protected.

To send the token, the client adds a request **header** named `Authorization`, with the word `Bearer` and a space in front of the token:

```
GET /api/sessions/bison42 HTTP/1.1
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2Vy...
```

"Bearer" means "whoever *bears* (carries) this token gets in," like a concert ticket that doesn't have your photo on it. That's why you must keep the token safe: anyone who copies it can use it until it expires.

With curl, you add that header with `-H`:

```bash
-H "Authorization: Bearer $TOKEN"
```

The shell replaces `$TOKEN` with your token before curl runs. (Double quotes allow that; single quotes would not.)

These are the protected routes. "`gameState`" is the player's saved game: current room, HP, chapel credits, and inventory.

| Route | Code | What it does once you're allowed in |
|-------|------|-------------------------------------|
| `GET /api/sessions/:username` | [sessions.js:72](../text-adventure-game-ui/backend/node/src/routes/sessions.js#L72) | Returns the saved `gameState`, or a fresh starting state if there's no save |
| `POST /api/sessions/:username` | [sessions.js:106](../text-adventure-game-ui/backend/node/src/routes/sessions.js#L106) | Replaces the whole saved `gameState` |
| `PUT /api/sessions/:username` | [sessions.js:153](../text-adventure-game-ui/backend/node/src/routes/sessions.js#L153) | Changes only the parts of `gameState` you send |
| `DELETE /api/sessions/:username` | [sessions.js:199](../text-adventure-game-ui/backend/node/src/routes/sessions.js#L199) | Deletes the saved `gameState` |

### Task 6.1: Load, save, update

**Do:** load your saved game:

```bash
curl -k https://localhost:3000/api/sessions/bison42 \
  -H "Authorization: Bearer $TOKEN"
```

**Check:** a fresh starting state (`"currentRoom": "bison_hill"`, `"hp": 100`). You have no save yet, so the server makes one up.

**Do:** save a game, then change just your HP:

```bash
curl -k -X POST https://localhost:3000/api/sessions/bison42 \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"gameState":{"currentRoom":"raley_chapel","hp":90,"chapelCredits":1,"inventory":["mug_of_coffee"]}}'

curl -k -X PUT https://localhost:3000/api/sessions/bison42 \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"gameState":{"hp":70}}'
```

**Predict:** after the `PUT`, what will `currentRoom` be? What will `hp` be?

**Do:** run the `GET` again, and open `data/sessions.json`.

**Check:** `raley_chapel` and `70`. `POST` replaced the whole `gameState`. `PUT` changed only the field you sent; the code merges your update into the old save with `{ ...oldState, ...update }` ([sessions.js:176](../text-adventure-game-ui/backend/node/src/routes/sessions.js#L176)), where `...` copies all the properties of an object, and later ones win.

### Task 6.2: Read the lock

The checking happens in two steps. First, a function named `verifyToken` at [src/routes/sessions.js:50](../text-adventure-game-ui/backend/node/src/routes/sessions.js#L50) does the **authentication**: it finds the token and checks that it's genuine.

```js
function verifyToken(req) {
  const authHeader = req.headers.authorization;

  // No header, or it doesn't start with "Bearer "? Not logged in.
  if (!authHeader || !authHeader.startsWith('Bearer ')) {
    return null;
  }

  // Skip the 7 characters "Bearer " (6 letters + 1 space) to get just the token.
  const token = authHeader.substring(7);

  try {
    // Checks the signature AND the exp claim. Throws an error if either is bad.
    return jwt.verify(token, JWT_SECRET);   // → { username, iat, exp }
  } catch (error) {
    console.error('Token verification error:', error.message);
    return null;
  }
}
```

Line by line:

- `req.headers.authorization` is the value of the `Authorization` header. (Node gives header names in lowercase.) If there's no such header, it's `undefined`.
- `null` means "no value." `verifyToken` returns `null` whenever the token is missing or bad.
- `substring(7)` returns the string starting at character 7, which skips `Bearer `.
- `jwt.verify(token, JWT_SECRET)` is the reverse of `jwt.sign`. It:
  1. recomputes the signature with `JWT_SECRET` and compares it with the token's signature;
  2. checks that `exp` is still in the future;
  3. if both pass, returns the decoded payload, such as `{ username: "bison42", iat: ..., exp: ... }`.

  If either check fails, it **throws an error**: it stops and reports a problem instead of returning a value.
- `try { ... } catch (error) { ... }` runs the code in `try`, and if anything in it throws an error, jumps to `catch` instead of crashing the server.
- `console.error(...)` prints the reason to your **server terminal**. The client never sees it.

Second, every session route starts with the same **guard**, an `if` that sends an error and stops if the request isn't allowed. For example, [src/routes/sessions.js:78](../text-adventure-game-ui/backend/node/src/routes/sessions.js#L78). This does the **authorization**:

```js
const decoded = verifyToken(req);

if (!decoded || decoded.username !== username) {
  return res.status(401).json({
    error: 'Unauthorized',
    message: 'Valid authentication token required'
  });
}
```

- `decoded` is the payload from the token, or `null`.
- `username` is the `:username` from the URL path.
- `!decoded` is true when there's no valid token.
- `decoded.username !== username` is true when the token belongs to someone **other than** the user named in the URL.
- `||` means "or": if **either** is true, the route sends **401 Unauthorized** and stops.

Together they decide every protected request like this:

```mermaid
flowchart TD
    R["Request arrives"] --> A{"Authorization header<br/>starts with 'Bearer '?"}
    A -->|no| X1["401 Unauthorized"]
    A -->|yes| SIG{"Signature matches<br/>(checked with JWT_SECRET)?"}
    SIG -->|"no: forged or changed"| X2["401 Unauthorized"]
    SIG -->|yes| EXP{"exp still in<br/>the future?"}
    EXP -->|"no: expired"| X3["401 Unauthorized"]
    EXP -->|yes| U{"Token's username matches<br/>:username in the URL?"}
    U -->|"no: someone else's data"| X4["401 Unauthorized"]
    U -->|yes| OK["Run the route"]
```

### Task 6.3: Break it four ways

**Predict:** copy this table into your notes. Before running each command, fill in the status code you expect and which diamond in the flowchart stops the request.

| # | Command | Status? | Stopped by? | Server terminal prints |
|---|---------|---------|-------------|------------------------|
| 1 | No token at all | | | |
| 2 | Forgot the word `Bearer ` | | | |
| 3 | One extra character on the end of the token | | | |
| 4 | Your token, `eagle7`'s URL | | | |

**Do:**

```bash
# 1. No token at all
curl -k https://localhost:3000/api/sessions/bison42

# 2. Forgot the word "Bearer "
curl -k https://localhost:3000/api/sessions/bison42 -H "Authorization: $TOKEN"

# 3. Tamper with the signature by adding one character to the end
curl -k https://localhost:3000/api/sessions/bison42 -H "Authorization: Bearer ${TOKEN}x"

# 4. Your token, someone else's username
curl -k https://localhost:3000/api/sessions/eagle7 -H "Authorization: Bearer $TOKEN"
```

(In #3, `${TOKEN}x` is your token with an `x` stuck on the end. The braces mark where the variable name ends.)

After each one, look at the server terminal and fill in the last column.

**Check:** all four return the same `401 Unauthorized`. Only #3 prints anything on the server (`invalid signature`). For #1 and #2, `verifyToken` returns `null` before it ever calls `jwt.verify`. For #4, the token is perfectly genuine. The username check rejects it.

**Write down:** the client gets the same vague message for all four. Who benefits from that, and who has to look in the server terminal to find out what really went wrong?

---

## Part 7: Try to Forge a Token

To **forge** a token is to make a fake one the server will accept.

### Task 7.1: Change the name on the wristband

You can read the payload, so you can also write a new one. Make a token whose payload says `eagle7` (and never expires), but keep your real header and signature.

**Predict:** will the server accept it?

**Do:**

```bash
FORGED=$(node -e "const [h, , s] = process.argv[1].split('.'); const p = Buffer.from(JSON.stringify({ username: 'eagle7', iat: 1, exp: 9999999999 })).toString('base64url'); console.log([h, p, s].join('.'))" $TOKEN)
node -e "console.log(Buffer.from(process.argv[1].split('.')[1], 'base64url').toString())" $FORGED

curl -k https://localhost:3000/api/sessions/eagle7 -H "Authorization: Bearer $FORGED"
```

The first command splits your token into header, payload, and signature, builds a new payload, encodes it with Base64URL, and glues the three pieces back together. The second decodes the new payload so you can see it.

**Check:** the decoded payload really does say `eagle7`. The server still answers `401`, and the server terminal prints `invalid signature`. The signature was computed for *your* payload, not this one, and you can't make a new one without the secret key.

**Write down:** which line of code in [src/routes/sessions.js](../text-adventure-game-ui/backend/node/src/routes/sessions.js) actually stops you?

### Task 7.2: The master key

Look at [src/routes/auth.js:15](../text-adventure-game-ui/backend/node/src/routes/auth.js#L15):

```js
const JWT_SECRET = process.env.JWT_SECRET;
```

- `process.env` is how Node code reads **environment variables**. A library called `dotenv` copies the settings from `.env` into `process.env` when the server starts ([src/server.js](../text-adventure-game-ui/backend/node/src/server.js) calls `require('dotenv').config()`).
- There's no backup value. If `.env` doesn't set `JWT_SECRET`, [src/server.js](../text-adventure-game-ui/backend/node/src/server.js) prints an error and refuses to start. This is called **failing closed**: when a security setting is missing, stop, rather than carry on with something weaker.

Many tutorials don't do that. They write a **fallback**: `process.env.JWT_SECRET || 'some-string'`, where `a || b` means "use `a`, but if `a` is missing, use `b`." An earlier version of this server did exactly that, with the string `'obu-campus-adventure-secret-key-2024'`. That string is in the course's Git history, so everyone in the class knows it. This task shows what a server running on a well-known secret like that gives away.

**Do:** sign your own `eagle7` token with that well-known string:

```bash
FAKE=$(node -e "console.log(require('jsonwebtoken').sign({ username: 'eagle7' }, 'obu-campus-adventure-secret-key-2024'))")
curl -k https://localhost:3000/api/sessions/eagle7 -H "Authorization: Bearer $FAKE"
```

**Check:** `401`. Your server uses the random secret from your `.env`, so the fake token's signature doesn't match.

**Predict:** what happens if the server is started *without* a `.env` file?

**Do:** stop the server (Ctrl+C), rename your `.env` so the server can't find it (`mv` renames a file), and start it again:

```bash
mv .env .env.off
npm start
```

**Check:** the server prints `ERROR: JWT_SECRET is not set` and stops. It won't run without a secret.

Now pretend the server had a fallback: start it with the well-known string as its secret. Putting `NAME=value` in front of a command sets an environment variable for that one command:

```bash
JWT_SECRET=obu-campus-adventure-secret-key-2024 npm start
```

Then, in the client terminal, run the same `curl` with `$FAKE` again.

**Check:** `200`, with `eagle7`'s saved game. You just got into someone else's account without their password. **Anyone who knows the secret key can make a valid token for any user.** A fallback secret written in the code is a secret everyone who reads the code knows.

**Do:** put things back: stop the server, then run:

```bash
mv .env.off .env
npm start
```

Your `$TOKEN` from Part 4 works again (try Task 6.1's `GET`), because it was signed with the secret in `.env`.

Things to remember about `JWT_SECRET`:

- **Whoever has the secret can create a valid token for any user.** Treat it like a master key.
- `.env` is listed in [.gitignore](../text-adventure-game-ui/backend/node/.gitignore), a file that tells Git which files never to commit. **Never commit a real secret to Git.** Commit `.env.example` with placeholder values instead.
- **Fail closed.** A server with no secret should refuse to start, not fall back to a value written in the code. A server running on a well-known secret looks like it works, which is why the mistake is easy to miss.
- `auth.js` signs tokens and `sessions.js` verifies them, so **both must use the same secret**. Each file reads the same `JWT_SECRET` environment variable, so they always agree.

---

## Part 8: Authorization, Expiry, and Logout

### Task 8.1: Remove the authorization check

The guard in Task 6.2 has two halves. You've seen the first half (`!decoded`) block bad tokens. Now see what the second half does by taking it away.

**Do:** in [src/routes/sessions.js](../text-adventure-game-ui/backend/node/src/routes/sessions.js), change the guard in the **GET** route only ([line 78](../text-adventure-game-ui/backend/node/src/routes/sessions.js#L78)) from:

```js
if (!decoded || decoded.username !== username) {
```

to:

```js
if (!decoded) {
```

Save the file and restart the server. Then use **your** token to read **eagle7's** save:

```bash
curl -k https://localhost:3000/api/sessions/eagle7 -H "Authorization: Bearer $TOKEN"
```

**Check:** `200`, with `eagle7`'s data. Your genuine token got you in, and nothing checked *whose* token it was.

**Predict, then do:** try to *overwrite* `eagle7`'s save with your token:

```bash
curl -k -X POST https://localhost:3000/api/sessions/eagle7 \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"gameState":{"currentRoom":"bison_hill","hp":1,"chapelCredits":0,"inventory":[]}}'
```

**Write down:** why did this one still fail? What does that tell you about how many places the check has to appear?

**Do:** put the line back to `if (!decoded || decoded.username !== username) {`, save, and restart the server. Run `git diff src/routes/sessions.js` to make sure the guard is back.

Both halves of the `if` matter:

| Check | Question it answers | Without it... |
|-------|---------------------|---------------|
| `!decoded` | Is this a genuine, unexpired token? | Anyone could call the route with no token |
| `decoded.username !== username` | Does the token belong to the user in the URL? | `bison42` could log in, then read or overwrite **someone else's** save (you just did) |

The second check is the one people forget. A genuine token only proves *who you are* (authentication). You still have to check that who you are matches *what you're asking for* (authorization).

Note where the trusted username comes from: **the token**, never the request body or the URL. The client can put anything it likes in the URL or body, but it can't change what a signed token says.

### Task 8.2: Watch a token expire (optional)

Waiting 24 hours is too slow, so shorten the expiry.

**Do:** in `.env`, change `JWT_EXPIRY=24h` to `JWT_EXPIRY=30s` (30 seconds). Save and restart the server. Log in again to get a fresh token (use the one-liner from Task 4.1), then check it with the **verify route**, `GET /api/auth/verify/:token`, which just reports whether a token is valid:

```bash
curl -k https://localhost:3000/api/auth/verify/$TOKEN
```

**Check:** `{"valid":true,"username":"bison42"}`.

**Do:** wait at least 30 seconds, then run the same command again, and then try to load your save:

```bash
curl -k https://localhost:3000/api/auth/verify/$TOKEN
curl -k https://localhost:3000/api/sessions/bison42 -H "Authorization: Bearer $TOKEN"
```

**Check:** the verify route says `{"valid":false,"error":"Token expired"}`. The session route gives the usual `401 Unauthorized`, and the server terminal prints `jwt expired`.

The verify route ([auth.js:178](../text-adventure-game-ui/backend/node/src/routes/auth.js#L178)) exists for testing. It gives a different message for an expired token (`Token expired`) and a forged or garbled one (`Invalid token`). It takes the token **in the URL path**, which is a weaker design than the `Authorization` header (see the limits list in Part 12).

**Do:** change `.env` back to `JWT_EXPIRY=24h`, restart the server, and log in again to get a 24-hour token.

### Task 8.3: Does "logout" log you out?

`DELETE /api/sessions/:username` is labeled "logout" in the code comments.

**Predict:** after you call it, will your token still work?

**Do:**

```bash
curl -k -X DELETE https://localhost:3000/api/sessions/bison42 -H "Authorization: Bearer $TOKEN"
curl -k https://localhost:3000/api/sessions/bison42 -H "Authorization: Bearer $TOKEN"
curl -k -X DELETE https://localhost:3000/api/sessions/bison42 -H "Authorization: Bearer $TOKEN"
```

**Check:** the first `DELETE` answers `Session cleared successfully`. The `GET` still answers `200`, with a fresh starting state. The second `DELETE` answers `404 No session found`.

`DELETE` removed your *saved game*, not your token. A JWT stays valid until its `exp`, because the server keeps no list of tokens it could cross off. To log out, the **client** throws away its copy of the token. If a token is stolen, it keeps working until it expires.

---

## Part 9: From the Browser (Milestone 8)

In your game's web page, JavaScript does the same thing with `fetch` instead of `curl`. `fetch(url, options)` sends an HTTP request from the browser; `await` waits for the response to arrive before going to the next line.

The browser also needs somewhere to keep the token between requests. It has two built-in storage areas:

- **`sessionStorage`**: saved name/value pairs that are erased when you close the tab.
- **`localStorage`**: the same, but kept until you clear it.

`sessionStorage.setItem("token", value)` saves a value; `sessionStorage.getItem("token")` reads it back.

### Task 9.1: Log in from the console (optional)

The browser's **DevTools** (developer tools) let you look inside a web page. The **Console** tab runs JavaScript you type; the **Network** tab lists every request the page sends.

**Do:** open `https://localhost:3000/` in your browser and open DevTools (F12). Go to the **Network** tab first so it records the requests you're about to make, then switch to the **Console** tab and paste:

```js
const username = "bison42";

// Log in
const res = await fetch("https://localhost:3000/api/auth/login", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ username, password: "password123" }),
});
const data = await res.json();
if (!res.ok) throw new Error(data.error);

sessionStorage.setItem("token", data.token);   // keep the wristband
```

(`JSON.stringify` turns a JavaScript object into JSON text; `res.json()` turns the JSON response back into an object; `res.ok` is true for 2xx status codes.)

Then call a protected route with the stored token:

```js
const token = sessionStorage.getItem("token");
const loadRes = await fetch(`https://localhost:3000/api/sessions/${encodeURIComponent(username)}`, {
  headers: { "Authorization": `Bearer ${token}` },
});
console.log(loadRes.status, await loadRes.json());
```

(The backticks make a **template string**: `${token}` inside one is replaced by the variable's value. `encodeURIComponent` makes the username safe to put in a URL.)

**Check:** `200` and your `gameState`.

**Do:** switch to the **Network** tab and click the `bison42` request. Under **Request Headers**, find `Authorization: Bearer ...`. Then open the **Application** tab (**Storage** in Firefox), then **Session Storage**, and find your token.

**Predict, then do:** close the tab, open `https://localhost:3000/` in a new tab, and run `sessionStorage.getItem("token")` in the Console. Is the token still there?

**Which storage is safer?** Any JavaScript running on your page can read either one. If an attacker manages to run their own script on your page (an attack called **cross-site scripting**, or **XSS**), they could steal the token. Production apps often keep tokens in **`HttpOnly` cookies**, which the browser sends automatically but JavaScript can't read. Browser storage is fine for this project.

> **Error format differs between backends.** Node sends errors as `{"error": "..."}`. FastAPI sends `{"detail": "..."}`. Your client code needs to read the right field for each server.

### CORS: why your page is allowed to call both servers

An **origin** is the scheme, host, and port a page came from, such as `http://localhost:5500`. In Task 9.1 the page and the server had the same origin (`https://localhost:3000`). Your real game page is served from a different origin, and it calls both `localhost:3000` and `localhost:8000`.

For safety, browsers block JavaScript from reading responses from a **different** origin unless that server says it's allowed. This rule is called **CORS** (Cross-Origin Resource Sharing). Both servers allow it:

- Node: `app.use(cors())` in [src/server.js](../text-adventure-game-ui/backend/node/src/server.js) adds **middleware** (code that runs on every request before the routes) that allows every origin.
- FastAPI: `CORSMiddleware` with `allow_origins=["*"]` in `main.py`.

When a cross-origin request carries an `Authorization` header, the browser first sends a quick **preflight** request (method `OPTIONS`) to ask the server whether that header is allowed. The `cors()` middleware answers it for you. You'll see these `OPTIONS` requests in the Network tab next to your real requests once your game page calls Node.

If you see an error in the console that mentions **CORS**, the request usually reached the server just fine. The browser is refusing to hand your code the response. Check that you used the right port and that the server is running.

---

## Part 10: How Node Works With the FastAPI Backend

The game runs on **two** servers. So far you've used only the Node one. This part explains how the two fit together and which one protects what, and it ends with **Task 10.4, your Milestone 8 change**: making FastAPI check the same token (PRD FR-AUTH-05). For Tasks 10.1, 10.3 and 10.4, start your FastAPI server in a third terminal (`uvicorn main:app --reload` in your FastAPI folder).

### Two servers, two jobs

| | Node.js (Express) | FastAPI (Python) |
|---|---|---|
| Port | 3000 | 8000 |
| Job | **Who you are** and **your save file** | **The live game**: map, items, combat |
| Stores data in | `data/users.json`, `data/sessions.json` (files on disk) | The `user_sessions` dictionary in `user_session.py` (**in memory only**) |
| Survives a server restart? | Yes, the data is in files | **No.** Stop uvicorn and every player's game is gone |
| Checks the JWT? | Yes, on every `/api/sessions` route | From Milestone 8: yes, on every route that ends in `/{username}` (Task 10.4) |

"**In memory**" means the data lives in a variable inside the running program. When the program stops, its memory is wiped. Data written to a file on disk **persists**: it's still there after a restart.

Think of it like a video game console and a memory card:

- **FastAPI is the console.** It runs the game while you play: you move, you fight, you pick things up. But its memory is wiped when it's switched off.
- **Node is the memory card, with a lock on it.** It doesn't run the game. It holds your saved progress, and only you (with your token) can read from it or write to it.

### Task 10.1: Prove the console forgets (optional)

**Do:** in the client terminal:

```bash
curl -X POST http://localhost:8000/api/game/start/bison42 -H "Authorization: Bearer $TOKEN"
curl -X POST http://localhost:8000/api/map/move/bison42 \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"destinationNode": "mabee_library"}'
curl http://localhost:8000/api/game/session/bison42 -H "Authorization: Bearer $TOKEN"
```

(`$TOKEN` is `bison42`'s token from Task 4.1. Before Task 10.4, FastAPI ignores it; after, it needs it.)

**Check:** `"currentLocation": "mabee_library"`.

**Predict:** stop uvicorn with Ctrl+C and start it again. Where will `bison42` be?

**Do:** restart uvicorn, then run the last `curl` again. Then restart the **Node** server and load your Node save with `$TOKEN` (Task 6.1's `GET`).

**Check:** FastAPI puts `bison42` back at `bison_hill`. Node still has whatever you last saved. This is the reason Node's save feature exists.

### The two servers never talk to each other

This surprises a lot of people. **Node never sends requests to FastAPI, and FastAPI never sends requests to Node.** The **browser** is the only thing that talks to both. This diagram shows the system after Milestone 8, when FastAPI checks the token too:

```mermaid
flowchart TB
    B["<b>Browser</b><br/>your api.js / app code<br/>sessionStorage: token"]
    B -->|"login, save, load<br/>(with Bearer token)"| N["<b>Node.js :3000</b><br/>accounts + saved games"]
    B -->|"move, collect, combat...<br/>(with Bearer token)"| F["<b>FastAPI :8000</b><br/>the live game"]
    N -.-|"same JWT_SECRET<br/>(a setting, not a connection)"| F
    N --> UJ[("users.json")]
    N --> SJ[("sessions.json")]
    F --> M[("user_sessions<br/>(in memory)")]
```

Notice there is no solid arrow between Node and FastAPI. The dotted line is a shared **setting**: both servers have the same `JWT_SECRET` in their own `.env` file. That's how FastAPI can check a token Node signed without ever asking Node (Part 5: a JWT proves itself). Moving game data between the two servers is your client code's job.

### Which server each request goes to

| What the player does | Server | Route | Send the token? |
|---|---|---|---|
| Create an account | Node | `POST /api/auth/register` | No (they don't have one yet) |
| Log in | Node | `POST /api/auth/login` | No (this is where they *get* it) |
| Load their saved game | Node | `GET /api/sessions/:username` | **Yes** |
| Start a game, move, collect, fight, use/drop items, graduate | FastAPI | `/api/game/...`, `/api/map/...`, `/api/items/...`, `/api/combat/...` | **Yes**, from Milestone 8 |
| Read the current live state (to save it) | FastAPI | `GET /api/game/session/{username}` | **Yes**, from Milestone 8 |
| Look up the map, items or enemies | FastAPI | `/api/map/landmarks`, `/api/items`, `/api/enemies` | No (these don't belong to a player) |
| Save their game | Node | `POST` or `PUT /api/sessions/:username` | **Yes** |
| Log out | (neither) | Delete the token from `sessionStorage` | — |

(FastAPI writes path parameters with braces, `{username}`; Express writes them with a colon, `:username`. They mean the same thing.)

### The whole lifecycle, start to finish

```mermaid
sequenceDiagram
    participant B as Browser
    participant N as Node :3000
    participant F as FastAPI :8000

    Note over B,F: 1. Log in
    B->>N: POST /api/auth/login
    N->>N: check password
    N-->>B: { token }
    Note over B: save token in sessionStorage

    Note over B,F: 2. Show the last save (optional)
    B->>N: GET /api/sessions/bison42<br/>Authorization: Bearer ...
    N->>N: check token
    N-->>B: { gameState: saved progress }

    loop while playing
        Note over B,F: 3. Play
        B->>F: move, collect, fight<br/>Authorization: Bearer ...
        F->>F: check token
        F-->>B: room, combat results

        Note over B,F: 4. Save at a checkpoint
        B->>F: GET /api/game/session/bison42<br/>Authorization: Bearer ...
        F-->>B: { hp, inventory, ... }
        B->>B: convert to a gameState (Task 10.2)
        B->>N: POST or PUT /api/sessions/bison42<br/>Authorization: Bearer ...
        N->>N: check token, write sessions.json
        N-->>B: 200 OK
    end

    Note over B,F: 5. Log out
    B->>B: sessionStorage.removeItem("token")
```

The browser sends the same token to both servers, and each one checks it on its own. Notice that saved progress only ever flows **from** FastAPI **to** Node, never back (see "Saves go one way" below).

### Task 10.2: Write the save converter (Milestone 8)

The two servers don't describe the player the same way. Here is FastAPI's `GET /api/game/session/{username}` response next to the `gameState` that Node hands out by default:

```jsonc
// FastAPI: GET /api/game/session/bison42
{
  "inventory": [
    { "itemId": "mug_of_coffee", "name": "Mug of Coffee", "type": "consumable", ... }
  ],
  "hp": 85,
  "maxHp": 100,
  "chapelCredits": 2,
  "currentLocation": "raley_chapel"
}

// Node: GET /api/sessions/bison42 (default for a player with no save yet)
{
  "username": "bison42",
  "gameState": {
    "currentRoom": "bison_hill",
    "hp": 100,
    "chapelCredits": 0,
    "inventory": [],
    "lastActive": "..."
  }
}
```

**Write down:** list every difference you can find between the two shapes. (There are at least three.)

Node **never looks inside `gameState`**. It stores whatever object you send and gives the same object back. So your client code decides the shape of the save.

**Do:** write a function `toSaveState(liveSession)` that takes FastAPI's response and returns a `gameState` like Node's default: `currentRoom`, `hp`, `chapelCredits`, and an `inventory` of **item ids only** (strings such as `"mug_of_coffee"`, not whole objects). Test it in the browser console by pasting the FastAPI example above (without the `...` and the `//` comment) and calling your function.

<details>
<summary>One way to write it (try it yourself first)</summary>

```js
// Turn FastAPI's live session into the gameState we store in Node.
function toSaveState(liveSession) {
    return {
        currentRoom: liveSession.currentLocation,
        hp: liveSession.hp,
        chapelCredits: liveSession.chapelCredits,
        inventory: liveSession.inventory.map((item) => item.itemId),
    };
}

async function saveGame(username) {
    const live = await GameApi.getSession(username);          // FastAPI
    const token = sessionStorage.getItem("token");

    const res = await fetch(`https://localhost:3000/api/sessions/${encodeURIComponent(username)}`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${token}`,
        },
        body: JSON.stringify({ gameState: toSaveState(live) }),
    });

    if (res.status === 401) {
        // Token missing or expired (24h): send the player back to the login screen.
    }
}
```

`map` builds a new array by running a function on each item: here it turns each item object into just its `itemId`.

</details>

**When to save.** The PRD asks for saves "at save checkpoints." Good checkpoints are moments when something worth keeping has changed: after a move, after collecting items, and after a fight ends. Saving after every single request also works, but it doubles your network traffic.

### Saves go one way

Saved games flow from FastAPI to Node, and stop there. **Loading a save back into FastAPI is out of scope for this project** (PRD FR-AUTH-04):

- After logging in, your page continues the player's **live FastAPI session** with `GET /api/game/session/{username}`. If the player never started a game, or the FastAPI server has restarted, that gives a new game at Bison Hill.
- Your page may read the latest save from Node and **show** it (for example, "Last saved in Raley Chapel with 3 Chapel Credits"), but it doesn't send it to FastAPI. FastAPI has no route that accepts one.

There's a second reason this would be hard. FastAPI tracks things the save file doesn't: each player has their own copy of every room (FR-PROG-04), recording which items are still on the floor and which enemies have been beaten. A restored game would put every voucher and every enemy back.

### Task 10.3: See the hole (optional, before Task 10.4)

Until Milestone 8, only Node checks the token, so the token only protects **the save file**. FastAPI trusts whatever username is in the URL.

**Do:** with no token at all, move `eagle7`'s character:

```bash
curl -X POST http://localhost:8000/api/game/start/eagle7
curl -X POST http://localhost:8000/api/map/move/eagle7 \
  -H "Content-Type: application/json" \
  -d '{"destinationNode": "raley_chapel"}'
```

**Check:** `200`. Nobody asked who you were. Anyone who knows a username can play as that player.

There are two common ways to close this gap:

1. **FastAPI verifies the same JWT itself.** A JWT proves itself (Part 5): checking one takes only the secret key, not a request to the server that made it. Give FastAPI the same `JWT_SECRET`, and it can check the `Authorization` header and compare the username in the token with the `{username}` in the URL, the same two checks Node does in Task 6.2. This is one of the main reasons people use JWTs: one service issues them, and any number of other services can check them without asking it.
2. **FastAPI asks Node.** On each request, FastAPI sends Node's `GET /api/auth/verify/:token` and trusts the answer. This works, but it adds an extra request to every game action, and it puts the token in a URL (see the limits list in Part 12).

The project uses **option 1**. You build it in Task 10.4.

### Task 10.4: Make FastAPI check the token (Milestone 8)

> **Use `FASTAPI_AUTHORIZATION.md` for this task.** That tutorial is the full, step-by-step version of the change below, with the in-class activities, and it's the one to follow when the two differ. The summary here shows how the change fits the rest of this tutorial.

This is your Milestone 8 change to **your own FastAPI server** (PRD FR-AUTH-05). When you're done:

- every FastAPI route whose path ends in `/{username}` needs `Authorization: Bearer <token>` with a JWT **for that same player**, or it answers `401` with `{"detail": "Valid authentication token required"}`;
- the routes without `{username}` (`/`, `/api/map/landmarks`, `/api/map/landmark/{landmark_id}`, `/api/items`, `/api/enemies`) stay public;
- a refused request changes nothing.

Work in your FastAPI folder (`backend/fastapi`), with your virtual environment active.

#### Step 1: Install two libraries

```bash
python -m pip install python-jose python-dotenv
```

Add both to your `requirements.txt` (`python-jose` may already be there):

```
python-jose==3.3.0
python-dotenv==1.0.1
```

- **python-jose** decodes and checks JWTs in Python, like `jsonwebtoken` does in Node.
- **python-dotenv** reads a `.env` file into `os.environ`, like `dotenv` does in Node.

#### Step 2: Share the secret

Create `backend/fastapi/.env`. Copy the `JWT_SECRET` line from `backend/node/.env` into it **exactly**, character for character:

```env
JWT_SECRET=3f9c0a...the same 128 hex characters as backend/node/.env...
```

Also create `backend/fastapi/.env.example` with a placeholder, and commit that one instead:

```env
# Must be EXACTLY the same as JWT_SECRET in backend/node/.env
JWT_SECRET=paste-the-same-secret-as-backend-node-.env-here
```

Run `git status`. `.env` must **not** appear: your repository's `.gitignore` already ignores it. If it does appear, stop and ask your instructor before committing.

**Write down:** what happens if the two secrets differ by one character? (Part 5 has the answer.)

#### Step 3: Load the secret in `main.py`

Add these imports at the top of `main.py` (keep your other imports):

```python
from fastapi import Body, Depends, FastAPI, Header, HTTPException
from dotenv import load_dotenv
from jose import JWTError, jwt
import os
```

Then, after the imports, load `.env` and read the secret. Like Node (Task 7.2), FastAPI refuses to start without one:

```python
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))
JWT_SECRET = os.environ.get("JWT_SECRET")
if not JWT_SECRET:
    raise RuntimeError(
        "JWT_SECRET is not set. Copy .env.example to .env and paste in the same "
        "JWT_SECRET as backend/node/.env."
    )
```

If your `main.py` already reads the secret with a fallback string, replace that part with this.

(`os.path.dirname(os.path.abspath(__file__))` is the folder `main.py` is in, so `.env` is found no matter which folder you start uvicorn from.)

#### Step 4: Write `require_player`

Write this function in `main.py`, after the code from Step 3. It's the Python version of Node's `verifyToken` plus the username check from Task 6.2:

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

How FastAPI fills in the two parameters:

- **`username`** has the same name as `{username}` in the route's path, so FastAPI passes in the username from the URL.
- **`authorization: str = Header(default="")`** tells FastAPI to read the request's `Authorization` header. It's `""` when there isn't one.

`jwt.decode` is the Python version of Node's `jwt.verify`: it checks the signature with `JWT_SECRET` and checks that `exp` is still in the future. If either check fails, or the token is garbled, it raises `JWTError` (an expired token raises a kind of `JWTError` too). `algorithms=["HS256"]` says which signing method to accept; Node signs with HS256 (Part 5's header said `"alg":"HS256"`).

Return nothing when everything checks out.

#### Step 5: Protect the player routes

Below `require_player`, add:

```python
# Add to a route as dependencies=PLAYER_ONLY to protect it
PLAYER_ONLY = [Depends(require_player)]
```

Then add `dependencies=PLAYER_ONLY` to the decorator of **every route whose path ends in `/{username}`**. For example:

```python
@app.post("/api/map/move/{username}", dependencies=PLAYER_ONLY)
async def move_to_room(username: str, request: dict = Body(...)):
```

A **dependency** is a function FastAPI runs before the route. If it raises an `HTTPException`, FastAPI sends that error and the route never runs, which is why a refused request changes nothing. You don't change the route functions themselves.

There are 10 player routes: session, move, combat start, combat turn, combat end, game start, collect, drop, use and graduate. Leave the five catalog routes alone.

#### Step 6: Keep your existing tests working, and add the auth tests

Your existing tests call player routes without a token, so they'll all fail with 401 now. Add this to `tests/conftest.py`. First, set a test secret **before** the line that imports `main`, and import `require_player`:

```python
os.environ["JWT_SECRET"] = "test-secret"   # before importing main

from main import app, require_player
```

Then add this fixture:

```python
@pytest.fixture(autouse=True)
def skip_token_check(request):
    """Let the game-logic tests call player routes without a token.

    Tests marked @pytest.mark.auth keep the real token check."""
    if request.node.get_closest_marker("auth"):
        yield
        return
    app.dependency_overrides[require_player] = lambda: None
    yield
    app.dependency_overrides.pop(require_player, None)
```

`app.dependency_overrides` is FastAPI's built-in way to swap a dependency in tests. Here it swaps `require_player` for a function that allows everything.

In `pytest.ini`, add the `auth` marker to the `markers =` list, and a `filterwarnings` setting that hides a warning from inside the `python-jose` library (it's not your code):

```ini
markers =
    ...your existing markers...
    auth: tests that keep the real JWT check (tests/test_auth.py)

filterwarnings =
    ignore:datetime.datetime.utcnow:DeprecationWarning:jose
```

Now copy the provided **`test_auth.py`** into your `tests/` folder. It's in the course materials at `web-development/requirements/text-adventure-game-ui/backend/fastapi/tests/test_auth.py`. It makes tokens exactly the way Node's login does and checks every rule in FR-AUTH-05 on all 10 player routes.

**Check:** run `pytest`. Your old tests pass exactly as they did before (the same ones, no new failures), and every test in `test_auth.py` passes. If a player route doesn't exist yet in your server, its `test_auth.py` tests fail with `404` instead of `401`; that's a missing route from an earlier milestone, not a token problem.

#### Step 7: Try it with the real servers

Start Node (`npm start` in `backend/node`) and FastAPI (`uvicorn main:app --reload` in `backend/fastapi`). Both must start; neither runs without `JWT_SECRET`. Log in as `bison42` with the Task 4.1 one-liner to set `$TOKEN`, then:

```bash
# With bison42's token: 200
curl -X POST http://localhost:8000/api/game/start/bison42 -H "Authorization: Bearer $TOKEN"

# No token: 401
curl -X POST http://localhost:8000/api/game/start/bison42

# bison42's token, eagle7's game: 401
curl http://localhost:8000/api/game/session/eagle7 -H "Authorization: Bearer $TOKEN"

# A public route: 200, no token needed
curl http://localhost:8000/api/items
```

**Predict, then do:** change one character of `JWT_SECRET` in `backend/fastapi/.env`, restart uvicorn, and run the first command again. Then put the secret back and restart.

**Write down:** FastAPI just accepted a token it has never seen before, from a server it never talked to. What exactly did it check, and what did it need in order to check it?

> **Your game page after this task.** The UI's server mode calls FastAPI's player routes without a token, so it now gets `401`s. That's expected: the next part of Milestone 8 is connecting the login screen and sending the token with every FastAPI player request (FR-INT-04). Until then, test FastAPI with pytest, `curl` or the `/docs` page, where each player route has an `authorization` box: type `Bearer ` followed by your token.

---

## Part 11: Fix Two Bugs

Both bugs are in code you've already used. Each fix is a few lines.

### Task 11.1: Find and fix a password leak

Step 1 of the register route (Task 3.5) has a problem.

**Do:** send a registration with no email, and look closely at the response:

```bash
curl -k -X POST https://localhost:3000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"leaky","password":"MySecretPassword!"}'
```

**Check:** the 400 response sends the password straight back:

```json
{"error":"Missing required fields","fields":{"username":"leaky","password":"MySecretPassword!"}}
```

The error response echoes every field it received, including the password. Error messages often end up in browser consoles, server logs, and screenshots, so this leaks the one thing the server works hardest to protect.

**Do:** fix it in [src/routes/auth.js](../text-adventure-game-ui/backend/node/src/routes/auth.js). Change the 400 response in the register route so it lists the **names** of the missing fields instead of echoing their values. For the request above, a good response is:

```json
{"error":"Missing required fields","missing":["email"]}
```

Hint: start from the array `['username', 'password', 'email']` and keep only the names whose value in `req.body` is missing. The array method `filter` does this in one line: `array.filter((name) => ...)` keeps each item for which the function returns `true`.

The login route at [line 125](../text-adventure-game-ui/backend/node/src/routes/auth.js#L125) has the same problem. Fix it the same way.

**Check:** restart the server (Ctrl+C, then `npm start`) and run the command again. The password should no longer appear anywhere in the response.

### Task 11.2: Find and fix a data-loss bug

Look at `loadUsers` in [src/routes/auth.js](../text-adventure-game-ui/backend/node/src/routes/auth.js#L24):

```js
function loadUsers() {
  try {
    if (fs.existsSync(usersFilePath)) {
      const data = fs.readFileSync(usersFilePath, 'utf8');
      return JSON.parse(data);
    }
  } catch (error) {
    console.error('Error loading users:', error);
  }
  return { users: {} };
}
```

`JSON.parse` throws an error if the file isn't valid JSON. The `catch` prints the error, and then the function carries on and returns an **empty** list of users. Think about what the register route does next with that empty list.

**Predict:** `users.json` gets one stray character in it. Then someone registers. What happens to everyone who was already registered?

**Do:** first, **back up your real users file**, so you can get `bison42` and `eagle7` back:

```bash
cp data/users.json data/users.backup.json
```

Now break the file on purpose by adding **one comma** to the very end of it. (`>>` adds text to the end of a file; JSON doesn't allow anything after the closing `}`.)

```bash
echo "," >> data/users.json
```

Then register a new user:

```bash
curl -k -X POST https://localhost:3000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"carol","password":"password123","email":"carol@okbu.edu"}'
```

**Check:** the response says `"User registered successfully"`, and the server terminal prints `Error loading users:`. Now open `data/users.json`. **Only `carol` is left.** `bison42` and `eagle7` are gone. One typo deleted every account.

The bug: when the file *can't be read*, the code pretends it's *empty*, and then the register route saves that empty-plus-one list over the real file.

**Do:** put your users back:

```bash
cp data/users.backup.json data/users.json
```

**Do:** fix `loadUsers` so a broken file **stops the request** instead of being treated as empty. There are two different situations, and they need different answers:

| Situation | What should happen |
|-----------|--------------------|
| The file doesn't exist yet (the very first run) | Return `{ users: {} }`. That's correct: there really are no users |
| The file exists but can't be read or parsed | **Don't** return anything. Let the error escape the function |

Hint: you don't need a `try`/`catch` at all. If `JSON.parse` throws and nothing catches it, the error travels up out of the route, and Express answers **500 Internal Server Error** without running the rest of the route, so nothing gets written.

`loadSessions` in [src/routes/sessions.js](../text-adventure-game-ui/backend/node/src/routes/sessions.js#L22) has the same bug: a broken `sessions.json` would let one save wipe out everyone else's saved games. Fix it the same way.

**Check:** restart the server. Break `data/users.json` again (back it up first), and register again. This time you should get a `500` response, and `data/users.json` should still contain everyone. Restore your backup when you're done, and delete the backup files:

```bash
cp data/users.backup.json data/users.json
rm data/users.backup.json
```

**Write down:** why is "stop and report an error" better here than "keep going with an empty list"? Can you think of a situation where returning an empty list *would* be the right choice?

---

## Part 12: Wrap Up

### Status codes you saw

| Code | Name | When this backend sends it |
|------|------|----------------------------|
| 200 | OK | Login succeeded; saved game read or saved |
| 201 | Created | Registration succeeded |
| 400 | Bad Request | A required field is missing when registering, or `gameState` is missing when saving |
| **401** | **Unauthorized** | Wrong username/password; a missing field when logging in; missing, forged, or expired token; token for a different user |
| 404 | Not Found | `DELETE` found no saved game to clear |
| 409 | Conflict | Username already taken |
| 500 | Internal Server Error | The server couldn't write its data file |

> **401 vs. 403.** HTTP also has **403 Forbidden**, which strictly means "I know who you are, and you're still not allowed." A genuine token for the wrong user (Task 6.3, #4) is really a 403 case. This backend returns 401 for both to keep things simple. Real APIs often split them.

### Limits of this design

This backend is meant for learning. It works, but a production system (one real people depend on) would handle these differently. You've already seen several of them first-hand.

1. **"Logout" doesn't kill the token** (Task 8.3). Real systems use short expiry times (such as 15 minutes) plus "refresh tokens" that get a new short-lived token when needed, or keep a blocklist of cancelled tokens.
2. **Tokens in URLs leak.** `/api/auth/verify/:token` puts the token in the URL path. URLs get written to server logs, browser history, and logs on the network, so a token there can be copied by anyone who reads those. Headers such as `Authorization` aren't normally logged. Use headers for tokens.
3. **No password rules.** Registration accepts any password, even `a`. Real systems require a minimum length and often check against lists of passwords that have leaked in past break-ins.
4. **No rate limiting.** Nothing stops a script from trying thousands of passwords a minute. bcrypt's slowness helps (Task 3.4), but real systems also lock out or slow down repeated failed logins.
5. **Development certificate trust.** Local Node requests use HTTPS with a self-signed certificate. The browser must trust that certificate; curl examples use `-k` for local testing. Production must use a trusted certificate.
6. **JSON files, not a database.** Two requests saving at the same moment could overwrite each other's changes. A database handles this safely.
7. **Every server that checks tokens holds the secret.** After Task 10.4, FastAPI has `JWT_SECRET` too, and whoever has it can sign tokens, not just check them. So there are now two copies of the master key to protect. Larger systems sign with a **private key** and give checking servers only a matching **public key** (RS256), which can check tokens but can't make them.
8. **Any script on the page can read the token.** `sessionStorage` and `localStorage` (Part 9) are readable by every script running on your page. If an attacker gets their own script onto the page (an **XSS** attack), they can copy the token and use it. Production apps often keep tokens in `HttpOnly` cookies instead. This project uses browser storage as a teaching simplification.
9. **Saved games aren't checked.** Node stores whatever `gameState` the client sends (Part 10), so a client could save `"hp": 9999` or a room that doesn't exist. A real system checks each field's type and allowed values before saving.

### Vocabulary

| Term | Meaning |
|------|---------|
| **API** | The set of requests a server understands |
| **Authentication** | Proving who you are |
| **Authorization** | Deciding what you're allowed to do |
| **Base64 / Base64URL** | An encoding that writes any data with 64 safe characters. Anyone can decode it |
| **Bearer token** | A token that grants access to whoever holds it |
| **bcrypt** | A deliberately slow password-hashing function that adds a salt |
| **Claim** | One fact inside a JWT payload, such as `username` or `exp` |
| **Client** | A program that sends requests (a browser, curl) |
| **CORS** | The browser rule that decides whether a page may read responses from a different origin |
| **Cost factor** | The bcrypt setting that controls how slow each hash is; each +1 doubles the work |
| **Encoding** | Rewriting data in another form anyone can reverse. Not secret |
| **Encryption** | Scrambling data so only someone with the key can read it |
| **Endpoint / route** | One method-and-path combination the server handles, such as `POST /api/auth/login` |
| **Environment variable** | A setting passed to a program from outside its code, such as `JWT_SECRET` in `.env` |
| **Expiry (`exp`)** | The time after which a token stops working |
| **Hash** | The fixed-length, one-way "fingerprint" a hash function makes from its input |
| **Header (HTTP)** | A labeled piece of extra information on a request or response, such as `Authorization` |
| **HMAC-SHA256 (HS256)** | Hashing a message together with a secret key; how JWT signatures are made here |
| **HTTP** | The rules for requests and responses between clients and servers |
| **JSON** | A text format for data that looks like a JavaScript object |
| **JWT** | JSON Web Token: `header.payload.signature`, a signed token that says who you are |
| **Origin** | The scheme + host + port a page comes from, such as `http://localhost:5500` |
| **Path parameter** | A part of the path that changes, such as `:username` |
| **Payload** | The data a JWT carries |
| **Port** | A numbered door on a computer where a server listens |
| **Protected route** | A route that only answers if you send a valid token |
| **Salt** | Random data mixed into a password before hashing, so equal passwords get different hashes |
| **Secret key** | The private value the server uses to sign and verify tokens |
| **Server** | A program that waits for requests and answers them |
| **Signature** | A code, computed with the secret key, that proves the token hasn't been changed |
| **Stateless** | The server keeps no memory of past requests; each request carries everything needed |
| **Status code** | The three-digit number in a response that says how it went |
| **Token** | A piece of text the server gives you after login, which you send back to prove who you are |
| **Unix time** | A time written as the number of seconds since January 1, 1970 |

### Check your understanding

1. Someone steals `data/users.json`. Can they log in as `bison42`? Why or why not?
2. Two students both choose the password `password123`. Why are their stored hashes different?
3. In the bcrypt hash `$2b$12$...`, what does the `12` tell you? Would hashing take more or less time than with `10`?
4. What is the difference between encoding and encryption? Which one is used inside a JWT?
5. You decode a JWT and see `{"username": "bison42"}`. You change it to `"eagle7"` and re-encode it. What happens when you send it to `GET /api/sessions/eagle7`, and which line of code stops you?
6. Why does login return `Invalid credentials` for both a wrong username *and* a wrong password?
7. `bison42` has a genuine token and requests `GET /api/sessions/eagle7`. Which part of the `if` condition rejects it? Is that authentication or authorization?
8. After you call `DELETE /api/sessions/bison42`, does your token still work? What would you have to change for it to stop working?
9. Why would it be dangerous to commit your `.env` file to GitHub? What could someone do with it that you did in Task 7.2?
10. You restart the FastAPI server in the middle of a game. What happens to your progress? What would still be there?
11. Which server do you send the token to when you move to a new room? Why?
12. Your save code sends FastAPI's `inventory` array straight to Node without converting it. Does Node reject it? What problem might it cause later?
13. After Milestone 8, FastAPI checks JWTs without ever contacting Node. What does it need, and why does that work?
14. In Task 11.1 the server echoed a password back in an error message. Name two places that error message could end up where someone else might read it.

---

## Revision History

Newest version first. If a change affects something you've already done, the last column tells you what to update.

| Version | Date | What Changed | What You Need to Do |
|---|---|---|---|
| 1.6 | 2026-11-15 | Added this revision history. Task 1.1 explains the `Connection refused` line curl may print: the Node server now listens only on `127.0.0.1`, so curl's first try at the IPv6 address `::1` fails before it connects. | Pull the Node.js update (it changes `src/server.js`). Nothing else. |
| 1.5 | 2026-11-11 | The tutorial moved to `web-development/authentication/`, next to `FASTAPI_AUTHORIZATION.md` and the slides. Its code links point to your `backend/node` folder. The old copy in `backend/node/` was removed. Task 10.4 now points to `FASTAPI_AUTHORIZATION.md` for the full step-by-step version. | Use this copy. Follow `FASTAPI_AUTHORIZATION.md` for the Milestone 8 FastAPI change. |
| 1.4 | 2026-11-11 | The Node server no longer has a fallback secret: it refuses to start without `JWT_SECRET` (Part 0 shows the error). Task 7.2 now shows the same attack by starting the server with the old, well-known secret. Task 10.4 Step 3 makes FastAPI refuse to start without `JWT_SECRET` too. | If Node stops with `ERROR: JWT_SECRET is not set`, check your `.env`. In FastAPI, replace a fallback secret with the Step 3 code. |
| 1.3 | 2026-11-11 | FastAPI's token check (Task 10.4) moved from Milestone 7 to **Milestone 8** (PRD 2.10.0). Code line links updated for the Node.js update. The status-code table now says login answers `401` for a missing field, and `404` only when `DELETE` finds no save. | Pull the Node.js update. Do Task 10.4 in Milestone 8. |
| 1.2 | 2026-10-30 | Part 10: saves go one way, from FastAPI to Node. Loading a save back into FastAPI is out of scope (PRD 2.8.1). The lifecycle diagram shows when to save. | Don't build a way to load a save into FastAPI. |
| 1.1 | 2026-10-30 | New Task 10.4: make FastAPI check the token (PRD 2.8.0). Task 10.3 is now "See the hole." Part 10 explains that both servers check the same token. | Do Task 10.4 when your milestone calls for it. |
| 1.0 | 2026-10-30 | First version. | — |
