# Product Requirements Document: OBU Campus Odyssey (Text-Adventure Game)

## 1. Document Control
- **Title**: OBU Campus Odyssey: Road to Graduation (Text-Adventure Game UI)
- **Version**: 1.1.0
- **Author**: Lead Product Manager & Course Coordinator
- **Status**: Draft
- **Target Audience**: Sophomore Undergraduate Web Development Students

## 2. Product Vision & Executive Summary
The **OBU Campus Odyssey** is an educational, interactive text-adventure game designed as a two-phase project for sophomore web development students. Set on the historic Oklahoma Baptist University (OBU) campus in Shawnee, Oklahoma, the game tasks players with navigating campus landmarks, overcoming student-life challenges (combat), managing resources (inventory), and collecting Chapel Credits to achieve the ultimate goal: **Graduation**.

This project provides students with hands-on experience in building a complete web application. The frontend progress is split into two pedagogical milestones:
1. **Phase 1 (Vanilla Frontend)**: Building a dynamic, responsive UI using pure semantic HTML, vanilla CSS (Flexbox/Grid), and raw JavaScript (DOM manipulation and the Fetch API).
2. **Phase 2 (React Frontend)**: Refactoring the interface into a modern Single Page Application (SPA) using React components, state, props, custom hooks, and the Context API.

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
    A[Client UI: Phase 1/Phase 2] -->|HTTPS: Auth & Session Requests| B[Node.js Backend]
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

## 6. Frontend Milestones & Pedagogical Requirements

### 6.1. Phase 1: Pure HTML, CSS, and Vanilla JavaScript
The objective of this phase is to master basic web standards and browser APIs without framework assistance.
- **UI Architecture**: Single HTML page with structured semantic elements (`<header>`, `<main>`, `<section>`, `<nav>`, `<aside>`, `<footer>`).
- **Styling**: Vanilla CSS. Must use **CSS Grid** for the overall layout and **Flexbox** for individual components (e.g., inventory item grids, navigation lists). Use CSS variables for color palettes and a dark-mode theme.
- **DOM Manipulation**: JavaScript must register event listeners to handle user inputs (clicks, keypresses) and update the DOM dynamically without reloading the page.
- **API Communication**: Must use the native browser `fetch` API with `async/await` to talk to the backends over secure **HTTPS**.
- **State Management**: Session variables must be kept in memory or stored in `localStorage`/`sessionStorage` to persist JWT tokens.

### 6.2. Phase 2: React Refactoring
The objective of this phase is to learn state management, component structure, and code reuse.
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
- **Performance**: Game state transitions and navigation API response times must be under 150ms to ensure a snappy user experience.
- **Accessibility**: UI elements (buttons, inputs) must be keyboard navigable, support focus rings, and adhere to a minimum WCAG AA color contrast ratio of 4.5:1.

## 9. Grading Rubric (For Instructors)
| Category | Phase 1 (Vanilla) | Phase 2 (React) |
|---|---|---|
| **Semantic HTML / Layout** | 20% (Correct tags, Grid/Flexbox) | 10% (Clean JSX representation) |
| **State Management & File I/O** | 15% (JS variables, localStorage, `users.json`) | 25% (useState, Context API, file I/O security) |
| **API Integration (HTTPS)** | 25% (fetch, HTTPS calls, SSL certificate config) | 20% (useEffects, custom fetch hooks, SSL) |
| **Game Mechanics & Logic** | 20% (JSON-loaded map graph, movement validation, combat) | 25% (React-driven state updates, modular code) |
| **Design & Styling (CSS)** | 20% (Variables, responsive design, aesthetics) | 20% (Component modularity, animations) |

## 10. Contribution Disclaimer
This PRD was developed collaboratively.

Professor Darr contributions ([timothy.darr@okbu.edu](mailto:timothy.darr@okbu.edu)):
- Defined the product intent and educational audience.
- Chose core scope decisions.

Assistant contributions (Gemini):
- Drafted and iteratively edited the PRD content in markdown format.
- Structured requirements into sections, tables, and traceability artifacts.
- Proposed and formatted testable acceptance criteria, scoring guidance, and schema/logging detail based on user direction.

Note:
- Final ownership, approval, and instructional use of this PRD remain with Professor Darr ([timothy.darr@okbu.edu](mailto:timothy.darr@okbu.edu)).
