# Milestone 007 Defect Index — Zach King

**Assignment:** Milestone 7: a login page, built with AI, connected to the provided Node.js backend (unchanged). Requirements: FR-AUTH-01 (register), FR-AUTH-02 (login), FR-RTE-NODE-02 (register errors), FR-RTE-NODE-03 (login errors), FR-RTE-NODE-04 (verify a stored token).
**Reviewed version:** `zaking1007-bit/OBU-programming-notebook`, branch `cis-2623-milestone-007`, commit `a2d00c1` (2026-11-06, "Finished M007"). Page: `ui/index.html:34-65`, `ui/api.js:62-93`, `ui/app.js:97-147`.
**How it was tested:** your page's own `index.html` and scripts ran in `jsdom` against the provided backend at `http://localhost:3000`.

Your login and register screens are well built, but as submitted they can't reach the provided backend. The page sends every request to `https://localhost:3000`, and the provided backend serves plain HTTP. With that one URL changed to `http`, register, the error messages and login all worked. The page never checks a stored token with verify.

## Defects

| # | File:line | What's wrong | How to fix it | Requirement |
|:-:|---|---|---|---|
| 1 | `ui/api.js:15` | `AUTH_BASE = "https://localhost:3000"`. The provided backend is HTTP, so every register and login request fails with "Can't reach Node authentication at https://localhost:3000". | Use `http://localhost:3000`. | FR-AUTH-01, FR-AUTH-02, FR-RTE-NODE-02, FR-RTE-NODE-03 |
| 2 | `backend/node/src/server.js:75-93` | You switched the provided backend to HTTPS. It reads certificate files that aren't in the repository, so it crashes from a fresh clone. Milestone 7 didn't ask for backend changes. | Restore the provided `server.js` (`app.listen(PORT, …)` over HTTP). | General |
| 3 | `ui/app.js` | No code calls `/api/auth/verify/:token`. The token in `sessionStorage` is never checked, so a reload always shows the login screen. | On load, if `sessionStorage` has a token, call `GET /api/auth/verify/:token`. On 200, resume as that user; on 401, remove the token and show the login screen. | FR-RTE-NODE-04 |

## Suggestions

| # | File:line | What could be better | How to change it |
|:-:|---|---|---|
| 4 | `ui/app.js:123-126` | Login waits for FastAPI's catalogs, so with Node running but FastAPI down, nobody can log in. | Say on the login screen that both services must be running. |
| 5 | — | The work is only on `cis-2623-milestone-007`. | Merge it into `main`. |

## How your page did

| Scenario | Expected | As submitted | With the URL changed to `http` | |
|---|---|---|---|:-:|
| Register a new user | account created, player told | "Can't reach Node authentication…" | "Account created. Log in…" | ✗ (item 1) |
| Register the same user again | error shown | can't reach Node | "User already exists" | ✗ (item 1) |
| Register with no email | error shown | the browser's required-field prompt | same | ✓ |
| Wrong password / unknown user | error shown, no token | can't reach Node | "Invalid credentials" | ✗ (item 1) |
| Log in | token stored, into the game | can't reach Node | token in `sessionStorage`, into the game | ✗ (item 1) |
| Reload with the stored token | session resumes | — | back at the login screen | ✗ (item 3) |
| Reload with an expired token | token cleared, back to login | — | not checked | ✗ (item 3) |
