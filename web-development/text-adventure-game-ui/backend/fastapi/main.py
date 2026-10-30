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
    user_sessions,
)
from combat_engine import combats
import json
import os
from copy import deepcopy
from collections import Counter
import random

app = FastAPI(
    title="OBU Campus Adventure API",
    description="Backend API for OBU Campus Adventure Game",
)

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

# FR-RTE-FAST-01 - The root endpoint must return a status message 
# confirming the game engine is running.
# Just provide a return message for now
@app.get("/")
async def root():
    """Root endpoint to check if the API is running."""
    return {"message": "OBU Campus Adventure API", "status": "running"}

#FR-RTE-FAST-09 - Must initialize a new player session at Bison Hill for the given username and 
# return a welcome message plus the starting location's details.
@app.post("/api/game/start/{username}")
async def start_game(username: str):
    combats.pop(username, None)
    player = start_new_game(username)
    starting_location = landmarks_data["bison_hill"]
    starting_room = player["rooms"]["bison_hill"]
    return {
        "message": f"Welcome to OBU Campus Adventure, {username}!",
        "location": {
            "landmark": starting_location,
            "items": starting_room["spawns"]["items"],
            "activeEnemy": starting_room["spawns"]["enemy"],
        }
    }

# Must return the player's current inventory (with full item details), HP, max HP, chapel credits, 
# and current location, creating a default session if one does not yet exist.
@app.get("/api/game/session/{username}")
async def read_user_session(username: str):
    session = get_user_session(username)
    item_catalog = {item["itemId"]: item for item in items_data}
    inventory = [
        item_catalog[item_id]
        for item_id in session.get("inventory", [])
        if item_id in item_catalog
    ]
    return {
        "inventory": inventory,
        "hp": session.get("player_health", 0),
        "maxHp": session.get("max_health_points", 0),
        "chapelCredits": session.get("chapel_credits", 0),
        "currentLocation": session["current_location"],
    }

#FR PROG 02 - the graduation of the player 
@app.post("/api/game/graduate/{username}")
async def graduate(username: str):
    player = get_user_session(username)
    if (
        player.get("current_location") != "thurmond_hall"
        or player.get("chapel_credits", 0) < 8
        or "diploma_application" not in player.get("inventory", [])
    ):
        raise HTTPException(status_code=400, detail="Invalid Graduation Requirements")
    player["graduated"] = True
    return {
        "message": f"Congratulations, {username}! You graduated from OBU!",
        "graduated": True,
    }
        


#FR-RTE-FAST-02 - Must return the full list of 
# landmarks loaded from landmarks.json, including id, name, 
# description, image URL, adjacent nodes, and spawns.
@app.get("/api/map/landmarks")
async def get_landmarks():
    return list(landmarks_data.values())

# FR-RTE-FAST-11 - Must return the full catalog of items loaded from items.json.
@app.get("/api/items")
async def get_items():
    return items_data

# FR-RTE-FAST-10 - Must add each requested item id to the player's inventory (skipping duplicates), applying 
# special effects such as incrementing chapel credits for chapel_voucher.
def collect_item_rewards(player, item_ids):
    """Add unique inventory items and convert each voucher into one credit."""
    inventory = player.setdefault("inventory", [])
    for item_id in item_ids:
        if item_id == "chapel_voucher":
            player["chapel_credits"] = min(8, player.get("chapel_credits", 0) + 1)
            continue
        if item_id not in inventory:
            inventory.append(item_id)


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
@app.get("/api/game/session/{username}")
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
@app.post("/api/map/move/{username}")
async def move_player(username: str, payload: dict):
    destination_node = payload.get("destinationNode")
    if username in combats:
        raise HTTPException(status_code=400, detail="User in Combat")
    if not destination_node:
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
@app.post("/api/combat/start/{username}")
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
@app.post("/api/combat/turn/{username}")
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
        collect_item_rewards(player, reward_items)
        room["spawns"]["items"] = []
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
@app.post("/api/combat/end/{username}")
async def end_combat(username: str):
    if username not in combats:
        raise HTTPException(status_code=400, detail="Player not in Combat")
    combats.pop(username)
    return {"message": "Combat ended."}


# FR-RTE-FAST-09
@app.post("/api/game/start/{username}")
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
@app.post("/api/items/collect/{username}")
async def collect_items(username: str, payload: dict):
    item_ids = payload.get("itemIds")
    if not isinstance(item_ids, list) or not item_ids:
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

    collect_item_rewards(player, item_ids)
    room_items = room["spawns"]["items"]
    for item_id in item_ids:
        room_items.remove(item_id)

    item_label = "item" if len(item_ids) == 1 else "items"
    return {
        "message": f"Collected {len(item_ids)} {item_label}",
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
@app.post("/api/items/drop/{username}")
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
@app.post("/api/items/use/{username}")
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
@app.post("/api/game/graduate/{username}")
async def graduate(username: str):
    player = session(username)
    if (
        player["current_location"] != "thurmond_hall"
        or player["chapel_credits"] < 8
        or "diploma_application" not in player.get("inventory", [])
    ):
        raise HTTPException(status_code=400, detail="Invalid Graduation Requirements")

    player["graduated"] = True
    return {
        "message": f"Congratulations, {username}! You graduated from OBU!",
        "graduated": True,
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)