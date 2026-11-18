"""
OBU Campus Adventure - FastAPI Backend

Game data (landmarks, items, enemies) and requests/responses are all handled
as plain Python dictionaries and lists, loaded straight from JSON files.

Session state uses snake_case keys internally (current_location, player_health,
chapel_credits). JSON responses use camelCase per PRD 7.5.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from user_session import (
    configure_landmarks,
    get_user_session,
    start_new_game,
)
from combat_engine import combats
import json
import os
from copy import deepcopy
from collections import Counter
import random

from fastapi import Body, Depends, FastAPI, Header, HTTPException
from dotenv import load_dotenv
from jose import JWTError, jwt
import os

app = FastAPI(
    title="OBU Campus Adventure API",
    description="Backend API for OBU Campus Adventure Game",
)

# The secret that signs tokens. It must match JWT_SECRET in the Node.js
# service's .env, or every token Node hands out will fail here.
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))
JWT_SECRET = os.environ.get("JWT_SECRET")
if not JWT_SECRET:
    raise RuntimeError(
        "JWT_SECRET is not set. Copy .env.example to .env and paste in the same "
        "JWT_SECRET as backend/node/.env."
    )

def require_player(username: str, authorization: str = Header(default="")):
    """FR-AUTH-05: allow the request only if it carries a valid JWT for {username}."""
    
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Valid authentication token required")
    token = authorization[len("Bearer "):]
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
    except JWTError:
        raise HTTPException(status_code=401, detail="Valid authentication token required")
    if payload.get("username") != username:
        raise HTTPException(status_code=401, detail="Valid authentication token required")

# Add to a route as dependencies=PLAYER_ONLY to protect it
PLAYER_ONLY = [Depends(require_player)]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

landmarks_data = {}
items_data = {}
enemies_data = {}


# ---------------------------------------------------------------------------
# Session key normalization
# ---------------------------------------------------------------------------
# user_session.create_user_state builds camelCase keys. The test suite and the
# rest of this module use snake_case. Migrate once per fetch and drop the
# legacy key so there is never more than one source of truth for a value.
LEGACY_KEYS = {
    "current_location": "currentLocation",
    "player_health": "playerHp",
    "chapel_credits": "chapelCredits",
}


def normalize_session(player):
    for canonical, legacy in LEGACY_KEYS.items():
        if legacy in player:
            value = player.pop(legacy)
            if canonical not in player:
                player[canonical] = value
    player.setdefault("current_location", "bison_hill")
    player.setdefault("previous_location", "bison_hill")
    player.setdefault("player_health", 100)
    player.setdefault("chapel_credits", 0)
    player.setdefault("inventory", [])
    return player


def session(username):
    """Fetch a player session with normalized keys."""
    return normalize_session(get_user_session(username))


def reset_session(username):
    """Start a brand new game and normalize it immediately."""
    return normalize_session(start_new_game(username))


def get_max_hp(player):
    """Max HP is read-only, so reading either spelling is safe."""
    return player.get("max_health_points", player.get("maxHp", 100))


def load_json_file(filename):
    filepath = os.path.join(os.path.dirname(__file__), filename)
    with open(filepath, "r") as file:
        json_data = json.load(file)
    return json_data


def initialize_data():
    global landmarks_data, items_data, enemies_data
    landmarks_data = {
        landmark["id"]: landmark
        for landmark in load_json_file("landmarks.json")
    }
    items_data = load_json_file("items.json")
    enemies_data = load_json_file("enemies.json")
    enemy_catalog = {enemy["enemyId"]: enemy for enemy in enemies_data}
    for landmark in landmarks_data.values():
        enemy = landmark.get("spawns", {}).get("enemy")
        if enemy is None:
            continue
        catalog_enemy = enemy_catalog.get(enemy.get("enemyId"))
        if catalog_enemy is None:
            raise ValueError(
                f"Unknown enemy in landmark {landmark['id']}: {enemy.get('enemyId')}"
            )
        for stat in ("hp", "attack"):
            if enemy.get(stat) != catalog_enemy.get(stat):
                raise ValueError(
                    f"{landmark['id']} enemy {stat} must match enemies.json"
                )
    configure_landmarks(landmarks_data)
    return


initialize_data()

def collect_item_rewards(player, item_ids):
    """Collect vouchers and unique inventory items; return the items taken."""
    inventory = player.setdefault("inventory", [])
    collected_item_ids = []
    for item_id in item_ids:
        if item_id == "chapel_voucher":
            player["chapel_credits"] = min(8, player.get("chapel_credits", 0) + 1)
            collected_item_ids.append(item_id)
            continue
        if item_id not in inventory:
            inventory.append(item_id)
            collected_item_ids.append(item_id)
    return collected_item_ids


# FR-RTE-FAST-01
@app.get("/")
async def root():
    """Root endpoint to check if the API is running."""
    return {"message": "OBU Campus Adventure API", "status": "running"}


# FR-RTE-FAST-02
@app.get("/api/map/landmarks")
async def get_landmarks():
    return list(landmarks_data.values())


# FR-RTE-FAST-03
@app.get("/api/map/landmark/{landmark_id}")
async def get_landmark_by_id(landmark_id: str):
    if landmark_id not in landmarks_data:
        raise HTTPException(status_code=404, detail="Landmark not found")
    return landmarks_data[landmark_id]


# FR-RTE-FAST-04
@app.get("/api/game/session/{username}", dependencies=PLAYER_ONLY)
async def read_user_session(username: str):
    player = session(username)
    item_catalog = {item["itemId"]: item for item in items_data}
    inventory = [
        item_catalog[item_id]
        for item_id in player.get("inventory", [])
        if item_id in item_catalog
    ]
    return {
        "inventory": inventory,
        "hp": player["player_health"],
        "maxHp": get_max_hp(player),
        "chapelCredits": player["chapel_credits"],
        "currentLocation": player["current_location"],
    }


# FR-RTE-FAST-05
@app.post("/api/map/move/{username}", dependencies=PLAYER_ONLY)
async def move_player(username: str, payload: dict):
    destination_node = payload.get("destinationNode")
    if username in combats:
        raise HTTPException(status_code=400, detail="User in Combat")
    if not isinstance(destination_node, str) or not destination_node:
        raise HTTPException(status_code=400, detail="destinationNode is required")
    if destination_node not in landmarks_data:
        raise HTTPException(status_code=404, detail="Destination not found")

    player = session(username)
    current_location = player["current_location"]
    current_room = player["rooms"].get(current_location)
    if current_room is None:
        raise HTTPException(status_code=400, detail="Player is not in valid location")
    if destination_node not in current_room.get("adjacentNodes", []):
        raise HTTPException(
            status_code=400,
            detail=f"Cannot move directly from {current_location} to {destination_node}",
        )

    player["previous_location"] = current_location
    player["current_location"] = destination_node
    room_template = landmarks_data[destination_node]
    destination_room = player["rooms"][destination_node]

    return {
        "roomName": room_template["name"],
        "description": room_template["description"],
        "imageUrl": room_template.get("imageUrl"),
        "adjacentRooms": room_template.get("adjacentNodes", []),
        "items": destination_room["spawns"]["items"],
        "activeEnemy": destination_room["spawns"]["enemy"],
    }


# FR-RTE-FAST-06
@app.post("/api/combat/start/{username}", dependencies=PLAYER_ONLY)
async def start_combat(username: str):
    if username in combats:
        raise HTTPException(status_code=400, detail="Combat is already active")
    player = session(username)
    current_location = player["current_location"]
    current_room = player["rooms"].get(current_location)
    if current_room is None:
        raise HTTPException(status_code=400, detail="Current location not found")
    room_enemy = current_room.get("spawns", {}).get("enemy")
    if room_enemy is None:
        raise HTTPException(status_code=400, detail="No enemy is present at this location")
    enemy = next(
        (entry for entry in enemies_data if entry["enemyId"] == room_enemy["enemyId"]),
        None,
    )
    if enemy is None:
        raise HTTPException(status_code=400, detail="Enemy is not in the enemy catalog")
    enemy = deepcopy(enemy)
    combats[username] = {
        "enemy": enemy,
        "location": current_location,
        "previous_location": player.get("previous_location", "bison_hill"),
    }
    return {
        "combatActive": True,
        "playerDamageDealt": 0,
        "enemyDamageDealt": 0,
        "playerHp": player["player_health"],
        "enemyHp": enemy["hp"],
        "outcome": "ongoing",
        "log": f"Combat started with {enemy['name']}!",
    }


# FR-RTE-FAST-07 and FR-CMB-06
@app.post("/api/combat/turn/{username}", dependencies=PLAYER_ONLY)
async def combat_action(username: str, payload: dict):
    action = payload.get("action")
    if action not in ("attack", "use_item", "flee"):
        raise HTTPException(status_code=400, detail="Invalid action")
    combat = combats.get(username)
    if combat is None:
        raise HTTPException(status_code=400, detail="No active Combat")

    player = session(username)
    enemy = combat["enemy"]
    enemy_name = enemy["name"]
    max_hp = get_max_hp(player)
    player_damage = 0
    enemy_damage = 0
    action_log = ""

    # ----- flee -----
    if action == "flee":
        flee_cost = enemy.get("fleeCost", 10)
        player["player_health"] = max(0, player["player_health"] - flee_cost)
        player["current_location"] = combat["previous_location"]
        combats.pop(username, None)
        if player["player_health"] == 0:
            reset_session(username)
            return {
                "combatActive": False,
                "playerDamageDealt": 0,
                "enemyDamageDealt": 0,
                "playerHp": 0,
                "enemyHp": enemy["hp"],
                "outcome": "defeat",
                "log": "You ran out of HP while fleeing. A new game has started.",
            }
        return {
            "combatActive": False,
            "playerDamageDealt": 0,
            "enemyDamageDealt": 0,
            "playerHp": player["player_health"],
            "enemyHp": enemy["hp"],
            "outcome": "fled",
            "log": f"You fled to {player['current_location']} and lost {flee_cost} HP.",
        }

    base_damage = player.get("player_attack_damage", random.randint(10, 20))

    # ----- attack -----
    if action == "attack":
        player_damage = min(base_damage, enemy["hp"])
        enemy["hp"] = max(0, enemy["hp"] - player_damage)
        action_log = f"You dealt {player_damage} damage to {enemy_name}."

    # ----- use_item -----
    else:
        item_id = payload.get("itemId")
        if not item_id:
            raise HTTPException(status_code=400, detail="Missing itemId")
        inventory = player.get("inventory", [])
        if item_id not in inventory:
            raise HTTPException(status_code=400, detail="Item not in inventory")
        item = next((entry for entry in items_data if entry["itemId"] == item_id), None)
        if item is None:
            raise HTTPException(status_code=400, detail="Item not found")

        if enemy.get("weakness") == item_id:
            bonus_damage = item.get("effectValue", 0)
            player_damage = min(base_damage + bonus_damage, enemy["hp"])
            enemy["hp"] = max(0, enemy["hp"] - player_damage)
            action_log = (
                f"You used {item['name']} against {enemy_name}, "
                f"dealing {player_damage} damage."
            )
        elif item.get("type") == "consumable":
            previous_hp = player["player_health"]
            player["player_health"] = min(
                max_hp, previous_hp + item.get("effectValue", 0)
            )
            restored_hp = player["player_health"] - previous_hp
            inventory.remove(item_id)
            player_damage = 0
            action_log = f"You used {item['name']} and restored {restored_hp} HP."
        else:
            raise HTTPException(status_code=400, detail="Item cannot be used in combat")

    # ----- enemy defeated -----
    if enemy["hp"] == 0:
        room = player["rooms"][combat["location"]]
        reward_items = list(room.get("spawns", {}).get("items", []))
        collected_item_ids = collect_item_rewards(player, reward_items)
        room_items = room["spawns"]["items"]
        for item_id in collected_item_ids:
            room_items.remove(item_id)
        room["spawns"]["enemy"] = None
        combats.pop(username, None)
        return {
            "combatActive": False,
            "playerDamageDealt": player_damage,
            "enemyDamageDealt": 0,
            "playerHp": player["player_health"],
            "enemyHp": 0,
            "outcome": "victory",
            "log": f"{action_log} {enemy_name} was defeated and room rewards were collected.",
        }

    # ----- enemy counterattack -----
    defense = 0
    for inventory_id in player.get("inventory", []):
        inv_item = next(
            (entry for entry in items_data if entry["itemId"] == inventory_id), None
        )
        if inv_item is None:
            continue
        if inventory_id == "graduation_gown":
            defense += inv_item.get("effectValue", 0)
        elif inventory_id == "bison_pass" and enemy["enemyId"] == "parking_ticket_enforcer":
            defense += inv_item.get("effectValue", 0)

    incoming_damage = max(1, enemy.get("attack", 0) - defense)
    enemy_damage = min(player["player_health"], incoming_damage)
    player["player_health"] = max(0, player["player_health"] - incoming_damage)

    if player["player_health"] == 0:
        combats.pop(username, None)
        reset_session(username)
        return {
            "combatActive": False,
            "playerDamageDealt": player_damage,
            "enemyDamageDealt": enemy_damage,
            "playerHp": 0,
            "enemyHp": enemy["hp"],
            "outcome": "defeat",
            "log": f"{action_log} You were defeated. A new game has started.",
        }

    return {
        "combatActive": True,
        "playerDamageDealt": player_damage,
        "enemyDamageDealt": enemy_damage,
        "playerHp": player["player_health"],
        "enemyHp": enemy["hp"],
        "outcome": "ongoing",
        "log": f"{action_log} {enemy_name} counterattacked for {enemy_damage} damage.",
    }


# FR-RTE-FAST-08
@app.post("/api/combat/end/{username}", dependencies=PLAYER_ONLY)
async def end_combat(username: str):
    if username not in combats:
        raise HTTPException(status_code=400, detail="Player not in Combat")
    combats.pop(username)
    return {"message": "Combat ended."}


# FR-RTE-FAST-09
@app.post("/api/game/start/{username}", dependencies=PLAYER_ONLY)
async def start_game(username: str):
    combats.pop(username, None)
    player = reset_session(username)
    starting_location = landmarks_data["bison_hill"]
    starting_room = player["rooms"]["bison_hill"]
    return {
        "message": f"Welcome to OBU Campus Adventure, {username}!",
        "location": {
            "landmark": starting_location,
            "items": starting_room["spawns"]["items"],
            "activeEnemy": starting_room["spawns"]["enemy"],
        },
    }


# FR-RTE-FAST-10
@app.post("/api/items/collect/{username}", dependencies=PLAYER_ONLY)
async def collect_items(username: str, payload: dict):
    item_ids = payload.get("itemIds")
    if (
        not isinstance(item_ids, list)
        or not item_ids
        or any(not isinstance(item_id, str) for item_id in item_ids)
    ):
        raise HTTPException(status_code=400, detail="Invalid or missing itemIds")

    player = session(username)
    room = player["rooms"].get(player["current_location"])
    if room is None:
        raise HTTPException(status_code=400, detail="Current location not found")
    if username in combats or room.get("spawns", {}).get("enemy") is not None:
        raise HTTPException(status_code=400, detail="An enemy is guarding the room")

    valid_item_ids = {item["itemId"] for item in items_data}
    room_item_counts = Counter(room.get("spawns", {}).get("items", []))
    requested_item_counts = Counter(item_ids)
    for item_id in item_ids:
        if item_id not in valid_item_ids:
            raise HTTPException(status_code=400, detail=f"Item not found: {item_id}")
    for item_id, requested_count in requested_item_counts.items():
        if requested_count > room_item_counts[item_id]:
            raise HTTPException(
                status_code=400, detail=f"Item is not in this room: {item_id}"
            )

    collected_item_ids = collect_item_rewards(player, item_ids)
    room_items = room["spawns"]["items"]
    for item_id in collected_item_ids:
        room_items.remove(item_id)

    item_label = "item" if len(collected_item_ids) == 1 else "items"
    return {
        "message": f"Collected {len(collected_item_ids)} {item_label}",
        "inventoryCount": len(player["inventory"]),
        "chapelCredits": player["chapel_credits"],
    }


# FR-RTE-FAST-11
@app.get("/api/items")
async def get_items():
    return items_data


# FR-RTE-FAST-12
@app.get("/api/enemies")
async def get_enemies():
    return enemies_data


# FR-RTE-FAST-13
@app.post("/api/items/drop/{username}", dependencies=PLAYER_ONLY)
async def drop_item(username: str, payload: dict):
    item_id = payload.get("itemId")
    if not item_id:
        raise HTTPException(status_code=400, detail="Invalid or missing itemId")
    if username in combats:
        raise HTTPException(status_code=400, detail="Cannot drop items during combat")

    player = session(username)
    inventory = player.get("inventory", [])
    if item_id not in inventory:
        raise HTTPException(status_code=400, detail="Item not in inventory")

    room = player["rooms"].get(player["current_location"])
    if room is None:
        raise HTTPException(status_code=400, detail="Current location not found")

    inventory.remove(item_id)
    room.setdefault("spawns", {}).setdefault("items", []).append(item_id)
    item = next(entry for entry in items_data if entry["itemId"] == item_id)
    return {
        "message": f"You dropped {item['name']}.",
        "inventoryCount": len(inventory),
        "roomItems": room["spawns"]["items"],
    }


# FR-RTE-FAST-14 - works outside and during combat (no counterattack)
@app.post("/api/items/use/{username}", dependencies=PLAYER_ONLY)
async def use_item(username: str, payload: dict):
    item_id = payload.get("itemId")
    if not item_id:
        raise HTTPException(status_code=400, detail="Invalid or missing itemId")

    player = session(username)
    inventory = player.get("inventory", [])
    if item_id not in inventory:
        raise HTTPException(status_code=400, detail="Item not in inventory")

    item = next((entry for entry in items_data if entry["itemId"] == item_id), None)
    if item is None or item.get("type") != "consumable":
        raise HTTPException(status_code=400, detail="Item cannot be used")

    previous_hp = player["player_health"]
    player["player_health"] = min(
        get_max_hp(player), previous_hp + item.get("effectValue", 0)
    )
    restored_hp = player["player_health"] - previous_hp
    inventory.remove(item_id)

    return {
        "message": f"You used {item['name']}. HP +{restored_hp}.",
        "hp": player["player_health"],
        "inventoryCount": len(inventory),
    }


# FR-RTE-FAST-15 and FR-PROG-02
@app.post("/api/game/graduate/{username}", dependencies=PLAYER_ONLY)
async def graduate(username: str):
    player = session(username)
    if player["current_location"] != "thurmond_hall":
        raise HTTPException(
            status_code=400,
            detail="You must be at Thurmond Hall to graduate.",
        )
    if player["chapel_credits"] < 8:
        raise HTTPException(
            status_code=400,
            detail="You need 8 Chapel Credits to graduate.",
        )
    if "diploma_application" not in player.get("inventory", []):
        raise HTTPException(
            status_code=400,
            detail="You need the Diploma Application to graduate.",
        )

    player["graduated"] = True
    return {
        "message": f"Congratulations, {username}! You graduated from OBU!",
        "graduated": True,
    }


if __name__ == "__main__":
    from pathlib import Path

    import uvicorn

    cert_dir = Path(__file__).parent / "certs"
    cert_file = cert_dir / "localhost.pem"
    key_file = cert_dir / "localhost-key.pem"
    cert_exists = cert_file.is_file()
    key_exists = key_file.is_file()
    if cert_exists != key_exists:
        raise SystemExit(
            "Only one HTTPS certificate file exists. Generate both files using "
            "the Local HTTPS Setup instructions in backend/fastapi/README.md."
        )

    if cert_exists:
        print("Starting FastAPI with HTTPS at https://localhost:8000")
    else:
        print(
            "HTTPS certificates not found; starting in HTTP mode at "
            "http://localhost:8000. Follow backend/fastapi/README.md to enable HTTPS."
        )

    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000,
        ssl_certfile=str(cert_file) if cert_exists else None,
        ssl_keyfile=str(key_file) if key_exists else None,
    )