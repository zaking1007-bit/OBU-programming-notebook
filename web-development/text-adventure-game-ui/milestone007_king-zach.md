# Milestone 007 Defect Index — Zach King

**Assignment:** Milestone 7: a login page, built with AI, connected to the provided Node.js backend (unchanged). Requirements: FR-AUTH-01 (register), FR-AUTH-02 (login), FR-RTE-NODE-02 (register errors), FR-RTE-NODE-03 (login errors), FR-RTE-NODE-04 (verify a stored token).
**Reviewed version:** `zaking1007-bit/OBU-programming-notebook`, branch `main`, commit `70f7454` (2026-11-13, "Resubmit - M007"). This replaces the review of your first submission, `a2d00c1` on `cis-2623-milestone-007`. Page: `ui/index.html:33-64`, `ui/api.js:95-134`, `ui/app.js:106-160` and `:551-601`.
**How it was tested:** your page's own `index.html` and scripts ran in `jsdom` against the provided backend at `http://localhost:3000`, using the 10-30, 11-11 and 11-15 versions on `main`. Your FastAPI server ran behind it.

Your resubmission fixes both problems from the first review:
- the page now talks to the provided backend over plain HTTP (`ui/api.js:37`);
- it checks a stored token with `/api/auth/verify/:token` when the page loads, so a valid session resumes after a reload and a rejected one sends the player back to the login screen.

Register, login and every error message worked against all three backend versions.

No defects.

## Suggestions

| # | File:line | What could be better | How to change it | Requirement |
|:-:|---|---|---|---|
| 1 | `ui/app.js:583` | Every 401 from verify shows "Your saved sign-in has expired", even for a garbled or tampered token, which Node reports as "Invalid token". | Show Node's message: `setAuthStatus(error.detail \|\| "Please log in again.", true)`. `error.detail` holds "Token expired" or "Invalid token". | FR-RTE-NODE-04 |
| 2 | — | Your old HTTPS work is still on the `cis-2623-milestone-007` branch. | Leave it alone or delete the branch, so it isn't confused with `main`. | General |

Your Jest test for the auth calls (`backend/node/__tests__/ui-api.test.js`) and the clear messages when a service isn't running are good touches.

## How your page did

| Scenario | Expected | Your page | |
|---|---|---|:-:|
| Register a new user | account created, player told | "Account created. Log in to start your campus journey." | ✓ |
| Register the same user again | Node's message shown | "User already exists" | ✓ |
| Register with no email | error shown | the browser's required-field prompt | ✓ |
| Wrong password / unknown user | error shown, stays on login, no token | "Invalid credentials" | ✓ |
| Log in | token stored, into the game | token in `sessionStorage`, into the game | ✓ |
| Reload with the stored token | session resumes (verify → 200) | resumed | ✓ |
| Reload with an expired token | token cleared, back to login | cleared, login screen | ✓ |
| Reload with a garbled token | token cleared, back to login | cleared, login screen (message says "expired": item 1) | ✓ |
