# Milestone 006 Defect Index — Zach King

**Assignment:** Milestone 6 — Graduation Route, Gameplay Hardening & Vanilla Sign-off (FR-RTE-FAST-15, FR-PROG-02, FR-UI-03, FR-CMB-04)  
**Reviewed version:** `zaking1007-bit/OBU-programming-notebook`, branch `main`, commit `e33d52b` (2026-11-02, "Finished M006")  
**Project folder:** `web-development/text-adventure-game-ui/` (backend in `backend/fastapi/`, page in `ui/`)  
**Your tests:** 102 passed.

All file paths below are relative to `web-development/text-adventure-game-ui/`, and the line numbers refer to commit `e33d52b`. To view a file at that commit, run `git show e33d52b:web-development/text-adventure-game-ui/backend/fastapi/main.py`. The **Requirement** column shows which requirement each item relates to; "General" items are about the project as a whole.

Everything in Milestone 6 works. Your graduate route handles every condition; a fresh player can play to graduation through your routes; and your page shows the win and game-over screens from the server's responses. Your tests cover every graduation rule, including a parametrized test for each missing requirement.

## Suggestions

No defects were found in the Milestone 6 requirements. These are suggestions.

| # | File:line | What could be better | How to change it | Requirement |
|:-:|---|---|---|---|
| 1 | `ui/app.js` (win dialog) | The win dialog's text is fixed ("CONGRATULATIONS, BISON! …"). The server's own message appears in the dialogue box instead. | Put the graduate response's `message` in the dialog, so the screen shows what the server said. | FR-UI-03 |

## How your graduate route did

Each request was sent to your backend with FastAPI's `TestClient`, after setting the player's room, credits and items in the session. You can turn these into tests.

| Request | Expected | Yours | |
|---|---|---|:-:|
| A new game at Bison Hill, then Graduate | 400 | same | ✓ |
| At Thurmond Hall with 8 Chapel Credits and the Diploma Application | 200, `graduated: true` | same | ✓ |
| At Thurmond Hall with 7 credits and the diploma | 400 | same | ✓ |
| At Thurmond Hall with 8 credits and no diploma | 400 | same | ✓ |
| At Mabee with 8 credits and the diploma | 400 | same | ✓ |
| A username that has never started a game | 400 (not 500) | same | ✓ |

## Your tests for graduation

| Case the requirement names | Tested? | Where |
|---|:-:|---|
| Success | ✓ | `backend/fastapi/tests/test_main.py:884` |
| Not at Thurmond Hall → 400 | ✓ | `:875`, `:923` |
| Fewer than 8 credits → 400 | ✓ | `:923` |
| No Diploma Application → 400 | ✓ | `:923` |

## How the game and your page did

The play-through used only your routes, starting from a new game, with attack damage fixed at 20 so it's repeatable. The page checks served your page with `USE_SERVER = true` against your server. To set up each screen quickly, the player's credits, items or HP were set on the server first; then the page's own buttons were clicked.

| Check | Expected | Yours | |
|---|---|---|:-:|
| Play-through: Raley Chapel → Bison Hill → Mabee → Thurmond → Parking Lot → Woodward → Geiger → Bison Hill → Mabee → Thurmond, then Graduate | 8 Chapel Credits; graduation succeeds | graduated with 8 credits | ✓ |
| Page: with 8 credits and the diploma, click Mabee → Thurmond → **Graduate** | the win screen, from the server's response | the win dialog opened after the 200 response | ✓ |
| Page: at 1 HP, click Raley Chapel → **Start combat** → attack | the game-over screen from the `defeat` turn; back at Bison Hill | "GAME OVER // PLAYER HP 0 …" with the server's log; the player was reset to Bison Hill | ✓ |
