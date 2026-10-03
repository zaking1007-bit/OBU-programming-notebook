# OBU Campus Adventure - FastAPI Backend

A Python-based FastAPI backend for the OBU Campus Adventure text-adventure game.

## Overview

This FastAPI application provides REST API endpoints for:
- Map navigation and landmark management
- Combat mechanics (turn-based battles)
- User session management
- Inventory tracking
- Game progression (Chapel Credits, win conditions)

The backend serves as a critical component of the OBU Campus Adventure game system, handling all game logic while maintaining clean separation from authentication (handled by the Node.js backend).

## PRD v2.5 Implementation Notes

- `main.py` loads and validates the JSON catalogs, exposes the REST routes, and applies navigation, inventory, combat, and graduation rules.
- `user_session.py` creates player state. Each session receives a deep copy of every room, so a pickup, dropped item, or defeated enemy affects only that player.
- `combat_engine.py` stores active encounters by username. Combat snapshots use enemy stats from `enemies.json`; room enemy definitions identify which catalog entry to use.
- `landmarks.json` defines starting room connections and contents. It now has eight Chapel Vouchers, the Bison Pass in Thurmond Hall, and the Graduation Gown in Woodward Hall. Enemy HP and attack values are checked against `enemies.json` on startup.
- `items.json` and `enemies.json` are the item and enemy catalogs returned by their GET routes.
- `tests/` covers route contracts, data consistency, player-world isolation, combat outcomes, and end-to-end game flows.
- `ui/index.html` and `ui/game.css` form the M4 static scaffold. Screens use mock data and do not load `app.js`; `game.css` provides Grid/Flexbox layout, theme variables, dark mode, and focus styles.

Compared with the earlier API, player-specific routes now take `{username}` in the URL instead of a body/query field. Response keys follow the PRD casing (`currentLocation`, `chapelCredits`, `playerHp`, `combatActive`), combat reports an `outcome`, and collect converts each voucher into a credit instead of storing it in inventory. Room mutations now target the player's private room copy; the public map/catalog routes continue to return starting data.

## Prerequisites

- Python 3.8+
- pip package manager
- OpenSSL or mkcert for SSL certificate generation (for HTTPS)

## Setup

```bash
conda env create -f environment.yml
conda activate basic-fast-api-server
```

### Alternative: Python virtual environment

If Conda is unavailable, use Python 3.11 or later's built-in `venv` module:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install fastapi "uvicorn[standard]" pytest httpx
```

## Installation

1. Navigate to the backend directory:
```bash
cd backend/fastapi
```

2. Generate SSL certificates (required for HTTPS):
```bash
# Generate self-signed certificate using OpenSSL
openssl req -x509 -newkey rsa:4096 -keyout key.pem -out cert.pem -days 365 -nodes

# OR use mkcert for development (recommended)
mkcert -install
mkcert localhost
```

## Running the Server

### Development Mode (HTTP)
```bash
python main.py
```
Or:
```bash
uvicorn main:app --reload
```

### Production Mode (HTTPS with certificates)
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 \
    --ssl-keyfile key.pem \
    --ssl-certfile cert.pem \
    --reload
```

## API Endpoints

### Root
- `GET /` - Health check endpoint

**Response:**
```json
{
  "message": "OBU Campus Adventure API",
  "status": "running"
}
```

### Landmarks
- `GET /api/map/landmarks` - Get all landmarks in the game world
- `GET /api/map/landmark/{landmark_id}` - Get specific landmark details

Both routes return the original landmark JSON shape; the list route returns an array.

**Example Response:**
```json
{
  "id": "bison_hill",
  "name": "Bison Hill (The Hub)",
  "description": "The green center of campus...",
  "imageUrl": "/assets/bison_hill.jpg",
  "adjacentNodes": ["raley_chapel", "geiger_center"],
  "spawns": {
    "items": [],
    "enemy": null
  }
}
```

### Game Sessions
- `POST /api/game/start/{username}` - Start a new game session. The username is in the path; there is no request body.

**Response:**
```json
{
  "message": "Welcome to OBU Campus Adventure, player_name!",
  "location": {
    "landmark": {...},
    "items": [],
    "activeEnemy": null
  }
}
```

- `GET /api/game/session/{username}` - Get user's current session state

**Response:**
```json
{
  "inventory": [...],
  "hp": 100,
  "maxHp": 100,
  "chapelCredits": 0,
  "currentLocation": "bison_hill"
}
```

### Navigation
- `POST /api/map/move/{username}` - Move to an adjacent location

**Request:**
```json
{"destinationNode": "landmark_id"}
```

**Response:**
```json
{
  "roomName": "Raley Chapel",
  "description": "The tall spire...",
  "imageUrl": "/assets/raley_chapel.jpg",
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

### Combat
- `POST /api/combat/start/{username}` - Start combat with the enemy at the current location

**Response:**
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

- `POST /api/combat/turn/{username}` - Process a combat turn

**Request:**
```json
{"action": "attack|use_item|flee", "itemId": "optional_item_id"}
```

**Response:**
```json
{
  "combatActive": true,
  "playerDamageDealt": 15,
  "enemyDamageDealt": 8,
  "playerHp": 92,
  "enemyHp": 25,
  "outcome": "ongoing",
  "log": "You attacked! You dealt 15 damage. The enemy counters, dealing 8 damage."
}
```

- `POST /api/combat/end/{username}` - End current combat session

**Response:**
```json
{
  "message": "Combat ended."
}
```

### Items & Enemies
- `GET /api/items` - Get all available items in the game
- `GET /api/enemies` - Get all available enemies in the game
- `POST /api/items/collect/{username}` - Collect `{"itemIds": ["item_id"]}` from the current unguarded room
- `POST /api/items/use/{username}` - Use a consumable with `{"itemId": "item_id"}`
- `POST /api/items/drop/{username}` - Drop an owned item with `{"itemId": "item_id"}`
- `POST /api/game/graduate/{username}` - Graduate when at Thurmond Hall with 8 credits and the Diploma Application

Successful combat turn outcomes are `ongoing`, `victory`, `fled`, and `defeat`. Victory collects the player's room items and removes its enemy. Fleeing returns to the prior room, charges that enemy's `fleeCost`, and leaves the enemy in place. Defeat returns `playerHp: 0` in the combat response, then replaces the player's session with a fresh game.

## Data Files

The game uses the following JSON configuration files:

1. **landmarks.json** - Campus locations and their connections
   ```json
   [
     {
       "id": "bison_hill",
       "name": "Bison Hill (The Hub)",
       "description": "...",
       "imageUrl": "/assets/bison_hill.jpg",
       "adjacentNodes": ["raley_chapel", ...],
       "spawns": {"items": [], "enemy": null}
     }
   ]
   ```

2. **items.json** - Available items with properties
   ```json
   [
     {
       "itemId": "chapel_voucher",
       "name": "Chapel Credit Voucher",
       "type": "quest",
       "description": "...",
       "effectValue": 1
     }
   ]
   ```

3. **enemies.json** - Enemy definitions and combat stats
   ```json
   [
     {
       "enemyId": "procrastination_monster",
       "name": "Procrastination Monster",
       "hp": 40,
       "attack": 8,
       "description": "...",
       "weakness": null,
       "fleeCost": 10
     }
   ]
   ```

## Testing

### Running Tests

Install dependencies (already included in requirements.txt):
```bash
pip install -r requirements.txt
```

Run all tests:
```bash
pytest tests/ -v
```

Run specific test file:
```bash
pytest tests/test_main.py -v
```

Run with coverage:
```bash
pytest --cov=backend.fastapi --cov-report=html tests/
```

### Test Suite Overview

| File | Description |
|------|-------------|
| `test_main.py` | API endpoint tests (HTTP status codes, response structure) |
| `test_combat_engine.py` | Combat engine logic tests |
| `test_user_session.py` | User session management tests |
| `test_data_loading.py` | JSON data file validation and consistency tests |
| `test_integration.py` | End-to-end game flow integration tests |

### Test Categories

- **Smoke Tests**: Quick verification that core endpoints work (`pytest -m smoke`)
- **Integration Tests**: Verify multiple components working together (`pytest -m integration`)
- **Data Loading Tests**: Validate JSON configuration files (`test_data_loading.py`)

## Project Structure

```
backend/fastapi/
├── main.py                  # FastAPI application entry point
├── combat_engine.py         # Combat mechanics logic
├── user_session.py          # User session management
├── requirements.txt         # Python dependencies (including pytest)
├── pytest.ini               # Pytest configuration
├── README.md                # This file
├── landmarks.json           # Campus location definitions
├── items.json               # Game item definitions
├── enemies.json             # Enemy definitions
└── tests/
    ├── __init__.py
    ├── conftest.py          # Pytest fixtures and configuration
    ├── test_main.py         # API endpoint tests
    ├── test_combat_engine.py
    ├── test_user_session.py
    ├── test_data_loading.py
    └── test_integration.py  # Integration tests
```

## Development Notes

- The backend uses in-memory state storage (not persistent across restarts)
- All endpoints require a username parameter for session tracking
- Movement validation ensures players can only move to adjacent locations
- Combat tracks enemy HP and player damage separately for each session
- The system is designed to be called over HTTPS by the frontend

## API Design Decisions

1. **Username as Query Parameter**: Used for simpler URL patterns in the frontend
2. **In-Memory Storage**: Simplifies initial development without requiring a database
3. **Separation of Concerns**: Combat engine is separate from main application logic
4. **Pydantic Models**: Strong typing and automatic request/response validation

## Troubleshooting

### SSL Certificate Issues
- Ensure certificates are in the correct location when running with HTTPS
- Use `--ssl-certfile` and `--ssl-keyfile` flags to specify paths

### Port Already in Use
```bash
# Find process using port 8000
lsof -i :8000
# Kill it
kill <PID>
```

### Import Errors
Ensure you're running from the correct directory:
```bash
cd backend/fastapi
python main.py
```
