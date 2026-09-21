# Product Requirements Document: OBU Campus Odyssey (Text-Adventure Game)

## 1. Document Control
- **Title**: OBU Campus Odyssey: Road to Graduation (Text-Adventure Game UI)
- **Version**: 2.0.0
- **Author**: Lead Product Manager & Course Coordinator
- **Status**: Active — Milestone-Based Schedule
- **Target Audience**: Sophomore Undergraduate Web Development Students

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
4. The **Node.js authentication/session service** is introduced deliberately late in the schedule (Weeks 7–8), once students already have a working, ungated gameplay loop to authenticate in front of.
5. The vanilla frontend is refactored into a **React SPA** (Weeks 9–10).
6. Two extension milestones (post-Week 10) cover **AWS deployment**, moving the project from local HTTPS/JSON-file storage to a cloud-hosted, managed-persistence architecture.

The frontend is supported by a dual-backend stack running entirely over secure local **HTTPS**:
- **Node.js (Express)**: Handles user registration, authentication (JWT), profiles, and session management using local in-memory JSON files.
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
- **Chapel Credit Voucher**: Earned in Raley Chapel. Worth 1 Chapel Credit (8 needed to win).
- **Mug of Coffee**: Consumable item. Restores 20 HP.
- **Study Guide**: Held item. Boosts attack power against Pop Quizzes.
- **Library Card**: Key item required to access deep archives in Mabee Library.
- **Bison Pass**: Defense item. Protects against the Parking Ticket Enforcer.
- **Graduation Gown**: Legendary armor item reducing damage from all campus enemies.

### Enemies (Combat)
- **Procrastination Monster**: Found near Raley Chapel or GC. Drains HP (motivation).
- **Pop Quiz**: Found in Woodward Hall. Deals psychic damage. Weak against "Study Guide".
- **Parking Ticket Enforcer**: Found in campus parking lots. Drains wallet/HP. Weak against "Bison Pass".

## 4. System Architecture
The application splits concerns across a frontend and two local backend services, with all API traffic secured using Local HTTPS/SSL.

```mermaid
graph TD
    A[Client UI: Vanilla/React] -->|HTTPS: Auth & Session Requests| B[Node.js Backend]
    A -->|HTTPS: Game State & Combat Actions| C[FastAPI Game Engine]
    B -->|Verify Session & Auth Token| C
    B -->|Read/Write JSON| D[(users.json)]
    C -->|Load Map Nodes| E[(landmarks.json)]
```

### Backend Components
1. **Node.js Service (Port 3000)**:
   - Built using Express.js.
   - Served over HTTPS (using local SSL/TLS certificates).
   - Responsible for User Registration (`/api/auth/register`) and Login (`/api/auth/login`).
   - Generates and verifies JSON Web Tokens (JWT) for secure authentication.
   - Manages active user sessions, persisting state to an in-memory database that serializes to/from a local `users.json` file.
   - Scheduled deliberately late in the project (Milestone 7–8, see **Section 9**) so the gameplay loop already works before authentication is layered on top of it.
2. **FastAPI Service (Port 8000)**:
   - Built using Python and FastAPI.
   - Served over HTTPS (using local SSL/TLS certificates).
   - Exposes REST endpoints for map navigation (`/api/map/move`), inventory actions (`/api/inventory`), and combat triggers (`/api/combat`).
   - **Dynamic World Layout**: Loads the graph-based map nodes, adjacencies, item spawns, and enemy data dynamically from a `landmarks.json` configuration file at startup.
   - Resolves all game logic against an in-memory session store keyed by username; it does not verify JWTs or read/write `users.json`/`sessions.json` (those remain owned by the Node.js service).

## 5. Functional Requirements

### 5.1. Authentication & Session Management (Node.js)
- **FR-AUTH-01 (Register)**: Users must be able to register with a username, password, and email. Data is saved in a local JSON structure.
- **FR-AUTH-02 (Login)**: Users must be able to log in and receive a JWT.
- **FR-AUTH-03 (Session Persistence)**: The system must allow users to save their current game progress (player HP, current room node, inventory contents, chapel credit count) to the backend. The backend updates the in-memory state and saves to `users.json`.
- **FR-AUTH-04 (Load Game)**: Upon login, the client must be able to fetch the user's latest saved state and resume play.

### 5.2. World Navigation (FastAPI)
- **FR-NAV-01 (Landmarks Loading)**: At startup, the FastAPI engine must parse `landmarks.json` to configure the game map graph dynamically.
- **FR-NAV-02 (Room Fetch)**: The client must retrieve details of the current room (title, description, image URL, available adjacent rooms, present items, or active enemies) dynamically loaded from the map definition.
- **FR-NAV-03 (Movement Validation)**: The FastAPI engine must validate that a player can only move to adjacent rooms defined in the map graph configuration.
- **FR-NAV-04 (Visual Feedback)**: The UI must display the available directions/rooms dynamically.

### 5.3. Inventory Management (FastAPI)
- **FR-INV-01 (Pickup)**: Players can pick up items from their current room. The backend must add the item to the player's inventory and remove it from the room state.
- **FR-INV-02 (Use)**: Players can use items (e.g., drinking coffee to restore HP). Using items modifies player attributes and removes consumable items from inventory.
- **FR-INV-03 (Drop)**: Players can drop items back into the current room.

### 5.4. Combat System (FastAPI)
- **FR-CMB-01 (Encounter Trigger)**: Entering certain rooms may trigger a turn-based combat encounter with a specific campus enemy.
- **FR-CMB-02 (Turn-based Actions)**: During combat, players can "Study/Attack", "Use Item" (from inventory), or "Flee" (retreat to the previous room, costing 10 HP).
- **FR-CMB-03 (State Locking)**: Navigation must be locked while in an active combat encounter until the enemy is defeated or the player flees.
- **FR-CMB-04 (Defeat Condition)**: If player HP drops to 0, the game is over. The state resets to Bison Hill, and the inventory is cleared.

### 5.5. Game Progression & Goal Tracking (FastAPI)
- **FR-PROG-01 (Chapel Tracker)**: The system must track the player's chapel credit count (0 to 8).
- **FR-PROG-02 (Win Condition)**: Graduation is achieved when the player reaches the Registrar's Office with 8 Chapel Credits, and triggers the "Graduate" action.

### 5.6. Service Route Requirements
Every route exposed by the two backend services must satisfy a discrete, testable requirement. These requirements are traceable to the automated test suites for each service.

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
| Route | Method | Requirement ID | Requirement |
|---|---|---|---|
| `/` | GET | FR-RTE-FAST-01 | The root endpoint must return a status message confirming the game engine is running. |
| `/api/map/landmarks` | GET | FR-RTE-FAST-02 | Must return the full list of landmarks loaded from `landmarks.json`, including id, name, description, image URL, adjacent nodes, and spawns. |
| `/api/map/landmark/{landmark_id}` | GET | FR-RTE-FAST-03 | Must return the requested landmark's details, or a 404 error if `landmark_id` does not exist in the map data. |
| `/api/game/session/{username}` | GET | FR-RTE-FAST-04 | Must return the player's current inventory (with full item details), HP, max HP, chapel credits, and current location, creating a default session if one does not yet exist. |
| `/api/map/move` | POST | FR-RTE-FAST-05 | Must validate that `destinationNode` is adjacent to the player's current location, update the player's location on success, and return the destination's room details, items, and active enemy; must return 404 for an unknown destination and 400 for a non-adjacent destination. |
| `/api/combat/start` | POST | FR-RTE-FAST-06 | Must start a combat session against the enemy at the player's current location, returning 400 if combat is already active or no enemy is present. |
| `/api/combat/turn` | POST | FR-RTE-FAST-07 | Must process one combat action (`attack`, `use_item`, or `flee`) against the active combat, applying item-collection/chapel-credit rewards on victory, and return 400 for an invalid action, a missing/unowned item, or no active combat. |
| `/api/combat/end` | POST | FR-RTE-FAST-08 | Must terminate the player's active combat session, returning a 400 error if no combat is active. |
| `/api/game/start` | POST | FR-RTE-FAST-09 | Must initialize a new player session at Bison Hill for the given `username` and return a welcome message plus the starting location's details. |
| `/api/items/collect` | POST | FR-RTE-FAST-10 | Must add each requested item id to the player's inventory (skipping duplicates), applying special effects such as incrementing chapel credits for `chapel_voucher`. |
| `/api/items` | GET | FR-RTE-FAST-11 | Must return the full catalog of items loaded from `items.json`. |
| `/api/enemies` | GET | FR-RTE-FAST-12 | Must return the full catalog of enemies loaded from `enemies.json`. |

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
| FR-INT-01 | Static mock room data in the vanilla UI must be replaced with live `fetch()` calls (`async/await`) to FastAPI's map/session endpoints (FR-RTE-FAST-02, 03, 04, 05) over HTTPS, updating the DOM without a page reload. |
| FR-INT-02 | Inventory and combat UI controls must be wired to FastAPI's item/combat endpoints (FR-RTE-FAST-06, 07, 08, 10, 11, 12), reflecting live HP, inventory, and chapel-credit state in the DOM. |
| FR-INT-03 | The vanilla frontend must be configured to trust (or run under) the same local self-signed SSL certificate as the FastAPI service so integrated calls succeed without certificate errors. |
| FR-INT-04 | The registration/login UI must be wired to Node's auth endpoints (FR-RTE-NODE-02, 03), storing the returned JWT in `localStorage`/`sessionStorage` and attaching it to subsequent session requests. |
| FR-INT-05 | On login, the client must fetch the user's saved `gameState` from Node (FR-RTE-NODE-05) to initialize the FastAPI session, and must periodically persist live FastAPI gameplay state back to Node (FR-RTE-NODE-06, 07) so progress survives a reload. |

### 5.9. AWS Integration Requirements (Extension)
Once the local, two-backend architecture is complete and graded, the project extends into deploying that same architecture to AWS.
```mermaid
graph TD
    A[React Build] -->|S3 + CloudFront| B((Internet))
    B --> C[FastAPI on ECS/Fargate]
    B --> D[Node.js on ECS/Fargate]
    D -->|Verify Session & Auth Token| C
    D -->|Read/Write| E[(DynamoDB: users/sessions)]
    C -->|Read| F[(DynamoDB or bundled config: landmarks/items/enemies)]
```
| Requirement ID | Requirement |
|---|---|
| FR-AWS-01 | FastAPI and Node services must each be packaged as a Docker image suitable for cloud deployment. |
| FR-AWS-02 | Containerized backends must be deployed to an AWS compute service (e.g., ECS/Fargate or Elastic Beanstalk), replacing local HTTPS hosting. |
| FR-AWS-03 | The production React build (Milestone 10) must be hosted via S3 + CloudFront (or AWS Amplify Hosting). |
| FR-AWS-04 | Local `users.json`/`sessions.json` file storage must be replaced with a managed AWS data store (DynamoDB or RDS) for user and session records. |
| FR-AWS-05 | Local self-signed certificates must be replaced with AWS Certificate Manager (ACM)-issued TLS certificates behind a custom Route 53 domain. |
| FR-AWS-06 | Each service must run under an IAM role scoped to only the AWS resources it needs (e.g., the Node service's role permits its data store but not unrelated resources). |
| FR-AWS-07 | CloudWatch logs and alarms must be configured for API error rates and latency, extending the <150ms non-functional target (Section 8) from local to cloud. |
| FR-AWS-08 | A CI/CD pipeline (e.g., GitHub Actions) must automatically build, test, and deploy both services and the frontend on merge to `main`. |

## 6. Frontend Pedagogical Standards

### 6.1. Vanilla HTML, CSS, and JavaScript Standard
Applies to Milestones 4–6 (Section 9). The objective is to master basic web standards and browser APIs without framework assistance.
- **UI Architecture**: Single HTML page with structured semantic elements (`<header>`, `<main>`, `<section>`, `<nav>`, `<aside>`, `<footer>`).
- **Styling**: Vanilla CSS. Must use **CSS Grid** for the overall layout and **Flexbox** for individual components (e.g., inventory item grids, navigation lists). Use CSS variables for color palettes and a dark-mode theme.
- **DOM Manipulation**: JavaScript must register event listeners to handle user inputs (clicks, keypresses) and update the DOM dynamically without reloading the page.
- **API Communication**: Must use the native browser `fetch` API with `async/await` to talk to the backends over secure **HTTPS**.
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

### 7.1. User Session Data (`users.json`)
```json
{
  "userId": "string",
  "username": "string",
  "gameState": {
    "currentRoom": "string",
    "hp": 100,
    "chapelCredits": 0,
    "inventory": [
      {
        "itemId": "string",
        "name": "string",
        "type": "consumable | gear | quest",
        "effectValue": 20
      }
    ]
  }
}
```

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
      "items": ["chapel_voucher"],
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

### 7.3. FastAPI Endpoint: Move Room (`POST /api/map/move`)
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
  "items": ["chapel_voucher"],
  "activeEnemy": {
    "enemyId": "procrastination_monster",
    "name": "Procrastination Monster",
    "hp": 40,
    "attack": 8
  }
}
```

### 7.4. FastAPI Endpoint: Combat Turn (`POST /api/combat/turn`)
- **Request**:
```json
{
  "action": "attack | use_item | flee",
  "targetItemId": "string"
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
  "log": "You studied hard! You dealt 15 damage to Procrastination Monster. The monster distracts you with notifications, dealing 8 motivation damage."
}
```

## 8. Non-Functional Requirements
- **Local HTTPS/SSL Security**: Both backends (Node.js and FastAPI) must be configured to run over local HTTPS. Students must generate local self-signed SSL certificates (e.g., using `openssl` or `mkcert`) and configure their servers to trust them. Frontend calls must trust/bypass or run under identical certificate parameters.
- **In-Memory & JSON Storage**: Instead of SQL engines, the Node.js backend must load `users.json` into memory on start, commit modifications to memory, and serialize state periodically (or on changes) back to `users.json`.
- **Performance**: Game state transitions and navigation API response times must be under 150ms to ensure a snappy user experience (both locally, and in the AWS extension milestones).
- **Accessibility**: UI elements (buttons, inputs) must be keyboard navigable, support focus rings, and adhere to a minimum WCAG AA color contrast ratio of 4.5:1.

## 9. Project Milestones & Delivery Schedule
The project runs as 10 weekly milestones, followed by two extension milestones covering AWS deployment. Each milestone lists its status, the requirement IDs it delivers (defined in Section 5), and its exit criteria.

| Milestone | Week | Status | Focus | Requirements Covered | Exit Criteria |
|---|---|---|---|---|---|
| M1 | Week 1 | ✅ Complete | FastAPI Core Engine & World Data | FR-RTE-FAST-01, 02, 03, 05, 11, 12; FR-NAV-01–04 | FastAPI serves status, the landmark catalog, single-landmark lookup, validated movement, and item/enemy catalogs, all loaded dynamically from JSON at startup. |
| M2 | Week 2 | 🔄 In Progress | Combat & Session Bootstrap (FastAPI) | FR-RTE-FAST-06, 07, 09, 10; FR-CMB-01, 02; FR-INV-01; FR-PROG-01 | A new player session can be started at Bison Hill; combat can be triggered and resolved turn-by-turn; item pickup and chapel-credit tracking work end-to-end against the in-memory session store. |
| M3 | Week 3 | ⬜ Not Started | FastAPI Completion | FR-RTE-FAST-04, 08; FR-CMB-03, 04; FR-INV-02, 03; FR-PROG-02 | Every FastAPI route in Section 5.6.2 is implemented and tested; combat locking, defeat/reset, item use/drop, and the graduation win condition all function without a frontend. |
| M4 | Week 4 | ⬜ Not Started | AI-Generated Static UI Scaffold | FR-UI-01, 02, 03 | A fully static (no JS logic), AI-authored HTML/CSS scaffold exists for every screen (map, inventory, combat, win/game-over), meeting the Section 6.1 layout and accessibility standards against mock data. |
| M5 | Week 5 | ⬜ Not Started | Vanilla JS ↔ FastAPI Integration | FR-INT-01, 02, 03 | Static mock data is fully replaced by live `fetch()` calls to FastAPI over HTTPS; navigation, inventory, and combat all reflect real backend state in the DOM. |
| M6 | Week 6 | ⬜ Not Started | Gameplay Hardening & Vanilla Sign-off | Polish of FR-PROG-02, FR-CMB-04, FR-UI-03 | Win/graduate and game-over flows are live-data-driven; API failure states are handled gracefully; the vanilla app is feature-complete against the Section 10 grading rubric's vanilla column. |
| M7 | Week 7 | ⬜ Not Started | Node.js Auth & Session Service | FR-RTE-NODE-01, 02, 03, 04; FR-AUTH-01, 02 | The Node.js service (Express, local HTTPS) supports registration and login, issuing/verifying JWTs; `users.json` persists hashed credentials. |
| M8 | Week 8 | ⬜ Not Started | Session Persistence & Frontend↔Node Integration | FR-RTE-NODE-05, 06, 07; FR-AUTH-03, 04; FR-INT-04, 05 | Login/registration UI is wired to Node; the JWT is stored client-side; `gameState` round-trips between the client, FastAPI (live play), and Node (persisted save/load) on login and at save checkpoints. |
| M9 | Week 9 | ⬜ Not Started | React Refactor I — Components & State | Section 6.2 standard | The vanilla app is decomposed into React components (`GameDashboard`, `MapPanel`, `InventoryList`, `CombatConsole`, `AuthForm`) using `useState`/`useEffect` and a custom `useGameAction` hook for all FastAPI/Node calls. |
| M10 | Week 10 | ⬜ Not Started | React Refactor II — Context, Styling & Final QA | Section 6.2 standard | `GameContext` distributes auth/session/game state app-wide; styling is refactored into CSS Modules; the full app is graded against both columns of the Section 10 rubric. |
| M11 (Ext.) | Post-Week 10 | ⬜ Not Started | AWS Deployment Foundations | FR-AWS-01, 02, 03, 04 | Both services run as Docker containers on AWS compute, the React build is served from S3/CloudFront, and user/session storage runs on a managed AWS data store instead of local JSON files. |
| M12 (Ext.) | Post-Week 10 | ⬜ Not Started | AWS Production Hardening | FR-AWS-05, 06, 07, 08 | Custom-domain TLS via ACM/Route 53, least-privilege IAM roles per service, CloudWatch alarms on latency/error rate, and an automated CI/CD pipeline are all in place. |

## 10. Grading Rubric (For Instructors)
| Category | Vanilla (Milestones 4–6) | React (Milestones 9–10) |
|---|---|---|
| **Semantic HTML / Layout** | 20% (Correct tags, Grid/Flexbox) | 10% (Clean JSX representation) |
| **State Management & File I/O** | 15% (JS variables, localStorage, `users.json`) | 25% (useState, Context API, file I/O security) |
| **API Integration (HTTPS)** | 25% (fetch, HTTPS calls, SSL certificate config) | 20% (useEffects, custom fetch hooks, SSL) |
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

Note:
- Final ownership, approval, and instructional use of this PRD remain with Professor Darr ([timothy.darr@okbu.edu](mailto:timothy.darr@okbu.edu)).
