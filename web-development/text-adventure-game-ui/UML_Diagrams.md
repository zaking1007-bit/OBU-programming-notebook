# UML Diagrams: OBU Campus Odyssey

This document provides supplementary UML diagrams for the **OBU Campus Odyssey** text-adventure game. These diagrams complement the Product Requirements Document (PRD) and illustrate system architecture, data models, sequences, and game logic.

---

## 1. System Architecture Diagram

```mermaid
graph TD
    A[Client UI: Phase 1/Phase 2] -->|HTTPS: Auth & Session Requests| B[Node.js Backend]
    A -->|HTTPS: Game State & Combat Actions| C[FastAPI Game Engine]
    B -->|Verify Session & Auth Token| C
    B -->|Read/Write JSON| D[(users.json)]
    B -->|Read/Write JSON| E[(sessions.json)]
    C -->|Load Map Nodes| F[(landmarks.json)]
    C -->|Load Items| G[(items.json)]
    C -->|Load Enemies| H[(enemies.json)]
```

### Component Descriptions
- **Client UI**: Single-page web application (Vanilla JS or React)
- **Node.js Backend** (`Port 3000`): Handles authentication, user registration, and session management
- **FastAPI Backend** (`Port 8000`): Manages game state, navigation, inventory, and combat logic
- **Data Stores**: 
  - `users.json` (user profiles with hashed passwords)
  - `sessions.json` (active session states for persistence)
  - `landmarks.json` (campus map graph configuration)
  - `items.json` (item definitions with properties)
  - `enemies.json` (enemy combat stats and characteristics)

### Implementation Details
- **Node.js Routes**: `/api/auth/register`, `/api/auth/login`, `/api/sessions/:username`
- **FastAPI Endpoints**: `/api/map/move`, `/api/combat/start`, `/api/combat/turn`, `/api/items`, `/api/enemies`
- **Session Management**: JWT tokens stored client-side in localStorage

---

## 2. Class Diagram

```mermaid
classDiagram
    %% User and Authentication
    class User {
        +String userId
        +String username
        +String email
        +String passwordHash
    }

    class Session {
        +String token
        +Date expiry
        +User user
    }

    %% Game Entities
    class GameState {
        +int hp
        +int chapelCredits
        +String currentRoomId
        +List~InventoryItem~ inventory
    }

    class Room {
        +String id
        +String name
        +String description
        +List~String~ adjacentNodes
        +Spawn spawns
    }

    class Item {
        +String itemId
        +String name
        +ItemType type
        +int effectValue
    }

    class Enemy {
        +String enemyId
        +String name
        +int hp
        +int attack
        +String description
        +String weakness
    }

    %% Inventory System
    class InventoryItem {
        +String itemId
        +String name
        +ItemType type
        +int effectValue
    }

    class Consumable {
        +int healAmount
        <<enumeration>> itemType: CONSUMABLE
    }

    class Gear {
        +int defenseValue
        <<enumeration>> itemType: GEAR
    }

    class QuestItem {
        +String purpose
        <<enumeration>> itemType: QUEST
    }

    %% Combat System
    class CombatState {
        +Enemy activeEnemy
        +String previousRoomId
        +List~CombatLogEntry~ log
    }

    class CombatLogEntry {
        +String message
        +Date timestamp
    }

    %% Data Stores
    class users.json {
        +Object users
        <<file>>
    }

    class sessions.json {
        +Object sessions
        <<file>>
    }

    %% Relationships
    User "1" -- "0..*" Session : generates >
    User "1" -- "1" gameState : has >
    GameState "1" -- "1" Room : located in >
    GameState "1" -- "*" InventoryItem : carries >
    Room "1" -- "0..*" Enemy : may contain >
    GameState "1" -- "0..1" CombatState : encounters >
    
    users.json --> User : stores
    sessions.json --> GameState : saves snapshot (via Node.js)
```

### Class Descriptions
- **User**: Represents registered players with authentication credentials (stored in users.json)
- **GameState**: Tracks player HP, chapel credits, current location, and inventory. Held authoritatively in the FastAPI service's in-memory session store during play
- **Room**: Campus landmarks with adjacencies and spawns (items/enemies) from landmarks.json
- **Item/InventoryItem**: Represents collectible items with types (Consumable, Gear, Quest) from items.json
- **Enemy**: Combat entities like Procrastination Monster and Parking Ticket Enforcer from enemies.json
- **CombatState**: Manages active combat encounters with turn logs
- **users.json**: File-based storage for user profiles (bcrypt-hashed passwords), managed by the Node.js service
- **sessions.json**: File-based storage for client-saved `GameState` snapshots, managed by the Node.js service via its `/api/sessions/:username` routes

### Implementation Details
- User authentication data is stored in `users.json`, separate from game state
- FastAPI holds the live `GameState` in memory for the duration of play; it does not read or write `sessions.json`
- The client may optionally call the Node.js `/api/sessions/:username` routes to save/restore a `GameState` snapshot to `sessions.json`

---

## 3. Sequence Diagram: User Login & Game Load

```mermaid
sequenceDiagram
    actor Player
    participant ClientUI
    participant NodeJSBackend
    participant FastAPIBackend

    Player->>ClientUI: Enters credentials
    ClientUI->>NodeJSBackend: POST /api/auth/login
    NodeJSBackend->>NodeJSBackend: Validates against users.json
    NodeJSBackend-->>ClientUI: Returns JWT Token
    
    ClientUI->>FastAPIBackend: GET /api/game/session/{username}
    FastAPIBackend->>FastAPIBackend: Look up in-memory session for username;<br/>create a default one if none exists
    FastAPIBackend-->>ClientUI: Returns user's GameState (bison_hill, hp=100)
    
    opt Client wants to resume a previously saved snapshot
        ClientUI->>NodeJSBackend: GET /api/sessions/{username} (with JWT)
        NodeJSBackend-->>ClientUI: Saved GameState snapshot from sessions.json
    end
    
    ClientUI->>ClientUI: Stores JWT in localStorage
    ClientUI->>ClientUI: Renders game dashboard
```

### Key Steps
1. Player submits login credentials via UI form
2. Node.js backend validates against `users.json`
3. JWT token returned and stored client-side in localStorage
4. Client fetches the live game session from FastAPI's in-memory session store (FastAPI does not check the JWT or read `sessions.json`)
5. If no in-memory session exists yet, FastAPI creates a default one (bison_hill with 100 HP)
6. The client may separately ask Node.js for a previously saved `sessions.json` snapshot to resume progress across restarts

---

## 4. Sequence Diagram: Navigation & Combat Encounter

```mermaid
sequenceDiagram
    actor Player
    participant ClientUI
    participant FastAPIBackend

    Note over Player,ClientUI: Player clicks 'Move to Raley Chapel'
    ClientUI->>FastAPIBackend: POST /api/map/move<br/>{ destinationNode: "raley_chapel" }
    
    FastAPIBackend->>FastAPIBackend: Load landmarks.json<br/>Validate adjacency<br/>Check for enemy spawns
    FastAPIBackend-->>ClientUI: Room details + activeEnemy (if any)
    
    alt Enemy Present
        ClientUI->>ClientUI: Lock navigation<br/>Show combat panel
        Note over ClientUI: Display Procrastination Monster
        ClientUI->>FastAPIBackend: POST /api/combat/start
        FastAPIBackend->>FastAPIBackend: Initialize combat session
        FastAPIBackend-->>ClientUI: Combat state with enemy details
    else No Enemy
        ClientUI->>ClientUI: Update current room UI<br/>Show available directions
    end
    
    Note over ClientUI: FastAPI's in-memory session is updated with the new location
```

### Flow Highlights
1. Player selects destination room from UI navigation panel
2. FastAPI validates move request against `landmarks.json` graph structure (adjacentNodes)
3. Map nodes are checked for enemy spawns at destination
4. If enemy exists, navigation is locked and combat interface appears with `/api/combat/start`
5. FastAPI's in-memory session is updated after each action; the client may separately save a snapshot to `sessions.json` via the Node.js `/api/sessions/:username` routes

---

## 5. Sequence Diagram: Combat Turn (Attack Action)

```mermaid
sequenceDiagram
    actor Player
    participant ClientUI
    participant FastAPIBackend

    Note over Player,ClientUI: Player selects 'Study/Attack' during combat
    ClientUI->>FastAPIBackend: POST /api/combat/turn<br/>{ action: "attack" }
    
    FastAPIBackend->>FastAPIBackend: Calculate player damage<br/>(with Study Guide bonus if applicable)<br/>Calculate enemy counter-attack
    FastAPIBackend->>FastAPIBackend: Update player HP and enemy HP
    
    alt Enemy Defeated
        FastAPIBackend-->>ClientUI: { playerHp: 92, enemyHp: -5, defeated: true }
        ClientUI->>ClientUI: Unlock navigation<br/>Show victory message
    else Enemy Alive
        FastAPIBackend-->>ClientUI: { playerHp: 92, enemyHp: 35 }
        ClientUI->>ClientUI: Display combat log<br/>Show enemy's response
    end
```

### Combat Logic Flow
1. Player initiates combat action (attack, item use, or flee)
2. FastAPI calculates damage based on player stats and item bonuses
3. Enemy counter-attack damage is applied
4. Combat outcome determines whether to end or continue combat

---

## 6. Sequence Diagram: Inventory Management (Pickup Item)

```mermaid
sequenceDiagram
    actor Player
    participant ClientUI
    participant FastAPIBackend

    Note over Player,ClientUI: Player clicks 'Pick up Chapel Voucher'
    ClientUI->>FastAPIBackend: POST /api/items/collect<br/>{ items: ["chapel_voucher"] }
    
    FastAPIBackend->>FastAPIBackend: Remove item from room's spawns<br/>Add to player inventory
    alt chapel_voucher
        FastAPIBackend->>FastAPIBackend: Increment chapelCredits counter
    end
    FastAPIBackend-->>ClientUI: Updated GameState
    
    alt Item Successfully Picked Up
        ClientUI->>ClientUI: Update inventory panel<br/>Remove item from room display
    else Inventory Full
        ClientUI-->>Player: Show error message<br/>"Inventory full"
    end
    
    Note over ClientUI,FastAPIBackend: FastAPI's in-memory session is updated automatically
```

### Pickup Process
1. Player initiates item pickup from room inventory panel
2. FastAPI validates item existence in current room (from landmarks.json spawns.items)
3. Item is removed from room spawns and added to player inventory
4. Special items like chapel_voucher increment the chapelCredits counter
5. UI updates both panels to reflect changes
6. FastAPI's in-memory session is updated automatically; the client may separately save a snapshot to `sessions.json` via Node.js

---

## 7. Activity Diagram: Game Progression (Path to Graduation)

```mermaid
stateDiagram-v2
    [*] --> StartGame
    StartGame --> RegisterLogin: New user?
    RegisterLogin --> LoadGameState: Existing user
    LoadGameState --> NavigateHub
    
    NavigateHub --> BisonHill: Location
    BisonHill --> RaleyChapel: Move Action
    RaleyChapel --> CombatEncounter: Enemy present?
    CombatEncounter --> CombatTurns: Active combat
    CombatTurns --> RaleyChapelExit: Victory?
    
    note right of CombatEncounter
      If defeated, reset to Bison Hill
    end note
    
    RaleyChapelExit --> PickUpItem: Post-combat
    PickUpItem --> NavigationOptions
    
    NavigationOptions --> GeigerCenter: Move to GC
    NavigationOptions --> MabeeLibrary: Move to Library
    NavigationOptions --> WoodwardHall: Move to Classrooms
    
    GeigerCenter --> DrinkCoffee: Find Mug of Coffee
    DrinkCoffee --> RestoreHP
    RestoreHP --> NavigationOptions
    
    MabeeLibrary --> FindLibraryCard: Quiet study
    FindLibraryCard --> AcquireQuestItem
    
    WoodwardHall --> PopQuizCombat: Encounter enemy
    PopQuizCombat --> CombatTurns
    
    NavigationOptions --> ThurmondHall: Final destination
    ThurmondHall --> CheckWinCondition:Registrar's Office
    
    CheckWinCondition --> WinGame: 8+ Chapel Credits + Diploma App
    checkWinCondition --> LoseGame: HP <= 0
    
    WinGame --> [*]
    LoseGame --> ResetToHub
    ResetToHub --> [*]
```

### Key Progression Path
1. **Start** → Register/Login → Load saved state (or new game)
2. **Navigate Hub** → Explore campus landmarks
3. **Combat Engagements** → Battle enemies with turn-based actions
4. **Inventory Management** → Pick up items for HP restoration or combat bonuses
5. **Chapel Credit Collection** → Collect 8 vouchers (main win condition)
6. **Win/Lose Conditions** → Graduate or reset on death

---

## 8. Component Diagram: Frontend Architecture (Phase 2 React)

```mermaid
graph LR
    subgraph "App Component Hierarchy"
        A[GameDashboard<br/>Context Provider]
        
        subgraph "Auth Module"
            B[AuthForm]
            C[LoginStateIndicator]
        end
        
        subgraph "Main Game Interface"
            D[MapPanel<br/>Current Room Info]
            E[InventoryList<br/>Item Grid]
            F[CombatConsole<br/>Turn-based UI]
        end
        
        subgraph "Game Context"
            G[GameStateProvider<br/>useGameState hook]
            H[AuthContext<br/>JWT & Session]
        end
    end
    
    A --> B
    A --> C
    A --> D
    A --> E
    A --> F
    
    D --> G
    E --> G
    F --> G
    
    B --> H
    C --> H
```

### Component Relationships
- **GameDashboard**: Root component that provides context to child components
- **AuthModule**: Handles registration and login flows
- **MainGameInterface**: Three-panel UI (Map, Inventory, Combat)
- **Context Providers**: Manage global state and authentication

---

## 9. Data Model Diagram: JSON Structures

```mermaid
graph TD
    subgraph "users.json Structure"
        A[User Object]
        A --> B[userId: string]
        A --> C[username: string]
        A --> D[email: string]
        A --> E[passwordHash: string]
        
        E --> F[bcrypt hash with 10 salt rounds]
    end
    
    subgraph "sessions.json Structure"
        G[Session Object]
        G --> H[currentGameState]
        G --> I[lastActive: ISO8601 timestamp]
        
        H --> J[currentRoomId: string]
        H --> K[hp: int]
        H --> L[chapelCredits: int]
        H --> M[inventory: Array of strings]
    end
    
    subgraph "landmarks.json Structure"
        N[Array of Room Objects]
        
        N --> O[Room 1: bison_hill]
        N --> P[Room 2: raley_chapel]
        
        O --> O1[id: string]
        O --> O2[name: string]
        O --> O3[description: string]
        O --> O4[imageUrl: string]
        O --> O5[adjacentNodes: Array]
        O --> O6[spawns: Object]
        
        O6 --> O6a[itemIds: Array]
        O6 --> O6b[enemy: Object/null]
        
        O6b --> Q[enemyId: string]
        O6b --> R[name: string]
        O6b --> S[hp: int]
        O6b --> T[attack: int]
    end
    
    subgraph "items.json Structure"
        U[Array of Item Objects]
        
        U --> V[itemId: string, name: string, type: enum, effectValue: int]
    end
    
    subgraph "enemies.json Structure"
        W[Array of Enemy Objects]
        
        W --> X[enemyId: string, hp: int, attack: int, description: string, weakness: string/null]
    end
```

### JSON Data Relationships
- **users.json**: Stores user profiles with bcrypt-hashed passwords (no game state - separate from sessions)
- **sessions.json**: Stores active session states for persistence across restarts
- **landmarks.json**: Array-based map configuration with adjacency and spawn data
- **items.json**: Item definitions with type enums (CONSUMABLE, GEAR, QUEST)
- **enemies.json**: Enemy combat stats including weakness properties

---

## 10. API Endpoint Overview Diagram

```mermaid
graph LR
    subgraph "Node.js Backend (Port 3000)"
        A[POST /api/auth/register]
        B[POST /api/auth/login]
        C[GET /api/sessions/:username]
        D[POST /api/sessions/:username]
        E[PUT /api/sessions/:username]
        E2[GET /api/auth/verify/:token]
    end
    
    subgraph "FastAPI Backend (Port 8000)"
        F[POST /api/map/move]
        G[GET /api/game/session/:username]
        H[POST /api/items/collect]
        I[POST /api/combat/start]
        J[POST /api/combat/turn]
        K[POST /api/combat/end]
        L[GET /api/items]
        M[GET /api/enemies]
        M2[GET /api/map/landmarks]
        M3[GET /api/map/landmark/:id]
        M4[POST /api/game/start]
    end
    
    A --> N[JSON Payload Validation<br/>bcrypt password hashing]
    B --> O[JWT Generation<br/>24h expiry]
    C --> P[sessions.json Retrieval]
    D --> Q[session state Persistence]
    E --> R[partial update support]
    E2 --> R2[JWT signature & expiry check]
    
    F --> S[landmarks.json Loading<br/>adjacency validation]
    G --> T[session state retrieval]
    H --> U[inventory update logic<br/>chapelCredits increment]
    I --> V[combat session initialization]
    J --> W[Combat calculation engine<br/>damage + item bonuses]
    K --> X[combat cleanup & rewards]
    M2 --> Y[landmarks.json full list]
    M3 --> Z[landmarks.json single lookup]
    M4 --> Z2[new session at bison_hill]
    
    style A fill:#e1f5fe
    style B fill:#e1f5fe
    style C fill:#e1f5fe
    style D fill:#e1f5fe
    style E fill:#e1f5fe
    style E2 fill:#e1f5fe
    style F fill:#fff9c4
    style G fill:#fff9c4
    style H fill:#fff9c4
    style I fill:#fff9c4
    style J fill:#fff9c4
    style K fill:#fff9c4
    style M2 fill:#fff9c4
    style M3 fill:#fff9c4
    style M4 fill:#fff9c4
```

### Endpoint Classification
- **Auth Endpoints (Node.js)**: User registration, login, and token verification (POST /api/auth/register, POST /api/auth/login, GET /api/auth/verify/:token)
- **Session Management (Node.js)**: GET/POST/PUT operations on sessions.json (GET /api/sessions/:username, POST /api/sessions/:username, PUT /api/sessions/:username)
- **Game Endpoints (FastAPI)**: Navigation, inventory management, and combat actions
  - `/api/map/landmarks`, `/api/map/landmark/{landmark_id}` - Map data retrieval
  - `/api/game/start`, `/api/game/session/{username}` - Session initialization and lookup
  - `/api/map/move` - Room navigation with adjacency validation
  - `/api/items/collect` - Item pickup with special item handling
  - `/api/combat/start`, `/api/combat/turn`, `/api/combat/end` - Turn-based combat system
  - `/api/items`, `/api/enemies` - Item and enemy catalog retrieval

See PRD §5.6 for the complete, per-route requirement traceability (FR-RTE-NODE-01 through FR-RTE-NODE-07, FR-RTE-FAST-01 through FR-RTE-FAST-12).


---

*This UML document provides comprehensive visual representations of the OBU Campus Odyssey system architecture, data models, sequences, and game logic. It serves as a technical companion to the Product Requirements Document (PRD) for development teams implementing Phase 1 and Phase 2 of the project.*


## 11. Data Persistence Flow Diagram

```mermaid
sequenceDiagram
    actor Player
    participant ClientUI
    participant NodeJSBackend
    participant FastAPIBackend

    Note over Player,ClientUI: User Registration
    ClientUI->>NodeJSBackend: POST /api/auth/register
    NodeJSBackend->>users.json: Save user profile with bcrypt password hash
    
    Note over Player,ClientUI: Login & Session Initialization
    ClientUI->>NodeJSBackend: POST /api/auth/login
    NodeJSBackend->>users.json: Verify credentials
    NodeJSBackend-->>ClientUI: JWT Token (24h expiry)
    
    Note over ClientUI,FastAPIBackend: FastAPI keeps its own in-memory session (no JWT check, no sessions.json access)
    ClientUI->>FastAPIBackend: GET /api/game/session/{username}
    FastAPIBackend->>FastAPIBackend: Create in-memory session if none exists<br/>(bison_hill, hp=100, chapelCredits=0)
    FastAPIBackend-->>ClientUI: Current GameState
    
    Note over ClientUI,NodeJSBackend: Optional client-driven save/resume flow
    ClientUI->>NodeJSBackend: POST /api/sessions/{username}<br/>{ gameState } (with JWT)
    NodeJSBackend->>sessions.json: Persist gameState snapshot
    
    Note over ClientUI,FastAPIBackend: Game Session (Persistent In-Memory During Play)
    loop During Gameplay
        ClientUI->>FastAPIBackend: POST /api/map/move<br/>POST /api/combat/turn<br/>POST /api/items/collect
        FastAPIBackend->>FastAPIBackend: Update in-memory session state
    end
    
    Note over Player,ClientUI: Logout (Client-Side Token Discard)
    ClientUI->>ClientUI: Remove JWT from localStorage
```

### Data Flow Summary
1. **Registration**: User profile saved to `users.json` with bcrypt-hashed password
2. **Login**: JWT token generated and stored client-side; FastAPI creates an in-memory game session (independent of `sessions.json`)
3. **Gameplay**: FastAPI updates its in-memory session after each action; the client may separately call Node.js to save a `gameState` snapshot to `sessions.json`
4. **Logout**: Client discards the JWT (no server-side session-deletion route is defined)

---


## 12. Component Diagram: Frontend Architecture (Phase 2 React)

```mermaid
graph LR
    subgraph "App Component Hierarchy"
        A[GameDashboard<br/>Context Provider]
        
        subgraph "Auth Module"
            B[AuthForm]
            C[LoginStateIndicator]
        end
        
        subgraph "Main Game Interface"
            D[MapPanel<br/>Current Room Info]
            E[InventoryList<br/>Item Grid]
            F[CombatConsole<br/>Turn-based UI]
        end
        
        subgraph "Game Context"
            G[GameStateProvider<br/>useGameState hook]
            H[AuthContext<br/>JWT & Session]
        end
    end
    
    A --> B
    A --> C
    A --> D
    A --> E
    A --> F
    
    D --> G
    E --> G
    F --> G
    
    B --> H
    C --> H
```

### Component Relationships
- **GameDashboard**: Root component that provides context to child components
- **AuthModule**: Handles registration and login flows
- **MainGameInterface**: Three-panel UI (Map, Inventory, Combat)
- **Context Providers**: Manage global state and authentication

---

*This UML document provides comprehensive visual representations of the OBU Campus Odyssey system architecture, data models, sequences, and game logic. It serves as a technical companion to the Product Requirements Document (PRD) for development teams implementing Phase 1 and Phase 2 of the project.*

## 13. Contribution Disclaimer
This UML document was developed collaboratively.

Professor Darr contributions ([timothy.darr@okbu.edu](mailto:timothy.darr@okbu.edu)):
- Provided the product requirements document.

Assistant contributions (Qwen):
- Drafted and iteratively edited the content in markdown format.
- Updated diagrams to reflect actual implementation including sessions.json persistence
- Added data flow diagrams showing users.json vs sessions.json separation

Note:
- Final ownership, approval, and instructional use of this document remain with Professor Darr ([timothy.darr@okbu.edu](mailto:timothy.darr@okbu.edu)).
