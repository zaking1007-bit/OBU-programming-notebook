# Milestone 005 Defect Index — Zach King

**Assignment:** Milestone 5 — Vanilla JS ↔ FastAPI Integration + Item Use/Drop Routes (FR-RTE-FAST-13, FR-RTE-FAST-14, FR-INV-02, FR-INV-03, FR-INT-01, FR-INT-02)  
**Reviewed version:** `zaking1007-bit/OBU-programming-notebook`, branch `main`, commit `e3bcf80` (2026-10-30, "Merge branch 'm5-ui-prep'")  
**Project folder:** `web-development/text-adventure-game-ui/` (backend in `backend/fastapi/`, page in `ui/`)  
**Your tests:** 78 passed.

All file paths below are relative to `web-development/text-adventure-game-ui/`, and the line numbers refer to commit `e3bcf80` (your `main` branch). To view that version of a file, run `git show e3bcf80:web-development/text-adventure-game-ui/backend/fastapi/main.py`. The **Requirement** column shows which requirement each item relates to; "General" items are about the project as a whole.

Your backend was started with `uvicorn main:app`, and your page (`ui/index.html`, with `USE_SERVER = true`) was loaded in a browser and played against it. Your drop and use routes were also called directly.

Your page works end to end against your own FastAPI server: it loads live data, clicking a travel label moves you, and combat, collecting, using and dropping all work. Your drop and use routes passed every check. The items below are about tests and cleanup.

## Defects

| # | File:line | What's wrong | How to fix it | Requirement |
|:-:|---|---|---|---|
| 1 | `backend/fastapi/tests/test_main.py:631` | The only drop test checks a successful drop. Nothing tests the two errors the requirement names. | Add a test that drops an item you don't have (expect 400) and one that drops during a fight (start combat first; expect 400, and the item stays in the inventory). | FR-RTE-FAST-13 |
| 2 | `backend/fastapi/tests/test_main.py` (no test) | Your use tests cover the cap, consuming the item, and the two 400s (`:178`, `:197`, `:608`), but not using an item **during a fight**. | Start combat at Raley Chapel, set HP to 50, use coffee: expect 200, HP 70, and the enemy's HP and the player's HP unchanged by any counterattack. | FR-RTE-FAST-14 |
| 3 | `backend/fastapi/main.py:125-192` | These lines register `/`, `/api/game/start/{username}`, `/api/game/session/{username}`, `/api/game/graduate/{username}`, `/api/map/landmarks` and `/api/items` a first time; the same routes are defined again from `main.py:210`. FastAPI uses the first definition, so the second copies never run, and editing them changes nothing. | Delete one set, so each route is defined once. | General |

## How your drop and use routes did

Each request was sent to your backend with FastAPI's `TestClient`. You can turn these into tests.

| Request | Expected | Yours | |
|---|---|---|:-:|
| Drop `study_guide` you own, at Mabee | 200; gone from the inventory; back in the room (you can pick it up again) | same | ✓ |
| Drop `bison_pass` (not owned) | 400 | same | ✓ |
| Drop `library_card` during a fight at Raley Chapel | 400; still in the inventory | same | ✓ |
| Use `mug_of_coffee` at 70 HP | 200; HP 90; coffee removed | same | ✓ |
| Use `mug_of_coffee` at 95 HP | 200; HP 100 (capped at `maxHp`) | same | ✓ |
| Use `gc_burger` (not owned) | 400 | same | ✓ |
| Use `library_card` (not a consumable) | 400; card kept | same | ✓ |
| Use `mug_of_coffee` during a fight, at 50 HP | 200; HP 70; the enemy doesn't counterattack | same | ✓ |

## Your tests for these routes

| Case the requirement names | Tested? | Where |
|---|:-:|---|
| Drop: success | ✓ | `backend/fastapi/tests/test_main.py:631` |
| Drop: not owned → 400 | ✗ | none |
| Drop: during a fight → 400 | ✗ | none |
| Use: heals, caps, removes | ✓ | `:178`, `:608` |
| Use: not owned → 400 | ✓ | `:197` |
| Use: not usable → 400 | ✓ | `:197` |
| Use: during a fight, no counterattack | ✗ | none |

## How your page did against your server

Your backend ran on `http://localhost:8000`; your page was served on `http://localhost` and loaded in a browser. Rows 3–9 call `GameApi` in the browser's console as a second player (`u`), the same way README §4 suggests.

| Step | Expected | Yours | |
|---|---|---|:-:|
| Load the page with `USE_SERVER = true` | `GET` landmarks, items, enemies, `POST game/start/freshman`, `GET game/session/freshman`, all 200; the page shows HP and Chapel Credits | same | ✓ |
| Click the **Raley Chapel** path | `POST /api/map/move/freshman` with `{"destinationNode": "raley_chapel"}` → 200; the page shows Raley Chapel | Your paths are labels (from your Milestone 4 design); clicking the Raley Chapel travel label sent the request | ✓ |
| `GameApi.getSession(u)` (TODO 1) | the session: inventory, hp, maxHp, chapelCredits, currentLocation | same | ✓ |
| `GameApi.move(u, "mabee_library")` (TODO 2) | Mabee's room details | same | ✓ |
| `collect` Study Guide and Library Card, then `dropItem` the card | 2 collected; then 1 item, card back in the room | same | ✓ |
| `GameApi.move(u, "geiger_center")` from Mabee | an error with status 400 (not adjacent) | same | ✓ |
| `GameApi.combatTurn(u, "attack")` with no fight | an error with status 400 | same | ✓ |
| At Raley Chapel: `combatStart`, then `combatTurn(u, "attack")` until it ends (TODO 3) | `outcome: "victory"` | same | ✓ |
| At Geiger Center: `combatStart`, then `combatTurn(u, "flee")` | `outcome: "fled"`, 10 HP lost | same | ✓ |
