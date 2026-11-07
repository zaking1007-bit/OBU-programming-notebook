# OBU Campus Adventure - Node.js Backend

A Node.js (Express) server for the OBU Campus Adventure game. It handles user accounts, logins (JSON Web Tokens), and saved games.

**New to authentication?** Start with the hands-on tutorial, [AUTHENTICATION.md](AUTHENTICATION.md). This README is the quick reference.

## Overview

This Node.js service is one half of a two-backend system for the OBU Campus Adventure game:

- **Node.js (this backend)**: user registration, login, JWT tokens, and saved games, stored in JSON files
- **FastAPI (Python backend)**: the live game: map navigation, items, and combat

## Architecture

```mermaid
flowchart TB
    B["<b>Browser</b>"]
    B -->|"HTTPS: register, login, save, load<br/>(with Bearer token)"| N["<b>Node.js :3000</b><br/>accounts + saved games"]
    B -->|"HTTP: move, collect, combat...<br/>(with Bearer token)"| F["<b>FastAPI :8000</b><br/>the live game"]
    N -.-|"same JWT_SECRET"| F
    N --> UJ[("users.json")]
    N --> SJ[("sessions.json")]
    F --> M[("user_sessions<br/>(in memory)")]
```

The two backends don't talk to each other; the browser calls both. From Milestone 7, FastAPI checks the same tokens Node signs, using the same `JWT_SECRET` in its own `.env` (PRD FR-AUTH-05). See [AUTHENTICATION.md](AUTHENTICATION.md) Part 10 for how they fit together; Task 10.4 walks through the FastAPI change.

## Prerequisites

- Node.js 18 or newer (comes with npm)
- A Bash terminal: Terminal on macOS or Linux, **Git Bash** on Windows

See the Prerequisites section of [AUTHENTICATION.md](AUTHENTICATION.md) for install steps.

## Installation

From the project folder:

```bash
cd backend/node
npm install
```

## Configuration

Copy the example settings file:

```bash
cp .env.example .env
```

Then replace the `JWT_SECRET` value in `.env` with a long random string:

```bash
node -e "console.log(require('crypto').randomBytes(64).toString('hex'))"
```

| Setting | Default | Meaning |
|---------|---------|---------|
| `PORT` | `3000` | Port the server listens on |
| `TLS_KEY_PATH` | `../fastapi/certs/localhost-key.pem` | Local HTTPS private-key path, relative to `backend/node` when configured |
| `TLS_CERT_PATH` | `../fastapi/certs/localhost.pem` | Local HTTPS certificate path, relative to `backend/node` when configured |
| `JWT_SECRET` | a fallback string in the source code | The secret key that signs tokens. **Always set it.** If it's missing, the server prints a warning at startup, because anyone who has read the code can forge tokens. It must match `JWT_SECRET` in `backend/fastapi/.env`, or FastAPI rejects every token |
| `JWT_EXPIRY` | `24h` | How long a token lasts, such as `24h` or `30s` |
| `DATA_DIR` | `data/` | Folder for `users.json` and `sessions.json`. The tests use this to work in a temporary folder |

`.env` is listed in `.gitignore`. Never commit it.

### Local HTTPS certificate

The Node service reuses FastAPI's local certificate under `backend/fastapi/certs/`. These files are intentionally ignored by Git, so generate them once on each machine if they are missing. From `backend/node`, the recommended option is `mkcert`:

```bash
mkdir -p ../fastapi/certs
mkcert -install
mkcert -cert-file ../fastapi/certs/localhost.pem -key-file ../fastapi/certs/localhost-key.pem localhost 127.0.0.1 ::1
```

Alternatively, create a self-signed certificate with OpenSSL:

```bash
mkdir -p ../fastapi/certs
openssl req -x509 -newkey rsa:2048 -nodes -days 365 \
  -keyout ../fastapi/certs/localhost-key.pem \
  -out ../fastapi/certs/localhost.pem \
  -subj "/CN=localhost" \
  -addext "subjectAltName=DNS:localhost,IP:127.0.0.1,IP:::1"
```

The certificate must cover `localhost`; the browser must trust it before the UI can call the Node service. The same files can be configured for FastAPI.

## Running the Server

```bash
npm start
```

Stop it with Ctrl+C. Restart it after you change code or `.env`.
The service now listens over HTTPS on port 3000. Stop any older Node process already using that port before starting this version.

`npm run dev` also works: it uses `nodemon` to restart automatically when files change. The service loads users into memory at startup and writes changes to `users.json`; session routes also persist to `sessions.json`. Use `npm start` while working through the tutorial.

The Node service uses local HTTPS by default, sharing the development certificate with FastAPI. If you use a browser to call the service, open `https://localhost:3000/` first and trust the local certificate when prompted. For curl examples with this self-signed certificate, use `curl -k` (or configure curl to trust the certificate).

## Testing

```bash
npm test
```

This runs every test and prints a coverage report. The tests use a temporary data folder and their own secret (see `jest.setup.js`), so they never change your `data/` files or depend on your `.env`.

| File | What it tests |
|------|---------------|
| `__tests__/auth.test.js` | Register, login, verify routes, and startup user loading |
| `__tests__/server.test.js` | Service status and route catalog |
| `__tests__/sessions.test.js` | Saved-game routes, including missing, invalid, expired, and wrong-user tokens |
| `__tests__/integration.test.js` | A full register → login → save → load → update → clear flow, and several users at once |
| `__tests__/data.test.js` | The JSON files the routes write |
| `__tests__/utils.test.js` | JWT signing/verifying and bcrypt hashing on their own |

## API Endpoints

### `GET /`

Service status and a list of routes.

### Authentication

#### `POST /api/auth/register`

Create a user. The password is stored as a bcrypt hash.

**Request body:**
```json
{
  "username": "bison42",
  "password": "password123",
  "email": "bison42@okbu.edu"
}
```

**Response (201):**
```json
{
  "message": "User registered successfully",
  "user": {
    "username": "bison42",
    "email": "bison42@okbu.edu",
    "createdAt": "2026-10-30T14:00:00.000Z"
  }
}
```

**Errors:** 400 if a field is missing, 409 if the username is taken.

#### `POST /api/auth/login`

Log in and receive a JWT.

**Request body:**
```json
{
  "username": "bison42",
  "password": "password123"
}
```

**Response (200):**
```json
{
  "message": "Login successful",
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "username": "bison42",
    "email": "bison42@okbu.edu",
    "lastLogin": "2026-10-30T14:05:00.000Z"
  }
}
```

**Errors:** 400 if a field is missing, 401 `Invalid credentials` for a wrong username **or** wrong password.

#### `GET /api/auth/verify/:token`

Check a token's signature and expiry. Meant for testing.

**Response (200):**
```json
{ "valid": true, "username": "bison42" }
```

**Errors:** 401 with `"error": "Token expired"` or `"error": "Invalid token"`.

### Saved Games

Every `/api/sessions` route needs this header, and the token's username must match `:username` in the path:

```
Authorization: Bearer <token>
```

Otherwise the route answers **401 Unauthorized**.

#### `GET /api/sessions/:username`

Get the saved game, or a fresh starting state if there's no save yet.

**Response (200):**
```json
{
  "username": "bison42",
  "gameState": {
    "currentRoom": "bison_hill",
    "hp": 100,
    "chapelCredits": 0,
    "inventory": [],
    "lastActive": "2026-10-30T14:05:00.000Z"
  }
}
```

#### `POST /api/sessions/:username`

Replace the whole saved game.

**Request body:**
```json
{
  "gameState": {
    "currentRoom": "raley_chapel",
    "hp": 90,
    "chapelCredits": 1,
    "inventory": ["mug_of_coffee"]
  }
}
```

**Response (200):**
```json
{
  "message": "Session saved successfully",
  "username": "bison42",
  "gameState": {
    "currentRoom": "raley_chapel",
    "hp": 90,
    "chapelCredits": 1,
    "inventory": ["mug_of_coffee"]
  }
}
```

**Errors:** 400 if `gameState` is missing.

Node doesn't check what's inside `gameState`: it saves whatever object you send.

#### `PUT /api/sessions/:username`

Change only the fields you send. The rest of the saved game stays the same.

**Request body:**
```json
{
  "gameState": {
    "hp": 85,
    "chapelCredits": 2
  }
}
```

#### `DELETE /api/sessions/:username`

Delete the saved game.

**Response (200):**
```json
{
  "message": "Session cleared successfully",
  "username": "bison42"
}
```

**Errors:** 404 if there's no saved game.

This does **not** log the user out: the token keeps working until it expires. To log out, the client deletes its copy of the token.

## Data Files

The server stores data in two JSON files in `data/` (or `DATA_DIR`). They're listed in `.gitignore`, so they never get committed. The server creates `users.json` when it starts, and `sessions.json` the first time a game is saved.

### `users.json`

```json
{
  "users": {
    "bison42": {
      "username": "bison42",
      "email": "bison42@okbu.edu",
      "password": "$2b$10$...",
      "createdAt": "2026-10-30T14:00:00.000Z",
      "lastLogin": "2026-10-30T14:05:00.000Z"
    }
  }
}
```

### `sessions.json`

```json
{
  "sessions": {
    "bison42": {
      "gameState": {
        "currentRoom": "raley_chapel",
        "hp": 90,
        "chapelCredits": 1,
        "inventory": ["mug_of_coffee"]
      },
      "lastActive": "2026-10-30T14:10:00.000Z"
    }
  }
}
```

Don't edit these files by hand while the server is running. One stray character makes a file unreadable, and the tutorial's Task 11.2 shows what the server does then.

## Project Structure

```
backend/node/
├── src/
│   ├── server.js              # Starts the Express app and mounts the routes
│   └── routes/
│       ├── auth.js            # Register, login, verify
│       └── sessions.js        # Saved-game routes (need a token)
├── data/                      # users.json and sessions.json (not committed)
├── __tests__/                 # Jest tests
├── AUTHENTICATION.md          # Hands-on tutorial
├── .env.example               # Settings to copy into .env
├── jest.config.js             # Jest settings
├── jest.setup.js              # Gives each test file a temporary data folder
├── package.json
└── README.md                  # This file
```

## Error Codes

| Code | When |
|------|------|
| 400 Bad Request | A required field is missing |
| 401 Unauthorized | Wrong username/password; missing, forged, or expired token; token for a different user |
| 404 Not Found | The user or saved game doesn't exist |
| 409 Conflict | Username already taken |
| 500 Internal Server Error | The server couldn't read or write its data |

## Security Notes

This backend is built for learning. [AUTHENTICATION.md](AUTHENTICATION.md) Part 12 lists what a production system would change. In short:

1. **Set `JWT_SECRET`.** Without it, anyone who has read the code can forge a token for any user.
2. **Passwords** are stored as bcrypt hashes (cost factor 10), never as plain text.
3. **Tokens expire** after 24 hours by default, and can't be cancelled before that.
4. **Use HTTPS.** Node runs over local HTTPS with the development certificate. Production must use a trusted certificate.
5. **Two servers hold the secret.** From Milestone 7, FastAPI checks tokens with the same `JWT_SECRET`, so both `.env` files must match and both must stay out of Git.

## License

MIT
