# Product Requirements Document: OBU Campus Odyssey (Text-Adventure Game)

## 1. Document Control
- **Title**: OBU Campus Odyssey: Road to Graduation (Text-Adventure Game UI)
- **Version**: 2.8.1
- **Last Updated**: 2026-10-30
- **Author**: Lead Product Manager & Course Coordinator
- **Status**: Active — Milestone-Based Schedule
- **Target Audience**: Sophomore Undergraduate Web Development Students

### Revision History
Newest version first. If a change affects a milestone you have already started, the **What You Need to Do** column tells you what to update.

| Version | Date | What Changed | What You Need to Do |
|---|---|---|---|
| 2.8.1 | 2026-10-30 | Follow-up to 2.8.0. **Loading a save back into FastAPI is out of scope**: Node stores saves (FR-AUTH-03) and the client can read them back (FR-AUTH-04), but nothing restores a save into the live FastAPI game, so a FastAPI restart starts a new game. FR-AUTH-04, FR-INT-05 and the M8 exit criteria now say so. Removed the Node → FastAPI "Verify Session & Auth Token" arrow from the §5.9 AWS diagram too (2.8.0 removed it only from §4). §7.1 now shows the two files the Node.js service really uses: `users.json` for accounts and `sessions.json` for saves, with `inventory` as item ids. §4, §8 and FR-AUTH-03 now say Node writes the file before it answers, so a `200` save is already on disk. FR-AUTH-05 now says the two services share one trust boundary (either could sign tokens) and lists every case `tests/test_auth.py` checks; the updated test file checks every bad-token case on all 10 player routes and that a refused request changes nothing. New **FR-AWS-09** (M12) moves signing to a private key only Node holds. FR-RTE-FAST-04 explains why reading a missing session creates one. | In M7, replace your `tests/test_auth.py` with the updated copy in the course materials and run `pytest`. In M8, don't build a way to load a save into FastAPI; save to Node at checkpoints and read the save back only to show it. |
| 2.8.0 | 2026-10-30 | FastAPI now checks logins. New **FR-AUTH-05** (part of **M7**): every FastAPI route that acts on one player (every route ending in `/{username}`) requires an `Authorization: Bearer <token>` header holding a JWT from the Node.js service for that same player, and answers `401` otherwise. FastAPI checks the token itself with the same `JWT_SECRET` as Node (a shared secret in each service's `.env`); the two services still never call each other. This replaces the 1.2.0 decision that FastAPI doesn't verify JWTs. Updated §2, §4 (the old Node → FastAPI "Verify Session & Auth Token" arrow was never built and is gone), §5.1, §5.6, §7.5 (401 error), §7.6, §8, §9 and §9.1. **FR-INT-04** (M8) now also sends the token with every FastAPI player request. | In M7, add the token check to your FastAPI routes (FR-AUTH-05; `backend/node/AUTHENTICATION.md` Task 10.4 walks through it), copy `.env.example` to `.env` in both backends with the same `JWT_SECRET`, and run `tests/test_auth.py`. Your other tests keep passing because `tests/conftest.py` turns the token check off for them. After M7, the UI's server mode needs a token for player routes; you connect login in M8. Until then, test FastAPI with pytest, `curl` or the `/docs` page. |
| 2.7.0 | 2026-10-19 | Local development now uses plain **HTTP**. Both backends run on `http://localhost` (FastAPI on port 8000, Node.js on port 3000), and the frontend calls them over HTTP. Removed the local HTTPS/self-signed-certificate requirement from §2, §4, §6.1, §7.6 and §8, and the SSL items from the §10 rubric. HTTPS arrives with the AWS deployment (FR-AWS-05). **FR-INT-03** (trust the self-signed certificate) is withdrawn. **FR-INT-01** no longer lists FR-RTE-FAST-03, because the page tracks the current room from responses instead of calling it; **FR-INT-02** no longer lists FR-RTE-FAST-08 (`combatEnd`), which the page doesn't call. Both now describe the UI's server mode (the `USE_SERVER` switch in `ui/student/api.js`). | If you set up certificates, you can stop using them: run `uvicorn main:app --reload` and `npm run dev` on plain HTTP. In M5, follow `ui/student/README.md` §4. |
| 2.6.0 | 2026-10-05 | Filled in rules the reference backend and the mock UI already follow. New **FR-CMB-06** defines player attack damage (10–20 per hit, which answers the §7.6 open question) and what `use_item` does in combat: a consumable heals, the enemy's weakness item adds its `effectValue` to the attack, and any other item returns 400. FR-CMB-05 now names the defensive gear. FR-RTE-FAST-10 returns 400 if any requested item isn't in the room, and collects nothing in that case. FR-RTE-FAST-14 also works during combat, without a counterattack. In §7.5, the use message reports the HP actually restored, and the collect message says "1 item" for a single item. | If you are working on M2, make `use_item` in a combat turn follow FR-CMB-06, and make collect return 400 for an item that isn't in the room. In M5, let the use route work during combat. |
| 2.5.0 | 2026-09-30 | Defined every FastAPI response: new §7.5 covers player state, start game, collect, use, drop, start/end combat, graduate and the error format. The combat turn response (§7.4) has a new `outcome` field: `ongoing`, `victory`, `fled` or `defeat` (game over). Collect now also returns `chapelCredits`. Placed the Graduation Gown in Woodward Hall, guarded by the Pop Quiz. Made `enemies.json` the authoritative source of enemy stats (FR-NAV-01) and corrected Geiger Center's Procrastination Monster in `landmarks.json` from HP 35/attack 6 to 40/8. The scenarios are now §7.6 and check the new response fields. | Add `outcome` to your combat start and turn responses and `chapelCredits` to your collect response. Match the §7.5 formats for routes you build from now on. Pull the updated `landmarks.json`. |
| 2.4.0 | 2026-09-30 | Made route parameters consistent with REST style (new conventions in §5.6). Every FastAPI route that acts on one player now takes the username as a path parameter at the end of the URL, matching `GET /api/game/session/{username}`, instead of a `?username=` query parameter or a body field. `POST /api/game/start/{username}` no longer has a body, and `POST /api/items/collect/{username}` takes `{"itemIds": [...]}` instead of a bare list. The combat turn body's `targetItemId` is renamed `itemId`, matching the use and drop routes. Updated the route tables, §7.3/§7.4, the §7.6 scenarios and §9.1. | Change your routes to the new paths: `/api/map/move/{username}`, `/api/combat/start/{username}`, `/api/combat/turn/{username}`, `/api/combat/end/{username}`, `/api/game/start/{username}`, `/api/items/collect/{username}`, and later `/api/items/drop/{username}`, `/api/items/use/{username}` and `/api/game/graduate/{username}`. This includes the M1 move route. In `POST /api/combat/turn/{username}`, send `itemId` instead of `targetItemId`. |
| 2.3.0 | 2026-09-30 | Added **FR-INV-04**: players can't pick up items while an enemy is in the room. Defeating the enemy collects the room's items and removes the enemy; fleeing leaves it. FR-RTE-FAST-10 now returns 400 in that case. Moved the Bison Pass from the Parking Lot to Thurmond Hall, so players can get it before fighting the Enforcer it protects against. Updated `landmarks.json` with the 8-voucher placement from FR-PROG-03 and the Bison Pass move. Updated Scenarios A, D, E and H. FR-INV-04 is part of M2. | If you are working on M2, `POST /api/items/collect` must return 400 when an enemy is in the room, and a defeated enemy must be removed from the room. Pull the updated `landmarks.json`. |
| 2.2.0 | 2026-09-30 | Made graduation reachable. Before, the map had only 1 Chapel Credit Voucher but graduating needs 8. Added **FR-PROG-03**: 8 vouchers are spread across campus (table in §5.5), most guarded by enemies, and each voucher becomes 1 Chapel Credit instead of an inventory item. Added **FR-PROG-04**: each player has their own copy of the rooms, so one player can't take vouchers another player needs. **FR-CMB-04** now starts a completely new game on defeat (full HP, 0 credits, rooms restored). Updated FR-RTE-FAST-09 and 10, the §7.2/§7.3 examples, Scenarios A, D, E, F and G, and added Scenario H, a full play-through to graduation. FR-PROG-03 is part of M2; FR-PROG-04 is part of M3. | If you are working on M2, `POST /api/items/collect` must accept more than one `chapel_voucher` and turn each into a credit without adding it to the inventory, and `landmarks.json` needs the new voucher placement. In M3, keep room contents per player and reset everything on defeat. |
| 2.1.0 | 2026-09-30 | Added **FR-CMB-05**, which defines how the player loses HP in combat: when an enemy counterattacks, how much damage it deals, how defensive gear (Bison Pass, Graduation Gown) reduces that damage, and HP limits. **FR-CMB-02** now says fleeing costs the enemy's `fleeCost` (10 HP for every current enemy). Added `maxHp` to the session data model (§7.1). FR-CMB-05 is part of Milestone 2. Added three FastAPI routes that were missing from §5.6.2: `POST /api/items/drop` (FR-RTE-FAST-13), `POST /api/items/use` (FR-RTE-FAST-14) and `POST /api/game/graduate` (FR-RTE-FAST-15). Moved item use/drop (FR-INV-02, 03) from M3 to M5, and graduation (FR-PROG-02) from M3 to M6. Added §9.1, which summarizes every requirement for each milestone. Added §7.6, example play-through scenarios with requests and expected results, to help you write tests. | If you are working on M2, make sure enemy counterattacks reduce the player's HP, gear reduces the damage, fleeing always works and costs `fleeCost` HP, and HP stays between 0 and `maxHp`. M3 no longer includes item use/drop or graduation; build those routes in M5 and M6. |
| 2.0.0 | 2026-09-20 | Replaced the two-phase plan (Vanilla, then React) with 10 weekly milestones plus two AWS extension milestones (§9). Added requirements for the AI-generated static UI (FR-UI, §5.7), frontend–backend integration (FR-INT, §5.8), and AWS deployment (FR-AWS, §5.9). Section 6 now describes the Vanilla and React standards and lists the milestones each one applies to. | Use the Section 9 schedule to see which requirements are due each week. |
| 1.2.0 | 2026-09-10 | Added route-by-route requirements for both backends (§5.6, FR-RTE-NODE and FR-RTE-FAST). FastAPI now uses an in-memory session store keyed by username. It no longer verifies JWTs or reads session files, which stay with the Node.js service. | Test each backend route against its FR-RTE requirement. |
| 1.1.0 | 2026-07-07 | First published version. | — |

### Milestone Status Legend
| Symbol | Meaning |
|---|---|
| ✅ | Complete |
| 🔄 | In Progress |
| ⬜ | Not Started |

## 2. Product Vision & Executive Summary
The **OBU Campus Odyssey** is an educational, interactive text-adventure game designed as a 10-week project for sophomore web development students. Set on the historic Oklahoma Baptist University (OBU) campus in Shawnee, Oklahoma, the game tasks players with navigating campus landmarks, overcoming student-life challenges (combat), managing resources (inventory), and collecting Chapel Credits to achieve the ultimate goal: **Graduation**.

This project provides students with hands-on experience building a complete web application, delivered as a weekly sequence of milestones (see **Section 9**) rather than two broad phases:
1. The **FastAPI game engine** is built and tested first, standalone, against no frontend at all (Weeks 1–3).
2. An **AI-generated static UI** is produced as a milestone deliverable in its own right (Week 4), before any JavaScript logic is written, so students refactor a working design rather than build layout and behavior simultaneously.
3. The static UI is then wired to the live FastAPI backend (Weeks 5–6).
4. The **Node.js authentication/session service** is introduced deliberately late in the schedule (Weeks 7–8), once students already have a working, ungated gameplay loop to authenticate in front of. In Week 7 the FastAPI game routes are also put behind the same login: FastAPI checks the JWT that Node issues.
5. The vanilla frontend is refactored into a **React SPA** (Weeks 9–10).
6. Two extension milestones (post-Week 10) cover **AWS deployment**, moving the project from local HTTP/JSON-file storage to a cloud-hosted, managed-persistence architecture.

The frontend is supported by a dual-backend stack running locally over plain **HTTP** (HTTPS arrives with the AWS deployment):
- **Node.js (Express)**: Handles user registration, authentication (JWT), and saved games, stored in local JSON files (`users.json` for accounts, `sessions.json` for saves).
- **FastAPI (Python)**: Drives the core game engine, loading the graph-based campus map dynamically from a JSON configuration file, and managing active combat states.

## 3. Game Concept & OBU Theme
Students play as an OBU freshman who must navigate the campus to graduate. The world is structured as a node-based graph representing campus locations:

### Campus Map (Graph Nodes)
1. **Bison Hill (The Hub)**: The central courtyard connecting all parts of campus. Safe zone.
2. **Raley Chapel**: The primary venue for earning Chapel Credits. Events here trigger the *Procrastination Monster* or *Sermon Note-taking* challenges.
3. **Geiger Center (GC)**: The student center. Contains the cafeteria and coffee shop. Players can find "Mug of Coffee" or "GC Burger" here to restore HP.
4. **Mabee Learning Center (Library)**: A quiet study zone where players find "Study Guides" and "Research Papers".
5. **Woodward Hall (Classrooms)**: Academic building where players face "Pop Quizzes" (enemies).
6. **Thurmond Hall (Registrar's Office)**: The final destination. Players must present **8 Chapel Credits** and their **Diploma Application** here to graduate and win the game.

### Items (Inventory)
- **Chapel Credit Voucher**: Worth 1 Chapel Credit (8 needed to win). Eight vouchers are spread across campus, two of them in Raley Chapel; most are guarded by enemies (see FR-PROG-03).
- **Mug of Coffee**: Consumable item. Restores 20 HP.
- **Study Guide**: Held item. Boosts attack power against Pop Quizzes.
- **Library Card**: Key item required to access deep archives in Mabee Library.
- **Bison Pass**: Defense item, found in Thurmond Hall. Protects against the Parking Ticket Enforcer.
- **Graduation Gown**: Legendary armor item, found in Woodward Hall. Reduces damage from all campus enemies.

### Enemies (Combat)
- **Procrastination Monster**: Found near Raley Chapel or GC. Drains HP (motivation).
- **Pop Quiz**: Found in Woodward Hall. Deals psychic damage. Weak against "Study Guide".
- **Parking Ticket Enforcer**: Found in campus parking lots. Drains wallet/HP. Weak against "Bison Pass".

## 4. System Architecture
The application splits concerns across a frontend and two local backend services, with all API traffic over local HTTP during development (HTTPS arrives with the AWS deployment, FR-AWS-05).

```mermaid
graph TD
    A[Client UI: Vanilla/React] -->|"HTTP: Auth & Session Requests (Bearer JWT)"| B[Node.js Backend]
    A -->|"HTTP: Game State & Combat Actions (Bearer JWT)"| C[FastAPI Game Engine]
    B -.-|"same JWT_SECRET in each .env (no network calls)"| C
    B -->|Read/Write JSON| D[("users.json + sessions.json")]
    C -->|Load Map Nodes| E[(landmarks.json)]
```

The client is the only thing that talks to both services. Node signs each JWT with `JWT_SECRET`; FastAPI checks it with the same secret (FR-AUTH-05), so FastAPI never has to ask Node whether a token is valid. The dotted line is a shared setting, not a connection.

### Backend Components
1. **Node.js Service (Port 3000)**:
   - Built using Express.js.
   - Served over plain HTTP at `http://localhost:3000`.
   - Responsible for User Registration (`/api/auth/register`) and Login (`/api/auth/login`).
   - Generates and verifies JSON Web Tokens (JWT) for secure authentication.
   - Stores accounts in `users.json` and saved games in `sessions.json` (§7.1). It reads the file at the start of each request and writes the whole file before it answers, so a successful save is already on disk.
   - Scheduled deliberately late in the project (Milestone 7–8, see **Section 9**) so the gameplay loop already works before authentication is layered on top of it.
2. **FastAPI Service (Port 8000)**:
   - Built using Python and FastAPI.
   - Served over plain HTTP at `http://localhost:8000`.
   - Exposes REST endpoints for map navigation (`/api/map/...`), inventory actions (`/api/items/...`), and combat (`/api/combat/...`).
   - **Dynamic World Layout**: Loads the graph-based map nodes, adjacencies, item spawns, and enemy data dynamically from a `landmarks.json` configuration file at startup.
   - Resolves all game logic against an in-memory session store keyed by username. It does not read or write `users.json`/`sessions.json` (those remain owned by the Node.js service).
   - From M7, checks the JWT on every route that acts on one player, using the same `JWT_SECRET` as Node (FR-AUTH-05).

## 5. Functional Requirements

### 5.1. Authentication & Session Management (Node.js and FastAPI)
- **FR-AUTH-01 (Register)**: Users must be able to register with a username, password, and email. Data is saved in a local JSON structure.
- **FR-AUTH-02 (Login)**: Users must be able to log in and receive a JWT.
- **FR-AUTH-03 (Session Persistence)**: The system must allow users to save their current game progress (player HP, current room node, inventory contents, chapel credit count) to the Node.js service, which writes it to `sessions.json` (§7.1) before answering. A `200` response means the save is on disk.
- **FR-AUTH-04 (Read Save)**: Upon login, the client must be able to fetch the user's latest saved state from Node (FR-RTE-NODE-05), for example to show it to the player. **Loading a save back into the live FastAPI game is out of scope**: play continues from the player's current FastAPI session (FR-RTE-FAST-04), and if the FastAPI server has restarted, the player starts a new game.
- **FR-AUTH-05 (FastAPI Checks the Token)**: Every FastAPI route that acts on one player (every route ending in `/{username}`) must require an `Authorization: Bearer <token>` header holding a JWT issued by the Node.js service. FastAPI verifies the token itself with the same `JWT_SECRET` (HS256), without calling Node, and answers `401` with `{"detail": "Valid authentication token required"}` when the header is missing or doesn't start with `Bearer `, the signature doesn't match, the token has expired, or the token's `username` isn't the `{username}` in the path. A refused request changes nothing. Routes without `{username}` (FR-RTE-FAST-01, 02, 03, 11, 12) stay public. `JWT_SECRET` comes from a `.env` file that is never committed. Because both services hold the same HS256 secret, they are **one trust boundary**: either one (or anyone who has the secret) could sign tokens the other accepts, so FastAPI can't prove a token came from Node, and the secret must be protected in both places. Moving signing to a private key that only Node holds is FR-AWS-09 (M12). **Acceptance:** the provided `tests/test_auth.py` must pass. For all 10 player routes it checks each of these cases: no header, no `Bearer ` prefix, a garbled token, a token signed with another secret, a token whose payload was changed, an expired token, and another player's genuine token. Each must get `401` with the detail above and leave every player's state unchanged. It also checks that a valid token for the player is accepted on every player route, and that the five public routes need no token.

### 5.2. World Navigation (FastAPI)
- **FR-NAV-01 (Landmarks Loading)**: At startup, the FastAPI engine must parse `landmarks.json` to configure the game map graph dynamically. `enemies.json` is the authoritative source of enemy stats: the `hp` and `attack` in a landmark's `spawns.enemy` must match that enemy's entry in `enemies.json`, and combat uses the `enemies.json` values.
- **FR-NAV-02 (Room Fetch)**: The client must retrieve details of the current room (title, description, image URL, available adjacent rooms, present items, or active enemies) dynamically loaded from the map definition.
- **FR-NAV-03 (Movement Validation)**: The FastAPI engine must validate that a player can only move to adjacent rooms defined in the map graph configuration.
- **FR-NAV-04 (Visual Feedback)**: The UI must display the available directions/rooms dynamically.

### 5.3. Inventory Management (FastAPI)
- **FR-INV-01 (Pickup)**: Players can pick up items from their current room. The backend must add the item to the player's inventory and remove it from the room state.
- **FR-INV-02 (Use)**: Players can use items (e.g., drinking coffee to restore HP). Using items modifies player attributes and removes consumable items from inventory.
- **FR-INV-03 (Drop)**: Players can drop items back into the current room.
- **FR-INV-04 (Guarded Items)**: Players can't pick up items from a room while an enemy is in it; `POST /api/items/collect/{username}` returns 400. Defeating the enemy collects the room's items automatically (FR-RTE-FAST-07) and removes the enemy from the player's copy of the room until the player's next new game. Fleeing leaves the enemy in the room.

### 5.4. Combat System (FastAPI)
- **FR-CMB-01 (Encounter Trigger)**: Entering certain rooms may trigger a turn-based combat encounter with a specific campus enemy.
- **FR-CMB-02 (Turn-based Actions)**: During combat, players can "Study/Attack", "Use Item" (from inventory), or "Flee" (retreat to the previous room, costing the enemy's `fleeCost` in HP; 10 for every enemy in `enemies.json`).
- **FR-CMB-03 (State Locking)**: Navigation must be locked while in an active combat encounter until the enemy is defeated or the player flees.
- **FR-CMB-04 (Defeat Condition)**: If player HP drops to 0, the game is over and the player starts a new game: location resets to Bison Hill, HP to `maxHp`, Chapel Credits to 0, the inventory is cleared, and the player's rooms are restored to their starting contents (FR-PROG-04).
- **FR-CMB-05 (Enemy Counterattack & Player HP)**: After each player "attack" or "use_item" action, if the enemy is still alive it counterattacks. Damage taken = max(1, enemy `attack` − total `effectValue` of defensive gear in the player's inventory), where the Bison Pass counts only against the Parking Ticket Enforcer. Fleeing always works, costs the enemy's `fleeCost` HP, and the enemy doesn't counterattack. HP is limited to the range 0 to `maxHp` (100). The defensive gear is the Bison Pass (only against the Parking Ticket Enforcer) and the Graduation Gown (against every enemy). The Study Guide is not defensive gear.
- **FR-CMB-06 (Player Attack & Item Use in Combat)**: An "attack" deals a random 10–20 damage. A "use_item" action depends on the item: a consumable restores its `effectValue` HP (up to `maxHp`), is removed from the inventory and deals no damage; the enemy's weakness item (the enemy's `weakness` in `enemies.json`, e.g. the Study Guide against the Pop Quiz) attacks for 10–20 plus the item's `effectValue` and stays in the inventory; any other item returns 400 and the turn doesn't happen. After either kind of `use_item`, a surviving enemy counterattacks (FR-CMB-05).

### 5.5. Game Progression & Goal Tracking (FastAPI)
- **FR-PROG-01 (Chapel Tracker)**: The system must track the player's chapel credit count (0 to 8).
- **FR-PROG-02 (Win Condition)**: Graduation is achieved when the player reaches the Registrar's Office with 8 Chapel Credits, and triggers the "Graduate" action.
- **FR-PROG-03 (Chapel Credit Vouchers)**: The map must contain exactly 8 Chapel Credit Vouchers, so that graduation is reachable. A room's `spawns.items` list may include `chapel_voucher` more than once; each entry is one voucher. Collecting a voucher (by pickup or as a combat reward) adds 1 Chapel Credit and removes that voucher from the room; vouchers are not kept in the inventory. Starting placement:

  | Room | Vouchers | Guarded by |
  |---|---|---|
  | Bison Hill | 0 | — |
  | Raley Chapel | 2 | Procrastination Monster |
  | Geiger Center | 1 | Procrastination Monster |
  | Mabee Learning Center | 1 | — |
  | Woodward Hall | 2 | Pop Quiz |
  | Campus Parking Lot | 2 | Parking Ticket Enforcer |
  | Thurmond Hall | 0 | — |

- **FR-PROG-04 (Per-Player World State)**: Each player has their own copy of every room's items and enemies, created from `landmarks.json` when the player starts a game (FR-RTE-FAST-09) or loses (FR-CMB-04). One player's pickups, drops and fights never change another player's rooms. The map routes `GET /api/map/landmarks` and `GET /api/map/landmark/{landmark_id}` return the starting map from `landmarks.json`; a player's current room contents come from `POST /api/map/move/{username}`.

### 5.6. Service Route Requirements
Every route exposed by the two backend services must satisfy a discrete, testable requirement. These requirements are traceable to the automated test suites for each service.

**Parameter conventions (both services):** Routes follow REST style.
- **Path parameters** identify the resource: the player (`{username}` in FastAPI, `:username` in Express), a landmark (`{landmark_id}`) or a token (`:token`). Every FastAPI route that reads or changes one player's game ends in `/{username}`.
- **JSON object bodies** carry the data for an action, such as `{"destinationNode": "raley_chapel"}` or `{"itemIds": ["study_guide"]}`. Bodies are always JSON objects, never bare lists or strings.
- **No query parameters.** GET requests have no body.
- **Tokens go in a header.** A JWT is always sent as `Authorization: Bearer <token>`, never in a body. (The one exception is Node's test route `GET /api/auth/verify/:token`.) From M7, every FastAPI route that ends in `/{username}` requires it (FR-AUTH-05).

#### 5.6.1. Node.js Service Routes
| Route | Method | Requirement ID | Requirement |
|---|---|---|---|
| `/` | GET | FR-RTE-NODE-01 | The root endpoint must return service status and a directory of available auth/session endpoints. |
| `/api/auth/register` | POST | FR-RTE-NODE-02 | Must create a new user record (hashed password) from `username`, `password`, and `email`, rejecting requests with missing fields (400) or a duplicate username (409). |
| `/api/auth/login` | POST | FR-RTE-NODE-03 | Must validate credentials against stored user records and return a signed JWT on success, or a 401 error on invalid credentials or missing fields. |
| `/api/auth/verify/:token` | GET | FR-RTE-NODE-04 | Must verify a JWT's signature and expiry, returning the decoded username on success or a 401 error (with an expired-token distinction) on failure. |
| `/api/sessions/:username` | GET | FR-RTE-NODE-05 | Must return the requesting user's saved `gameState` (or default starting state) when presented with a valid JWT matching `:username`, and a 401 error otherwise. |
| `/api/sessions/:username` | POST | FR-RTE-NODE-06 | Must persist a full `gameState` object for `:username` to session storage when authorized, rejecting requests missing `gameState` (400) or lacking a valid token (401). |
| `/api/sessions/:username` | PUT | FR-RTE-NODE-07 | Must merge a partial `gameState` update into the user's existing session when authorized, rejecting unauthorized requests (401). |

#### 5.6.2. FastAPI Service Routes
From M7, every route below whose path ends in `/{username}` also requires a valid JWT for that player and answers `401` without one (FR-AUTH-05).

| Route | Method | Requirement ID | Requirement |
|---|---|---|---|
| `/` | GET | FR-RTE-FAST-01 | The root endpoint must return a status message confirming the game engine is running. |
| `/api/map/landmarks` | GET | FR-RTE-FAST-02 | Must return the full list of landmarks loaded from `landmarks.json`, including id, name, description, image URL, adjacent nodes, and spawns. |
| `/api/map/landmark/{landmark_id}` | GET | FR-RTE-FAST-03 | Must return the requested landmark's details, or a 404 error if `landmark_id` does not exist in the map data. |
| `/api/game/session/{username}` | GET | FR-RTE-FAST-04 | Must return the player's current inventory (with full item details), HP, max HP, chapel credits, and current location, creating a default session if one does not yet exist.  This create-on-read is deliberate: after a page reload or a FastAPI restart, the page can read the player's state without first knowing whether a game was started, and the player starts at Bison Hill as if they had pressed Start. It never changes an existing session, and since FR-AUTH-05 only the player can trigger it for their own username. |
| `/api/map/move/{username}` | POST | FR-RTE-FAST-05 | Must validate that `destinationNode` is adjacent to the player's current location, update the player's location on success, and return the destination's room details, items, and active enemy; must return 404 for an unknown destination and 400 for a non-adjacent destination. |
| `/api/combat/start/{username}` | POST | FR-RTE-FAST-06 | Must start a combat session against the enemy at the player's current location, returning 400 if combat is already active or no enemy is present. |
| `/api/combat/turn/{username}` | POST | FR-RTE-FAST-07 | Must process one combat action (`attack`, `use_item`, or `flee`) against the active combat, applying item-collection/chapel-credit rewards on victory, and return 400 for an invalid action, a missing/unowned item, an item with no effect in this fight (FR-CMB-06), or no active combat. |
| `/api/combat/end/{username}` | POST | FR-RTE-FAST-08 | Must terminate the player's active combat session, returning a 400 error if no combat is active. |
| `/api/game/start/{username}` | POST | FR-RTE-FAST-09 | Must initialize a new player session at Bison Hill for `{username}`, including a fresh copy of the room contents (FR-PROG-04), and return a welcome message plus the starting location's details. |
| `/api/items/collect/{username}` | POST | FR-RTE-FAST-10 | Must add each item id in the `itemIds` body field to the player's inventory and remove it from the room. An item the player already holds is skipped and stays in the room. Each `chapel_voucher` adds 1 Chapel Credit instead of going into the inventory, so a body of `{"itemIds": ["chapel_voucher", "chapel_voucher"]}` adds 2 credits (FR-PROG-03). Returns 400 if an enemy is in the room (FR-INV-04), or if any requested item isn't in the room (each `chapel_voucher` entry needs its own voucher in the room); nothing is collected in either case. |
| `/api/items` | GET | FR-RTE-FAST-11 | Must return the full catalog of items loaded from `items.json`. |
| `/api/enemies` | GET | FR-RTE-FAST-12 | Must return the full catalog of enemies loaded from `enemies.json`. |
| `/api/items/drop/{username}` | POST | FR-RTE-FAST-13 | Must remove the body's `itemId` from the player's inventory and add it to the current room's items. Returns 400 if the player doesn't have the item or is in combat. |
| `/api/items/use/{username}` | POST | FR-RTE-FAST-14 | Must apply the effect of the body's `itemId` (for example, a consumable restores `effectValue` HP, up to `maxHp`) and remove consumables from the inventory. Only consumables can be used. This route also works during combat; it isn't a combat turn, so the enemy doesn't counterattack. Returns 400 if the player doesn't have the item or the item can't be used. |
| `/api/game/graduate/{username}` | POST | FR-RTE-FAST-15 | Must end the game with a win when the player is at the Registrar's Office (Thurmond Hall) with 8 Chapel Credits and the Diploma Application. Returns 400 otherwise. |

### 5.7. Static UI Scaffold Requirements (AI-Generated)
Before any JavaScript is written, an AI assistant generates a fully static scaffold of the vanilla UI so that later weeks are a wiring/refactoring exercise against a known-good design rather than a simultaneous design-and-build effort.
| Requirement ID | Requirement |
|---|---|
| FR-UI-01 | An AI-generated static HTML/CSS scaffold must implement the full page layout (`<header>`, `<main>`, `<nav>`, `<aside>`, `<footer>`), using CSS Grid for the page structure and Flexbox for component groups (inventory grid, navigation list), populated entirely with representative mock data and no JavaScript logic. |
| FR-UI-02 | The static scaffold must use CSS variables for its color palette and support a dark-mode theme, satisfying the accessibility non-functionals (keyboard focus order, visible focus rings, WCAG AA 4.5:1 contrast) before any dynamic behavior is added. |
| FR-UI-03 | The scaffold must include static templates for the combat console, the win/"Graduate" screen, and the game-over screen, to be driven by live FastAPI state in a later milestone. |

### 5.8. Frontend–Backend Integration Requirements
| Requirement ID | Requirement |
|---|---|
| FR-INT-01 | In server mode, the vanilla UI must get its map and session data from live `fetch()` calls (`async/await`) to FastAPI's map/session endpoints (FR-RTE-FAST-02, 04, 05) over HTTP instead of the in-browser mock, updating the DOM without a page reload. |
| FR-INT-02 | In server mode, inventory and combat UI controls must be wired to FastAPI's item/combat endpoints (FR-RTE-FAST-06, 07, 10, 11, 12, 13, 14), reflecting live HP, inventory, and chapel-credit state in the DOM. |
| FR-INT-03 | ~~The vanilla frontend must trust FastAPI's self-signed SSL certificate.~~ Withdrawn in 2.7.0: local development uses plain HTTP. |
| FR-INT-04 | The registration/login UI must be wired to Node's auth endpoints (FR-RTE-NODE-02, 03), storing the returned JWT in `localStorage`/`sessionStorage` and attaching it as `Authorization: Bearer <token>` to subsequent Node session requests and to every FastAPI player request (FR-AUTH-05). A `401` from either service sends the player back to the login screen. |
| FR-INT-05 | On login, the client must continue the player's live FastAPI session (FR-RTE-FAST-04) and may fetch the latest saved `gameState` from Node (FR-RTE-NODE-05) to show it; loading that save into FastAPI is out of scope (FR-AUTH-04). The client must also periodically persist live FastAPI gameplay state back to Node (FR-RTE-NODE-06, 07) so progress survives a reload. |

### 5.9. AWS Integration Requirements (Extension)
Once the local, two-backend architecture is complete and graded, the project extends into deploying that same architecture to AWS.
```mermaid
graph TD
    A[React Build] -->|S3 + CloudFront| B((Internet))
    B --> C[FastAPI on ECS/Fargate]
    B --> D[Node.js on ECS/Fargate]
    D -.-|"same JWT signing setup (FR-AUTH-05, FR-AWS-09)"| C
    D -->|Read/Write| E[(DynamoDB: users/sessions)]
    C -->|Read| F[(DynamoDB or bundled config: landmarks/items/enemies)]
```
| Requirement ID | Requirement |
|---|---|
| FR-AWS-01 | FastAPI and Node services must each be packaged as a Docker image suitable for cloud deployment. |
| FR-AWS-02 | Containerized backends must be deployed to an AWS compute service (e.g., ECS/Fargate or Elastic Beanstalk), replacing local HTTP hosting. |
| FR-AWS-03 | The production React build (Milestone 10) must be hosted via S3 + CloudFront (or AWS Amplify Hosting). |
| FR-AWS-04 | Local `users.json`/`sessions.json` file storage must be replaced with a managed AWS data store (DynamoDB or RDS) for user and session records. |
| FR-AWS-05 | The deployed services must be served over HTTPS using AWS Certificate Manager (ACM)-issued TLS certificates behind a custom Route 53 domain. |
| FR-AWS-06 | Each service must run under an IAM role scoped to only the AWS resources it needs (e.g., the Node service's role permits its data store but not unrelated resources). |
| FR-AWS-07 | CloudWatch logs and alarms must be configured for API error rates and latency, extending the <150ms non-functional target (Section 8) from local to cloud. |
| FR-AWS-08 | A CI/CD pipeline (e.g., GitHub Actions) must automatically build, test, and deploy both services and the frontend on merge to `main`. |
| FR-AWS-09 | The Node.js service must sign JWTs with a private key (RS256) kept in AWS Secrets Manager, and FastAPI must verify them with the matching public key, so only Node can create tokens. Replaces the shared HS256 `JWT_SECRET` of FR-AUTH-05. |

## 6. Frontend Pedagogical Standards

### 6.1. Vanilla HTML, CSS, and JavaScript Standard
Applies to Milestones 4–6 (Section 9). The objective is to master basic web standards and browser APIs without framework assistance.
- **UI Architecture**: Single HTML page with structured semantic elements (`<header>`, `<main>`, `<section>`, `<nav>`, `<aside>`, `<footer>`).
- **Styling**: Vanilla CSS. Must use **CSS Grid** for the overall layout and **Flexbox** for individual components (e.g., inventory item grids, navigation lists). Use CSS variables for color palettes and a dark-mode theme.
- **DOM Manipulation**: JavaScript must register event listeners to handle user inputs (clicks, keypresses) and update the DOM dynamically without reloading the page.
- **API Communication**: Must use the native browser `fetch` API with `async/await` to talk to the backends over **HTTP** (`http://localhost:8000` and `http://localhost:3000`).
- **State Management**: Session variables must be kept in memory or stored in `localStorage`/`sessionStorage` to persist JWT tokens.

### 6.2. React Refactoring Standard
Applies to Milestones 9–10 (Section 9). The objective is to learn state management, component structure, and code reuse.
- **Component Hierarchy**: Refactor the vanilla app into a modular React structure (e.g., `<GameDashboard>`, `<MapPanel>`, `<InventoryList>`, `<CombatConsole>`, `<AuthForm>`).
- **State & Hooks**:
  - Leverage `useState` for component-level UI state (e.g., toggling inventory panels).
  - Use `useEffect` for syncing API data (e.g., fetching room details on navigation change).
  - Create a custom hook `useGameAction` to handle backend requests for movement, item use, and combat.
- **Global Context**: Utilize the React Context API (`GameContext`) to distribute the user profile, authentication token, and current game state down the component tree, eliminating "prop drilling".
- **Styling**: Maintain vanilla CSS styling but refactor it into CSS Modules or utility-class patterns to avoid global scope pollution.

## 7. Data Models & API Specifications

### 7.1. Node.js Data Files (`users.json` and `sessions.json`)
The Node.js service keeps two files in its `data/` folder. Neither is committed to Git.

**`users.json`**: one account per username. `password` is a bcrypt hash, never the plain password (FR-AUTH-01).
```json
{
  "users": {
    "alice": {
      "username": "alice",
      "email": "alice@okbu.edu",
      "password": "$2b$10$...",
      "createdAt": "2026-10-30T14:00:00.000Z",
      "lastLogin": "2026-10-30T14:05:00.000Z"
    }
  }
}
```

**`sessions.json`**: one saved game per username (FR-AUTH-03).
```json
{
  "sessions": {
    "alice": {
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

Node stores `gameState` exactly as the client sends it, so the client decides its shape. Use the shape above: FastAPI's `currentLocation` saved as `currentRoom`, and `inventory` as **item ids**, not full item objects. A save doesn't include the player's per-player room contents (FR-PROG-04), because saves are never loaded back into FastAPI (FR-AUTH-04).

### 7.2. Campus Landmark Definition (`landmarks.json`)
```json
[
  {
    "id": "bison_hill",
    "name": "Bison Hill (The Hub)",
    "description": "The green center of campus, surrounded by OBU's historic columns.",
    "adjacentNodes": ["raley_chapel", "geiger_center", "mabee_library"],
    "spawns": {
      "items": [],
      "enemy": null
    }
  },
  {
    "id": "raley_chapel",
    "name": "Raley Chapel",
    "description": "The tall spire of Raley Chapel dominates the skyline. Inside, students assemble.",
    "adjacentNodes": ["bison_hill"],
    "spawns": {
      "items": ["chapel_voucher", "chapel_voucher"],
      "enemy": {
        "enemyId": "procrastination_monster",
        "name": "Procrastination Monster",
        "hp": 40,
        "attack": 8
      }
    }
  }
]
```

### 7.3. FastAPI Endpoint: Move Room (`POST /api/map/move/{username}`)
- **Request**:
```json
{
  "destinationNode": "raley_chapel"
}
```
- **Response**:
```json
{
  "roomName": "Raley Chapel",
  "description": "The tall spire of Raley Chapel dominates the skyline. Inside, students assemble.",
  "imageUrl": "/assets/raley.jpg",
  "adjacentRooms": ["bison_hill"],
  "items": ["chapel_voucher", "chapel_voucher"],
  "activeEnemy": {
    "enemyId": "procrastination_monster",
    "name": "Procrastination Monster",
    "hp": 40,
    "attack": 8
  }
}
```

### 7.4. FastAPI Endpoint: Combat Turn (`POST /api/combat/turn/{username}`)
- **Request**:
```json
{
  "action": "attack | use_item | flee",
  "itemId": "string"
}
```
- **Response**:
```json
{
  "combatActive": true,
  "playerDamageDealt": 15,
  "enemyDamageDealt": 8,
  "playerHp": 92,
  "enemyHp": 32,
  "outcome": "ongoing",
  "log": "You studied hard! You dealt 15 damage to Procrastination Monster. The monster distracts you with notifications, dealing 8 motivation damage."
}
```

- **`outcome`** is one of:
  - `"ongoing"`: the fight continues (`combatActive` is `true`).
  - `"victory"`: the enemy was defeated. `enemyHp` is 0, `enemyDamageDealt` is 0, and the room's items were collected (FR-INV-04).
  - `"fled"`: the player fled. `enemyDamageDealt` is 0 and `playerHp` reflects the `fleeCost`.
  - `"defeat"`: the player's HP reached 0. `playerHp` is 0, and a new game has already started (FR-CMB-04), so the next `GET /api/game/session/{username}` shows the reset state.
- `combatActive` is `false` for every outcome except `"ongoing"`.

### 7.5. Other FastAPI Responses
These are the success (`200`) responses for the remaining FastAPI routes. The catalog and landmark routes return the JSON file contents as they are.

**Errors.** Every `400` and `404` response uses FastAPI's standard error body:
```json
{ "detail": "Cannot move directly from bison_hill to thurmond_hall" }
```

From M7, a player route called without a valid token for that player answers `401` (FR-AUTH-05):
```json
{ "detail": "Valid authentication token required" }
```

**Player state**: `GET /api/game/session/{username}`. `inventory` contains the full item entries from `items.json`.
```json
{
  "inventory": [
    { "itemId": "study_guide", "name": "Study Guide", "type": "gear", "description": "A comprehensive study guide. Boosts attack power against Pop Quizzes by 10.", "effectValue": 10 }
  ],
  "hp": 92,
  "maxHp": 100,
  "chapelCredits": 3,
  "currentLocation": "raley_chapel"
}
```

**Start game**: `POST /api/game/start/{username}`. `location.landmark` is the Bison Hill entry from `landmarks.json`.
```json
{
  "message": "Welcome to OBU Campus Adventure, alice!",
  "location": {
    "landmark": { "id": "bison_hill", "name": "Bison Hill (The Hub)", "...": "..." },
    "items": [],
    "activeEnemy": null
  }
}
```

**Collect items**: `POST /api/items/collect/{username}`. `inventoryCount` and `chapelCredits` are the totals after collecting. The message counts the items collected, including vouchers, and says "1 item" for a single item.
```json
{ "message": "Collected 2 items", "inventoryCount": 1, "chapelCredits": 1 }
```

**Use item**: `POST /api/items/use/{username}`. `hp` is after the item's effect. "HP +N" is the HP actually restored, so using a Mug of Coffee at 95 HP says "HP +5".
```json
{ "message": "You used Mug of Coffee. HP +20.", "hp": 100, "inventoryCount": 1 }
```

**Drop item**: `POST /api/items/drop/{username}`. `roomItems` is the current room's items after the drop.
```json
{ "message": "You dropped GC Burger.", "inventoryCount": 0, "roomItems": ["gc_burger"] }
```

**Start combat**: `POST /api/combat/start/{username}`. Same fields as a combat turn (§7.4), before anyone has attacked.
```json
{
  "combatActive": true,
  "playerDamageDealt": 0,
  "enemyDamageDealt": 0,
  "playerHp": 100,
  "enemyHp": 40,
  "outcome": "ongoing",
  "log": "Combat started with Procrastination Monster!"
}
```

**End combat**: `POST /api/combat/end/{username}`.
```json
{ "message": "Combat ended." }
```

**Graduate**: `POST /api/game/graduate/{username}`.
```json
{ "message": "Congratulations, alice! You graduated from OBU!", "graduated": true }
```

**Game over** has no route of its own. It is the `"defeat"` outcome of a combat turn (§7.4).

### 7.6. Example Play-Through Scenarios (FastAPI)
These scenarios are step-by-step play-throughs of the FastAPI game engine. They aren't formal tests. Use them as a starting point for writing your own pytest tests, or run them by hand with `curl`, Postman or the `/docs` page.

**Before you run a scenario:**
- **Base URL:** `http://localhost:8000`. The request column leaves it off.
- **Player:** every scenario uses the username `alice`, which goes in the URL path (`.../alice`) as §5.6 describes.
- **Token (from M7):** every request whose path ends in `/alice` also needs `Authorization: Bearer <token>` with a JWT for `alice` (FR-AUTH-05). By hand, register and log in as `alice` with the Node.js service and send that token. In pytest, the scenario tests run with the token check turned off (`tests/conftest.py`); `tests/test_auth.py` checks the tokens.
- **Fresh game:** each scenario begins with `POST /api/game/start/{username}`, which gives the player a fresh copy of every room (FR-PROG-04), so scenarios don't affect each other.
- **Room contents:** `GET /api/map/landmark/...` returns the starting map, not the player's copy. To check what's in a room now, move into it and read `items` from the move response.
- **Expected results:** the Expected column lists the status code and the fields to check, not the full response. Response formats are in §7.3–§7.5.
- **Player attack damage** is random, 10–20 per hit (FR-CMB-06). Steps that depend on it say so. In pytest, replace `random.randint` with a fixed value (for example, with `monkeypatch`) when a test needs exact numbers. Enemy damage (FR-CMB-05) and flee cost (FR-CMB-02) are fixed, so those numbers are exact.
- **Milestone:** each scenario lists the earliest milestone in which all of its steps should pass.

#### Scenario A: Explore, pick up items and win a fight (M3)
| # | Request | Expected |
|---|---|---|
| 1 | `POST /api/game/start/alice` | `200`. `message` is `"Welcome to OBU Campus Adventure, alice!"`. `location.landmark.id` is `"bison_hill"`. `location.activeEnemy` is `null`. |
| 2 | `GET /api/game/session/alice` | `200`. `hp` 100, `maxHp` 100, `chapelCredits` 0, `currentLocation` `"bison_hill"`, `inventory` `[]`. |
| 3 | `POST /api/map/move/alice`<br>Body: `{"destinationNode": "mabee_library"}` | `200`. `roomName` `"Mabee Learning Center"`. `adjacentRooms` `["bison_hill", "thurmond_hall"]`. `items` `["study_guide", "library_card", "chapel_voucher"]`. `activeEnemy` `null`. |
| 4 | `POST /api/items/collect/alice`<br>Body: `{"itemIds": ["study_guide", "chapel_voucher"]}` | `200`. `inventoryCount` 1, `chapelCredits` 1. The voucher became a Chapel Credit instead of an inventory item (FR-PROG-03). |
| 5 | `POST /api/map/move/alice`<br>Body: `{"destinationNode": "bison_hill"}` | `200`. `roomName` `"Bison Hill (The Hub)"`. `activeEnemy` `null`. |
| 6 | `POST /api/map/move/alice`<br>Body: `{"destinationNode": "mabee_library"}` | `200`. `items` `["library_card"]`. What the player picked up is gone from the room (FR-INV-01). |
| 7 | `POST /api/map/move/alice`<br>Body: `{"destinationNode": "bison_hill"}` | `200`. |
| 8 | `POST /api/map/move/alice`<br>Body: `{"destinationNode": "raley_chapel"}` | `200`. `items` `["chapel_voucher", "chapel_voucher"]`. `activeEnemy.enemyId` `"procrastination_monster"`, `activeEnemy.hp` 40, `activeEnemy.attack` 8. |
| 9 | `POST /api/combat/start/alice` | `200`. `combatActive` `true`. `playerHp` 100. `enemyHp` 40. |
| 10 | `POST /api/combat/turn/alice`<br>Body: `{"action": "attack"}` | `200`. `combatActive` `true` and `outcome` `"ongoing"` (one hit can't do 40 damage). `enemyDamageDealt` 8. `playerHp` 92. `enemyHp` is 40 minus `playerDamageDealt`. |
| 11 | Repeat step 10 until `combatActive` is `false`. | Every turn the enemy survives: `enemyDamageDealt` 8 and `playerHp` drops by 8. On the winning turn: `combatActive` `false`, `outcome` `"victory"`, `enemyHp` 0, `enemyDamageDealt` 0 (a defeated enemy doesn't counterattack). |
| 12 | `GET /api/game/session/alice` | `200`. `chapelCredits` 3: one from Mabee, two collected from Raley Chapel on victory (FR-RTE-FAST-07). `inventory` contains only `study_guide`. `hp` is 100 minus 8 × (number of turns − 1). `currentLocation` `"raley_chapel"`. |
| 13 | Move to `bison_hill`, then back to `raley_chapel` | The second move returns `items` `[]` and `activeEnemy` `null`. The defeated enemy is gone (FR-INV-04). |

#### Scenario B: Invalid moves (M1)
| # | Request | Expected |
|---|---|---|
| 1 | `POST /api/game/start/alice` | `200`. The player is at `bison_hill`. |
| 2 | `POST /api/map/move/alice`<br>Body: `{"destinationNode": "thurmond_hall"}` | `400`. Thurmond Hall isn't adjacent to Bison Hill. |
| 3 | `POST /api/map/move/alice`<br>Body: `{"destinationNode": "student_union"}` | `404`. No such landmark. |
| 4 | `GET /api/map/landmark/student_union` | `404`. |
| 5 | `POST /api/map/move/alice`<br>Body: `{"destinationNode": "mabee_library"}` | `200`. This move is only valid from Bison Hill, so it shows the failed moves in steps 2–3 didn't change the player's location. |

#### Scenario C: Combat lock, fleeing and ending combat (M3)
| # | Request | Expected |
|---|---|---|
| 1 | `POST /api/game/start/alice` | `200`. |
| 2 | `POST /api/map/move/alice`<br>Body: `{"destinationNode": "raley_chapel"}` | `200`. `activeEnemy.enemyId` `"procrastination_monster"`. |
| 3 | `POST /api/combat/start/alice` | `200`. `combatActive` `true`. `enemyHp` 40. |
| 4 | `POST /api/combat/turn/alice`<br>Body: `{"action": "attack"}` | `200`. `combatActive` `true`. `playerHp` 92. |
| 5 | `POST /api/combat/start/alice` | `400`. Already in combat. |
| 6 | `POST /api/map/move/alice`<br>Body: `{"destinationNode": "bison_hill"}` | `400`. The player can't leave during combat (FR-CMB-03). |
| 7 | `POST /api/combat/turn/alice`<br>Body: `{"action": "dance"}` | `400`. Invalid action. |
| 8 | `POST /api/combat/turn/alice`<br>Body: `{"action": "use_item", "itemId": "study_guide"}` | `400`. The player doesn't have that item. |
| 9 | `POST /api/combat/turn/alice`<br>Body: `{"action": "flee"}` | `200`. `combatActive` `false`. `outcome` `"fled"`. `enemyDamageDealt` 0. `playerHp` 82 (92 minus the `fleeCost` of 10). |
| 10 | `GET /api/game/session/alice` | `200`. `currentLocation` `"bison_hill"` (the previous room). `hp` 82. |
| 11 | `POST /api/combat/turn/alice`<br>Body: `{"action": "attack"}` | `400`. No active combat. |
| 12 | `POST /api/map/move/alice`<br>Body: `{"destinationNode": "raley_chapel"}`, then `POST /api/combat/start/alice` | Both `200`. |
| 13 | `POST /api/combat/end/alice` | `200`. |
| 14 | `POST /api/combat/end/alice` | `400`. No active combat. |

#### Scenario D: Guarded items and defensive gear (M2)
| # | Request | Expected |
|---|---|---|
| 1 | `POST /api/game/start/alice` | `200`. |
| 2 | `POST /api/map/move/alice`<br>Body: `{"destinationNode": "mabee_library"}` | `200`. |
| 3 | `POST /api/map/move/alice`<br>Body: `{"destinationNode": "thurmond_hall"}` | `200`. `items` `["diploma_application", "bison_pass"]`. `activeEnemy` `null`. |
| 4 | `POST /api/map/move/alice`<br>Body: `{"destinationNode": "parking_lot"}` | `200`. `items` `["chapel_voucher", "chapel_voucher"]`. `activeEnemy.enemyId` `"parking_ticket_enforcer"`, `hp` 45, `attack` 10. |
| 5 | `POST /api/items/collect/alice`<br>Body: `{"itemIds": ["chapel_voucher"]}` | `400`. The Enforcer is guarding the room (FR-INV-04). |
| 6 | `POST /api/combat/start/alice` | `200`. `enemyHp` 45. |
| 7 | `POST /api/combat/turn/alice`<br>Body: `{"action": "attack"}` | `200`. Without the Bison Pass: `enemyDamageDealt` 10, `playerHp` 90. |
| 8 | `POST /api/combat/turn/alice`<br>Body: `{"action": "flee"}` | `200`. `combatActive` `false`. `playerHp` 80. The player is back in `thurmond_hall`. |
| 9 | `POST /api/items/collect/alice`<br>Body: `{"itemIds": ["bison_pass"]}` | `200`. `inventoryCount` 1. Thurmond Hall has no enemy. |
| 10 | `POST /api/map/move/alice`<br>Body: `{"destinationNode": "parking_lot"}` | `200`. `activeEnemy.enemyId` is still `"parking_ticket_enforcer"`; fleeing doesn't remove it. |
| 11 | `POST /api/combat/start/alice` | `200`. |
| 12 | `POST /api/combat/turn/alice`<br>Body: `{"action": "attack"}` | `200`. With the Bison Pass: `enemyDamageDealt` 5 (10 − 5), `playerHp` 75. |

#### Scenario E: Use and drop items (M5)
| # | Request | Expected |
|---|---|---|
| 1 | `POST /api/game/start/alice` | `200`. |
| 2 | `POST /api/map/move/alice`<br>Body: `{"destinationNode": "geiger_center"}` | `200`. `items` `["mug_of_coffee", "gc_burger", "chapel_voucher"]`. `activeEnemy.enemyId` `"procrastination_monster"`. |
| 3 | `POST /api/items/collect/alice`<br>Body: `{"itemIds": ["mug_of_coffee"]}` | `400`. An enemy is in the room (FR-INV-04). |
| 4 | `POST /api/combat/start/alice`, then attack until `combatActive` is `false` | Victory. The coffee, burger and voucher are collected automatically. |
| 5 | `GET /api/game/session/alice` | `chapelCredits` 1. `inventory` contains `mug_of_coffee` and `gc_burger`. Note the `hp` value; it is at most 92, because the fight took at least two turns. |
| 6 | `POST /api/items/use/alice`<br>Body: `{"itemId": "mug_of_coffee"}` | `200`. `hp` is the step 5 value plus 20, but no more than 100. `inventoryCount` 1. |
| 7 | `GET /api/game/session/alice` | `hp` is the step 5 value plus 20, but no more than 100 (`maxHp`). `inventory` contains only `gc_burger`; the coffee was used up. |
| 8 | `POST /api/items/use/alice`<br>Body: `{"itemId": "mug_of_coffee"}` | `400`. The player no longer has it. |
| 9 | `POST /api/items/drop/alice`<br>Body: `{"itemId": "gc_burger"}` | `200`. `inventoryCount` 0. `roomItems` `["gc_burger"]`. |
| 10 | Move to `bison_hill`, then back to `geiger_center` | The second move returns `items` `["gc_burger"]` and `activeEnemy` `null`. |
| 11 | `POST /api/items/collect/alice`<br>Body: `{"itemIds": ["gc_burger"]}` | `200`. `inventoryCount` 1. Pickup works now that the enemy is defeated. |
| 12 | `POST /api/items/drop/alice`<br>Body: `{"itemId": "gc_burger"}` | `200`. |
| 13 | `POST /api/items/drop/alice`<br>Body: `{"itemId": "gc_burger"}` | `400`. The player no longer has it. |

#### Scenario F: Defeat and reset (M3)
| # | Request | Expected |
|---|---|---|
| 1 | `POST /api/game/start/alice` | `200`. |
| 2 | Move to `mabee_library`, collect `study_guide`, move back to `bison_hill` | Each step `200`. The inventory has the study guide. |
| 3 | Move to `raley_chapel`, `POST /api/combat/start/alice`, then flee with body `{"action": "flee"}` | Each step `200`. After the flee, `playerHp` is 90 and the player is at `bison_hill`. |
| 4 | Repeat step 3 eight more times | After each flee, `playerHp` is 10 lower: 80, 70 … 10. |
| 5 | Repeat step 3 once more | The flee brings `playerHp` to 0. `outcome` `"defeat"`: the game is over (FR-CMB-04). |
| 6 | `GET /api/game/session/alice` | A new game has started (FR-CMB-04): `currentLocation` `"bison_hill"`, `hp` 100, `chapelCredits` 0, `inventory` `[]`. |
| 7 | `POST /api/map/move/alice`<br>Body: `{"destinationNode": "mabee_library"}` | `200`. `items` `["study_guide", "library_card", "chapel_voucher"]`. The room is back to its starting contents. |

#### Scenario G: Graduation (M6)
| # | Request | Expected |
|---|---|---|
| 1 | `POST /api/game/start/alice` | `200`. |
| 2 | `POST /api/game/graduate/alice` | `400`. The player isn't at Thurmond Hall. |
| 3 | Move to `mabee_library`, then `thurmond_hall` | Each step `200`. |
| 4 | `POST /api/items/collect/alice`<br>Body: `{"itemIds": ["diploma_application"]}` | `200`. |
| 5 | `POST /api/game/graduate/alice` | `400`. The player has the Diploma Application but only 0 Chapel Credits. |
| 6 | In a pytest test, set the session directly: at `thurmond_hall`, 8 Chapel Credits, `diploma_application` in the inventory. Then `POST /api/game/graduate/alice`. | `200`. `graduated` `true`. |

Step 6 sets up the session in code so the test doesn't need a full play-through. Scenario H graduates through normal play.

#### Scenario H: Full play-through to graduation (M6)
This route collects all 8 vouchers. Fights take a random number of turns, so HP and turn counts vary; Chapel Credit totals don't. With player damage of 10–20 per hit (FR-CMB-06), the player survives this route even if every hit is the minimum.

| # | Request | Expected |
|---|---|---|
| 1 | `POST /api/game/start/alice` | `200`. `chapelCredits` 0. |
| 2 | Move to `raley_chapel`, start combat and attack until `combatActive` is `false` | Victory. `chapelCredits` 2. |
| 3 | Move to `bison_hill`, then `mabee_library`; collect `study_guide` and `chapel_voucher` | `chapelCredits` 3. |
| 4 | Move to `thurmond_hall`; collect `diploma_application` and `bison_pass` | `200`. `inventoryCount` 3. |
| 5 | Move to `mabee_library`, `bison_hill`, then `geiger_center`; start combat and attack until victory | `chapelCredits` 4. `mug_of_coffee` and `gc_burger` are in the inventory (collected on victory). |
| 6 | `POST /api/items/use/alice`<br>Body: `{"itemId": "gc_burger"}` | `200`. HP goes up by 35, to at most 100. |
| 7 | Move to `woodward_hall`; start combat and attack until victory | `chapelCredits` 6. `graduation_gown` is in the inventory (collected on victory). |
| 8 | `POST /api/items/use/alice`<br>Body: `{"itemId": "mug_of_coffee"}` | `200`. HP goes up by 20, to at most 100. |
| 9 | Move to `parking_lot`; start combat and attack until victory | Each Enforcer counterattack deals 1: max(1, 10 − 5 for the Bison Pass − 8 for the Graduation Gown). `chapelCredits` 8. |
| 10 | Move to `thurmond_hall` | `200`. |
| 11 | `GET /api/game/session/alice` | `chapelCredits` 8. `inventory` contains `study_guide`, `diploma_application`, `bison_pass` and `graduation_gown`. `hp` is greater than 0. |
| 12 | `POST /api/game/graduate/alice` | `200`. `graduated` `true`. |

#### Open Questions Found While Writing These Scenarios
1. ~~**Player attack damage:** undefined.~~ Resolved in 2.6.0: FR-CMB-06 defines it as 10–20 per hit.

## 8. Non-Functional Requirements
- **Shared JWT secret**: Both backends read `JWT_SECRET` from their own `.env` file, and the two values must be identical, or FastAPI rejects every token Node issues (FR-AUTH-05). Both services are therefore one trust boundary: whoever holds the secret can sign tokens, not just check them. `.env` files are never committed; each backend commits a `.env.example` with a placeholder instead.
- **Local HTTP and CORS**: During local development both backends run over plain HTTP on `localhost` (FastAPI on port 8000, Node.js on port 3000). No certificates are needed. Because the page and the two backends are different origins, both backends must enable CORS for the page's origin. HTTPS is required once the project is deployed (FR-AWS-05).
- **JSON File Storage**: Instead of SQL engines, the Node.js backend stores accounts in `users.json` and saves in `sessions.json` (§7.1). It reads a file at the start of each request and writes the whole file on every change before sending its response, so a successful response means the change is on disk. Two requests that write at the same moment can overwrite each other; that's acceptable for local development and goes away with the managed data store in FR-AWS-04.
- **Performance**: Game state transitions and navigation API response times must be under 150ms to ensure a snappy user experience (both locally, and in the AWS extension milestones).
- **Accessibility**: UI elements (buttons, inputs) must be keyboard navigable, support focus rings, and adhere to a minimum WCAG AA color contrast ratio of 4.5:1.

## 9. Project Milestones & Delivery Schedule
The project runs as 10 weekly milestones, followed by two extension milestones covering AWS deployment. Each milestone lists its status, the requirement IDs it delivers, and its exit criteria. Section 9.1 summarizes each milestone's requirements.

| Milestone | Week | Status | Focus | Requirements Covered | Exit Criteria |
|---|---|---|---|---|---|
| M1 | Week 1 | ✅ Complete | FastAPI Core Engine & World Data | FR-RTE-FAST-01, 02, 03, 05, 11, 12; FR-NAV-01–04 | FastAPI serves status, the landmark catalog, single-landmark lookup, validated movement, and item/enemy catalogs, all loaded dynamically from JSON at startup. |
| M2 | Week 2 | 🔄 In Progress | Combat & Session Bootstrap (FastAPI) | FR-RTE-FAST-06, 07, 09, 10; FR-CMB-01, 02, 05, 06; FR-INV-01, 04; FR-PROG-01, 03 | A new player session can be started at Bison Hill; combat can be triggered and resolved turn-by-turn; item pickup and chapel-credit tracking work end-to-end against the in-memory session store. |
| M3 | Week 3 | ⬜ Not Started | FastAPI Completion | FR-RTE-FAST-04, 08; FR-CMB-03, 04; FR-PROG-04 | Every FastAPI route in Section 5.6.2 except FR-RTE-FAST-13–15 (due in M5–M6) is implemented and tested; combat locking, defeat/reset and per-player room state function without a frontend. |
| M4 | Week 4 | ⬜ Not Started | AI-Generated Static UI Scaffold | FR-UI-01, 02, 03 | A fully static (no JS logic), AI-authored HTML/CSS scaffold exists for every screen (map, inventory, combat, win/game-over), meeting the Section 6.1 layout and accessibility standards against mock data. |
| M5 | Week 5 | ⬜ Not Started | Vanilla JS ↔ FastAPI Integration + Item Use/Drop Routes | FR-RTE-FAST-13, 14; FR-INV-02, 03; FR-INT-01, 02 | The FastAPI drop and use routes are implemented and tested; in server mode, every game action goes through live `fetch()` calls to FastAPI over HTTP; navigation, inventory (including use and drop), and combat all reflect real backend state in the DOM. |
| M6 | Week 6 | ⬜ Not Started | Graduation Route, Gameplay Hardening & Vanilla Sign-off | FR-RTE-FAST-15; FR-PROG-02; polish of FR-CMB-04, FR-UI-03 | The FastAPI graduate route is implemented and tested; win/graduate and game-over flows are live-data-driven; API failure states are handled gracefully; the vanilla app is feature-complete against the Section 10 grading rubric's vanilla column. |
| M7 | Week 7 | ⬜ Not Started | Node.js Auth & Session Service | FR-RTE-NODE-01, 02, 03, 04; FR-AUTH-01, 02, 05 | The Node.js service (Express, local HTTP) supports registration and login, issuing/verifying JWTs; `users.json` persists hashed credentials; every FastAPI player route rejects requests without a valid JWT for that player, checked with the shared `JWT_SECRET`, and `tests/test_auth.py` passes. |
| M8 | Week 8 | ⬜ Not Started | Session Persistence & Frontend↔Node Integration | FR-RTE-NODE-05, 06, 07; FR-AUTH-03, 04; FR-INT-04, 05 | Login/registration UI is wired to Node; the JWT is stored client-side and sent to both services; at save checkpoints, live FastAPI state is converted to a `gameState` and saved to Node, and the latest save can be read back from Node after login. Restoring a save into FastAPI is out of scope. |
| M9 | Week 9 | ⬜ Not Started | React Refactor I — Components & State | Section 6.2 standard | The vanilla app is decomposed into React components (`GameDashboard`, `MapPanel`, `InventoryList`, `CombatConsole`, `AuthForm`) using `useState`/`useEffect` and a custom `useGameAction` hook for all FastAPI/Node calls. |
| M10 | Week 10 | ⬜ Not Started | React Refactor II — Context, Styling & Final QA | Section 6.2 standard | `GameContext` distributes auth/session/game state app-wide; styling is refactored into CSS Modules; the full app is graded against both columns of the Section 10 rubric. |
| M11 (Ext.) | Post-Week 10 | ⬜ Not Started | AWS Deployment Foundations | FR-AWS-01, 02, 03, 04 | Both services run as Docker containers on AWS compute, the React build is served from S3/CloudFront, and user/session storage runs on a managed AWS data store instead of local JSON files. |
| M12 (Ext.) | Post-Week 10 | ⬜ Not Started | AWS Production Hardening | FR-AWS-05, 06, 07, 08, 09 | Custom-domain TLS via ACM/Route 53, least-privilege IAM roles per service, CloudWatch alarms on latency/error rate, an automated CI/CD pipeline, and Node-only RS256 token signing are all in place. |

### 9.1. Requirements by Milestone
Each milestone's requirements are listed below with a short summary, so you don't have to look them up in Section 5. The summaries are shortened versions of the Section 5 text. If a summary and Section 5 ever disagree, Section 5 is correct.

#### M1 (Week 1): FastAPI Core Engine & World Data
| ID | Requirement |
|---|---|
| FR-NAV-01 | At startup, load `landmarks.json` to build the campus map graph. Enemy stats in `landmarks.json` must match `enemies.json`, which combat uses. |
| FR-NAV-02 | Return the current room's name, description, image URL, adjacent rooms, items and enemy, all from the map data. |
| FR-NAV-03 | Only allow moves to rooms adjacent to the player's current room. |
| FR-NAV-04 | Show the available directions and rooms dynamically in the UI. |
| FR-RTE-FAST-01 | `GET /`: return a status message showing the game engine is running. |
| FR-RTE-FAST-02 | `GET /api/map/landmarks`: return every landmark from `landmarks.json`. |
| FR-RTE-FAST-03 | `GET /api/map/landmark/{landmark_id}`: return one landmark, or 404 if it doesn't exist. |
| FR-RTE-FAST-05 | `POST /api/map/move/{username}`: move the player to an adjacent room and return that room's details. Return 404 for an unknown room and 400 for a non-adjacent room. |
| FR-RTE-FAST-11 | `GET /api/items`: return the item catalog from `items.json`. |
| FR-RTE-FAST-12 | `GET /api/enemies`: return the enemy catalog from `enemies.json`. |

#### M2 (Week 2): Combat & Session Bootstrap (FastAPI)
| ID | Requirement |
|---|---|
| FR-CMB-01 | Entering certain rooms can start a turn-based fight with that room's enemy. |
| FR-CMB-02 | In combat, the player can attack, use an item or flee. Fleeing returns the player to the previous room and costs the enemy's `fleeCost` in HP. |
| FR-CMB-05 | After an attack or item use, a surviving enemy counterattacks for max(1, enemy `attack` − defensive gear `effectValue`). The Bison Pass counts only against the Parking Ticket Enforcer. Fleeing always works and the enemy doesn't counterattack. HP stays between 0 and `maxHp` (100). The defensive gear is the Bison Pass (Enforcer only) and the Graduation Gown (all enemies). |
| FR-CMB-06 | An attack deals 10–20 damage. In combat, `use_item` with a consumable heals and uses it up; with the enemy's weakness item it attacks for 10–20 plus the item's `effectValue`; any other item returns 400. |
| FR-INV-01 | Picking up an item adds it to the player's inventory and removes it from the room. |
| FR-INV-04 | Items can't be picked up while an enemy is in the room (400). Winning a fight collects the room's items and removes the enemy; fleeing leaves it. |
| FR-PROG-01 | Track the player's Chapel Credits (0 to 8). |
| FR-PROG-03 | The map has 8 Chapel Credit Vouchers: Raley Chapel 2, Geiger Center 1, Mabee 1, Woodward Hall 2, Parking Lot 2. Each voucher collected adds 1 credit and isn't kept in the inventory. |
| FR-RTE-FAST-06 | `POST /api/combat/start/{username}`: start a fight with the enemy in the current room. Return 400 if already in combat or there is no enemy. |
| FR-RTE-FAST-07 | `POST /api/combat/turn/{username}`: process one `attack`, `use_item` or `flee` action and give rewards on victory. Return 400 for an invalid action, an item the player doesn't have or that has no effect in this fight, or no active combat. |
| FR-RTE-FAST-09 | `POST /api/game/start/{username}`: create a new session at Bison Hill, with a fresh copy of the rooms, and return a welcome message and the starting room. |
| FR-RTE-FAST-10 | `POST /api/items/collect/{username}`: add items to the inventory (no duplicates) and remove them from the room. Each `chapel_voucher` adds 1 Chapel Credit instead of going into the inventory. Return 400 if an enemy is in the room or any item isn't in the room. |

#### M3 (Week 3): FastAPI Completion
| ID | Requirement |
|---|---|
| FR-CMB-03 | The player can't move to another room during combat until the enemy is defeated or the player flees. |
| FR-CMB-04 | At 0 HP the game is over and a new game starts: Bison Hill, full HP, 0 Chapel Credits, empty inventory, rooms restored. |
| FR-PROG-04 | Each player has their own copy of the rooms' items and enemies, reset on game start and game over. The landmark routes return the starting map. |
| FR-RTE-FAST-04 | `GET /api/game/session/{username}`: return the player's inventory (with item details), HP, max HP, Chapel Credits and location, creating a default session if none exists (deliberately; see §5.6.2). |
| FR-RTE-FAST-08 | `POST /api/combat/end/{username}`: end the player's fight. Return 400 if there is no active combat. |

#### M4 (Week 4): AI-Generated Static UI Scaffold
| ID | Requirement |
|---|---|
| FR-UI-01 | Use AI to generate a static HTML/CSS page with `<header>`, `<main>`, `<nav>`, `<aside>` and `<footer>`. Use CSS Grid for the page layout and Flexbox for components, with mock data and no JavaScript. |
| FR-UI-02 | Use CSS variables for colors and support dark mode. Meet the accessibility standards: keyboard focus order, visible focus rings and WCAG AA 4.5:1 contrast. |
| FR-UI-03 | Include static screens for combat, winning ("Graduate") and game over. |

#### M5 (Week 5): Vanilla JS ↔ FastAPI Integration + Item Use/Drop Routes
| ID | Requirement |
|---|---|
| FR-INV-02 | Using an item changes the player's stats (for example, coffee restores HP). Consumable items are removed from the inventory after use. |
| FR-INV-03 | The player can drop an item into the current room. |
| FR-RTE-FAST-13 | `POST /api/items/drop/{username}`: move an item from the inventory to the current room. Return 400 if the player doesn't have it or is in combat. |
| FR-RTE-FAST-14 | `POST /api/items/use/{username}`: apply the item's effect (HP can't go above `maxHp`) and remove consumables. Works during combat, with no counterattack. Return 400 if the player doesn't have the item or it can't be used. |
| FR-INT-01 | In server mode, get map and session data from `fetch()` calls (`async/await`) to FastAPI's map and session routes over HTTP, updating the page without reloading. |
| FR-INT-02 | Connect the inventory and combat controls to FastAPI's item and combat routes so HP, inventory and Chapel Credits on the page show live data. |

#### M6 (Week 6): Graduation Route, Gameplay Hardening & Vanilla Sign-off
| ID | Requirement |
|---|---|
| FR-PROG-02 | The player wins by reaching the Registrar's Office with 8 Chapel Credits and choosing "Graduate". |
| FR-RTE-FAST-15 | `POST /api/game/graduate/{username}`: end the game with a win if the player is at Thurmond Hall with 8 Chapel Credits and the Diploma Application. Otherwise return 400. |
| FR-CMB-04 (polish) | Show the game-over screen using live data from FastAPI. |
| FR-UI-03 (polish) | Show the win and game-over screens using live data instead of mock data. |

#### M7 (Week 7): Node.js Auth & Session Service
| ID | Requirement |
|---|---|
| FR-AUTH-01 | Users register with a username, password and email, which are saved in a local JSON file. |
| FR-AUTH-02 | Users log in and receive a JWT. |
| FR-RTE-NODE-01 | `GET /`: return the service status and a list of the auth and session routes. |
| FR-RTE-NODE-02 | `POST /api/auth/register`: create a user with a hashed password. Return 400 for missing fields and 409 for a duplicate username. |
| FR-RTE-NODE-03 | `POST /api/auth/login`: check the credentials and return a signed JWT. Return 401 for bad credentials or missing fields. |
| FR-RTE-NODE-04 | `GET /api/auth/verify/:token`: check the JWT's signature and expiry and return the username. Return 401 on failure, with a separate message for an expired token. |
| FR-AUTH-05 | In FastAPI, every route ending in `/{username}` requires `Authorization: Bearer <token>` with a JWT for that player, checked with the same `JWT_SECRET` as Node. Return 401 for a missing, forged, expired or other player's token. The catalog routes stay public. |

#### M8 (Week 8): Session Persistence & Frontend↔Node Integration
| ID | Requirement |
|---|---|
| FR-AUTH-03 | Save the player's progress (HP, room, inventory, Chapel Credits) to the backend. |
| FR-AUTH-04 | After logging in, fetch the player's latest save from Node (for example, to show it). Loading it into FastAPI is out of scope; play continues from the live FastAPI session. |
| FR-RTE-NODE-05 | `GET /api/sessions/:username`: with a valid JWT for that user, return the saved `gameState` (or the default starting state). Otherwise return 401. |
| FR-RTE-NODE-06 | `POST /api/sessions/:username`: save a full `gameState`. Return 400 if `gameState` is missing and 401 without a valid token. |
| FR-RTE-NODE-07 | `PUT /api/sessions/:username`: merge a partial `gameState` into the saved one. Return 401 without a valid token. |
| FR-INT-04 | Connect the register and login screens to Node, store the JWT in `localStorage` or `sessionStorage`, and send it with later Node session requests **and** every FastAPI player request. A 401 from either service goes back to the login screen. |
| FR-INT-05 | On login, continue the live FastAPI session and optionally show the latest Node save. Save gameplay state to Node at checkpoints. Don't load saves into FastAPI (out of scope). |

#### M9 (Week 9): React Refactor I — Components & State
From the Section 6.2 standard:

| Item | Requirement |
|---|---|
| Components | Split the vanilla app into React components such as `<GameDashboard>`, `<MapPanel>`, `<InventoryList>`, `<CombatConsole>` and `<AuthForm>`. |
| `useState` | Use `useState` for component UI state, such as opening and closing the inventory panel. |
| `useEffect` | Use `useEffect` to load API data, such as fetching room details after the player moves. |
| `useGameAction` | Write a custom hook, `useGameAction`, that makes the backend calls for movement, item use and combat. |

#### M10 (Week 10): React Refactor II — Context, Styling & Final QA
From the Section 6.2 standard:

| Item | Requirement |
|---|---|
| `GameContext` | Use the React Context API (`GameContext`) to share the user profile, auth token and game state across components without passing props through every level. |
| Styling | Move the CSS into CSS Modules or utility classes so styles don't leak between components. |
| Final QA | The full app is graded against both columns of the Section 10 rubric. |

#### M11 (Extension): AWS Deployment Foundations
| ID | Requirement |
|---|---|
| FR-AWS-01 | Package the FastAPI and Node services as Docker images. |
| FR-AWS-02 | Deploy the containers to an AWS compute service, such as ECS/Fargate or Elastic Beanstalk. |
| FR-AWS-03 | Host the production React build on S3 + CloudFront or AWS Amplify Hosting. |
| FR-AWS-04 | Replace the local `users.json`/`sessions.json` files with DynamoDB or RDS. |

#### M12 (Extension): AWS Production Hardening
| ID | Requirement |
|---|---|
| FR-AWS-05 | Serve the deployed services over HTTPS with AWS Certificate Manager certificates on a custom Route 53 domain. |
| FR-AWS-06 | Give each service an IAM role that can reach only the AWS resources it needs. |
| FR-AWS-07 | Set up CloudWatch logs and alarms for API error rates and latency (target under 150 ms, from Section 8). |
| FR-AWS-08 | Set up a CI/CD pipeline (for example, GitHub Actions) that builds, tests and deploys both services and the frontend on every merge to `main`. |
| FR-AWS-09 | Sign JWTs in Node with an RS256 private key from AWS Secrets Manager; FastAPI checks them with the public key, so only Node can create tokens. |

## 10. Grading Rubric (For Instructors)
| Category | Vanilla (Milestones 4–6) | React (Milestones 9–10) |
|---|---|---|
| **Semantic HTML / Layout** | 20% (Correct tags, Grid/Flexbox) | 10% (Clean JSX representation) |
| **State Management & File I/O** | 15% (JS variables, localStorage, `users.json`) | 25% (useState, Context API, file I/O security) |
| **API Integration** | 25% (fetch, HTTP methods and status codes, error handling) | 20% (useEffects, custom fetch hooks) |
| **Game Mechanics & Logic** | 20% (JSON-loaded map graph, movement validation, combat) | 25% (React-driven state updates, modular code) |
| **Design & Styling (CSS)** | 20% (Variables, responsive design, aesthetics) | 20% (Component modularity, animations) |

AWS extension milestones (M11–M12) are graded pass/fail against their exit criteria in Section 9 rather than against this rubric.

## 11. Contribution Disclaimer
This PRD was developed collaboratively.

Professor Darr contributions ([timothy.darr@okbu.edu](mailto:timothy.darr@okbu.edu)):
- Defined the product intent and educational audience.
- Chose core scope decisions.
- Directed the restructuring of the project into 10 weekly milestones plus AWS extension milestones, including which requirements complete in which week.

Assistant contributions (Gemini):
- Drafted and iteratively edited the original PRD content in markdown format.
- Structured requirements into sections, tables, and traceability artifacts.
- Proposed and formatted testable acceptance criteria, scoring guidance, and schema/logging detail based on user direction.

Assistant contributions (Claude Sonnet 5):
- Restructured the PRD into the Section 9 milestone schedule.
- Authored new requirement IDs (FR-UI, FR-INT, FR-AWS) covering the AI-generated static UI, frontend/backend integration, and AWS deployment.

Assistant contributions (Claude Opus 5.5):
- Authored FR-CMB-05 defining enemy counterattack damage, defensive gear, guaranteed flee, and HP limits, and added `maxHp` to the session data model.
- Added the Revision History table to Section 1.
- Added routes FR-RTE-FAST-13–15 (drop item, use item, graduate) and scheduled them in M5 and M6.
- Added Section 9.1, a per-milestone summary of requirements.
- Added Section 7.6, example play-through scenarios for testing, and its list of open questions.
- Authored FR-PROG-03 and FR-PROG-04 and revised FR-CMB-04 so that graduation is reachable, with Professor Darr choosing the voucher-placement approach.
- Authored FR-INV-04 (guarded items) at Professor Darr's direction, moved the Bison Pass to Thurmond Hall, and updated `landmarks.json` to match.
- Made route parameters consistent with REST style and added the §5.6 parameter conventions, at Professor Darr's direction.
- Defined the remaining FastAPI response formats (§7.5) and the combat `outcome` field, placed the Graduation Gown in Woodward Hall, and made `enemies.json` authoritative for enemy stats.
- Authored FR-CMB-06 (player attack damage and combat item use), named the defensive gear in FR-CMB-05, and defined the collect and use edge cases in FR-RTE-FAST-10 and 14, matching the reference FastAPI backend and the UI mock.
- Authored FR-AUTH-05 (FastAPI verifies the Node-issued JWT with a shared secret) and added it to M7 at Professor Darr's direction, replacing the stale Node → FastAPI verification arrows in §4 and §5.9.
- In 2.8.1, responding to an adversarial review: aligned §7.1, §8 and FR-AUTH-03 with the Node.js service's real storage, documented the shared-secret trust boundary and the FR-AUTH-05 test cases, added FR-AWS-09, explained FR-RTE-FAST-04's create-on-read, and recorded Professor Darr's decision that loading saves into FastAPI is out of scope.

Note:
- Final ownership, approval, and instructional use of this PRD remain with Professor Darr ([timothy.darr@okbu.edu](mailto:timothy.darr@okbu.edu)).
