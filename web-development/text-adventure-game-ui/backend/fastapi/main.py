"""
OBU Campus Adventure - FastAPI Backend

This module implements the game server for the OBU Campus Adventure game.
It provides REST API endpoints for map navigation, combat mechanics,
and user session management.

Game data (landmarks, items, enemies) and requests/responses are all handled
as plain Python dictionaries and lists, loaded straight from JSON files.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from user_session import start_new_game, get_user_session
from combat_engine import combats
import json
import os
from copy import deepcopy

# Import local modules
# from user_session import get_user_session, start_new_game, user_sessions
# import combat_engine

# Initialize the FastAPI app
app = FastAPI(title="OBU Campus Adventure API",
              description="Backend API for OBU Campus Adventure Game")

# Global state - each of these is a dict keyed by id, holding plain dicts of data
landmarks_data = {}
items_data = {}
enemies_data = {}

# Load data files
def load_json_file(filename):
    filepath = os.path.join(os.path.dirname(__file__), filename)
    with open(filepath, "r") as file:
        json_data = json.load(file)
    return json_data

# Getting the information for all of the different json Files
def initialize_data():
    global landmarks_data, items_data, enemies_data
    landmarks_data = {
        landmark["id"]: landmark
        for landmark in load_json_file("landmarks.json")
    }
    items_data = load_json_file("items.json")
    enemies_data = load_json_file("enemies.json")
    return

# Initialize data on startup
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
@app.post("/api/game/start")
async def start_game(payload: dict):
    username = payload.get("username")
    if not username:
        raise HTTPException(status_code=400, detail="Invalid or missing username")
    player = start_new_game(username)
    starting_location = landmarks_data["bison_hill"]
    return {
        "message": f"Welcome to OBU Campus Adventure, {username}!",
        "location": {
        "landmark": starting_location,
        "items": starting_location["spawns"]["items"],
        "activeEnemy": starting_location["spawns"]["enemy"]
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
        "username": username,
        "current_location": session["current_location"],
        "inventory": inventory,
        "hp": session.get("player_health", 0),
        "max_hp": session.get("max_health_points", 0),
        "chapel_credits": session.get("chapel_credits", 0),
    }

#FR PROG 02 - the graduation of the player 
@app.post("/api/game/graduate")
async def graduate(payload:dict):
    username = payload.get("username")
    if not username:
            raise HTTPException(status_code=400, detail="Invalid or missing username")
    player = get_user_session(username)
    chapel_credits = player.get("chapel_credits")
    current_location = player.get("current_location")
    graduation_request = payload.get("action")

    if current_location == "thurmond_hall" and chapel_credits >= 8 and graduation_request == "Graduate":
        return {
            "player": player,
            "chapel_credits": chapel_credits,
            "current_location": current_location,
            "action_request": graduation_request,
            "graduation_status": "Graduated"
        }
    else:
        raise HTTPException(status_code=400, detail="Invalid Graduation Requirements")
        


#FR-RTE-FAST-02 - Must return the full list of 
# landmarks loaded from landmarks.json, including id, name, 
# description, image URL, adjacent nodes, and spawns.
@app.get("/api/map/landmarks")
async def get_landmarks():
    return { "status": 200, "landmarks": landmarks_data }

# FR-RTE-FAST-11 - Must return the full catalog of items loaded from items.json.
@app.get("/api/items")
async def get_items():
    return { "status": 200, "items": items_data }

# FR-RTE-FAST-10 - Must add each requested item id to the player's inventory (skipping duplicates), applying 
# special effects such as incrementing chapel credits for chapel_voucher.
def collect_item_rewards(player, item_ids):
    inventory = player.setdefault("inventory", [])
    for item_id in item_ids:
        if item_id in inventory:
            continue

        inventory.append(item_id)
        if item_id == "chapel_voucher":
            player["chapel_credits"] = player.get("chapel_credits", 0) + 1


# FR Fast 10 Must add each requested item id to the player's inventory (skipping duplicates), 
# applying special effects such as incrementing chapel credits for chapel_voucher.
@app.post("/api/items/collect")
async def collect_items(payload: dict):
    username = payload.get("username")
    if not username:
        raise HTTPException(status_code=400, detail="Invalid or missing username")

    item_ids = payload.get("item_ids")
    if not isinstance(item_ids, list) or not item_ids:
        raise HTTPException(status_code=400, detail="Invalid or missing item_ids")

    player = get_user_session(username)
    valid_item_ids = {item["itemId"] for item in items_data}

    for item_id in item_ids:
        if item_id not in valid_item_ids:
            raise HTTPException(status_code=400, detail=f"Item not found: {item_id}")

    collect_item_rewards(player, item_ids)

    return {
        "status": 200,
        "username": username,
        "inventory": player["inventory"],
        "chapel_credits": player.get("chapel_credits", 0),
    }

# Allows the User to drop an item 
@app.post("/api/items/drop")
async def drop_item(payload: dict):
    username = payload.get("username")
    item_id = payload.get("item_id")

    if not username:
        raise HTTPException(status_code=400, detail="Invalid or missing username")
    if not item_id:
        raise HTTPException(status_code=400, detail="Invalid or missing item_id")

    player = get_user_session(username)
    inventory = player.get("inventory", [])
    if item_id not in inventory:
        raise HTTPException(status_code=400, detail="Item not in inventory")

    inventory.remove(item_id)

    current_location = player.get("current_location")
    room = landmarks_data.get(current_location)
    if room is None:
        raise HTTPException(status_code=400, detail="Current location not found")

    room.setdefault("spawns", {}).setdefault("items", []).append(item_id)
    return {
        "status": 200,
        "username": username,
        "item_id": item_id,
        "current_location": current_location,
        "room_items": room["spawns"]["items"],
    }
   
# FR-RTE-FAST-12 - Must return the full catalog of enemies loaded from enemies.json.
@app.get("/api/enemies")
async def get_enemies():
    return {"status": 200, "enemies": enemies_data }

# Select One Landmark and display that Data
@app.get("/api/map/landmark/{landmark_id}")
async def get_landmark_by_id(landmark_id: str):
    if landmark_id not in landmarks_data:
        raise HTTPException(status_code=404, detail="Landmark not found")
    return {
        "status": 200,
        "landmark": landmarks_data[landmark_id]
    }

# FR-RTE-FAST-05 Player move to a certain place 
@app.post("/api/game/move")
@app.post("/api/map/move") #POST is used to send or submit data to the server
async def move_player(payload: dict): # payload is the data package being sent in the json form here 
    username = payload.get("username") # retirieving the username from the request from the client 
    destination_node = payload.get("destinationNode") # retrieving the Destination/Location

    if not username:
        raise HTTPException(status_code=400, detail="Username or Destination are required")

    if username in combats:
            raise HTTPException(status_code=400, detail= "User in Combat")

    if not destination_node: # if what the user enters is not either of these things:
        raise HTTPException(status_code= 400, detail= "Username or Destination are required") # return the status 400 

    if destination_node not in landmarks_data:
        raise HTTPException(status_code=404, detail="Destination not found")

    player = get_user_session(username) # the player name will be in the user_session as the username 
    current_location = player.get("current_location") 
    current_room = landmarks_data.get(current_location)

# if the player is not in current room 
    if not current_room: 
        raise HTTPException(status_code=400, detail= "Player is not in valid location")

    if destination_node not in current_room.get("adjacentNodes", []): # Look at current room, get adjacent rooms, check if the requested room is in that list 
        raise HTTPException(status_code=400, detail= "Destination is not adjacent to players current location")

    player["previous_location"] = current_location
    player["current_location"] = destination_node # if the place the user selects is valid, than the player moves 

    destination_room = landmarks_data[destination_node] # Because the move is valid, return the details about the location

    return{
        "status": 200,
        "current_location": destination_node,
        "room": destination_room,
        "items": destination_room.get("spawns", {}).get("items",[]),
        "active_enemy": destination_room.get("spawns", {}).get("enemy")
    }

# FR-RTE-FAST-06 - Must start a combat session against the enemy at the player's current location, 
# returning 400 if combat is already active or no enemy is present.
@app.post("/api/combat/start") 
async def start_combat(payload:dict): #get the information from the json body (payload). this payload should be a dictionary (:dict)
    username = payload.get("username") #get the information about the username from the json file 
    if not username:
        raise HTTPException(status_code=400, detail="Invalid Username")
    if username in combats:
        raise HTTPException(status_code=400, detail="Combat is already active")
    player = get_user_session(username)
    current_location = player.get("current_location") # Looks inside the player dictionary (line130) and "get"s the value under "current_location"
    current_room = landmarks_data.get(current_location)# uses the location_id to find the location details 
    if current_room is None:
        raise HTTPException(status_code=400, detail="Current location not found")
    enemy = current_room.get("spawns", {}).get("enemy")
    if not enemy:
        raise HTTPException(status_code=400, detail="No enemy is present at this location")
    enemy = deepcopy(enemy)
    combats[username] = {
        "enemy": enemy,
        "location": current_location,
        "previous_location": player.get("previous_location", "bison_hill")
    }
    return{
        "status":200,
        "username": username,
        "location": current_location,
        "enemy": enemy,
        "combat_active": True
    }

#FR-RTE-FAST-07 - Must process one combat action (attack, use_item, or flee) against the active combat, 
# applying item-collection/chapel-credit rewards on 
# victory, and return 400 for an invalid action, a missing/unowned item, or no active combat.
@app.post("/api/combat/turn") #FR-RTE-FAST-07 - Must process one combat action (attack, use_item, or flee) against the active combat, applying item-collection/chapel-credit rewards on victory, and return 400 for an invalid action, a missing/unowned item, or no active combat.
async def combat_action(payload:dict):
    username = payload.get("username")
    action = payload.get("action")
    if not username:
        raise HTTPException(status_code=400, detail="Invalid or missing username")
    if action not in ["attack", "use_item", "flee"]:
        raise HTTPException(status_code=400, detail="Invalid action")
    combat = combats.get(username) #gets the enemey and the current location
    if combat is None:
        raise HTTPException(status_code=400, detail="No active Combat")
    
    if action == "attack":
        player_session = get_user_session(username)
        player_health = player_session.get("player_health")
        enemy = combat.get("enemy")
        enemy_health = enemy.get("hp")
        player_attack_damage = player_session.get("player_attack_damage")
        enemy["hp"] = enemy_health - player_attack_damage
        if enemy["hp"] <=0:
            location = landmarks_data.get(combat["location"]) # where did the battle take place?
            if location is None:
                raise HTTPException(status_code=400, detail="Combat location not found")
            reward_items = location.get("spawns", {}).get("items", []) #location.get("spawns", {}) looks for the location’s spawn information..get("items", []) gets the item list.The empty list is a fallback if no items are spawned.
            collect_item_rewards(player_session, reward_items)
            combats.pop(username)
            return {
                "status": 200,
                "username": username,
                "action": action,
                "enemy_health": 0,
                "player_health": player_session["player_health"],
                "rewards": reward_items,
                "combat_active": False,
                "message": "Enemy defeated"
            }
        enemy_attack_damage = enemy.get("attack")
        player_session["player_health"] = player_health - enemy_attack_damage
        if player_session["player_health"] <= 0:
            player_session["current_location"] = "bison_hill"
            player_session["inventory"] = []
            player_session["player_health"] = player_session.get("max_health_points", 100)
            combats.pop(username)
            return {
                "status": 200,
                "username": username,
                "action": action,
                "enemy_health": enemy["hp"],
                "player_health": player_session["player_health"],
                "combat_active": False,
                "message": "Player defeated. State reset to Bison Hill."
            }
        return{
            "status": 200,
            "username": username,
            "action": action,
            "enemy_health": enemy["hp"],
            "player_health": player_session["player_health"],
            "combat_active": True,
            "message": "Attack Processed"
        }
    
    if action == "use_item":
        item_id = payload.get("item_id") or payload.get("targetItemId")
        if not item_id:
            raise HTTPException(status_code=400, detail="Missing item_id")
        player = get_user_session(username)
        inventory = player.get("inventory", [])
        if item_id not in inventory:
            raise HTTPException(status_code=400, detail="Item not in inventory")
        item = None
        for available_item in items_data:
            if available_item.get("itemId") == item_id:
                item = available_item
                break
        if item is None:
            raise HTTPException(status_code=400, detail="Item not found")
        if item.get("type") == "consumable":
            player["player_health"] = min(
                player.get("max_health_points", 100),
                player.get("player_health", 0) + item.get("effectValue", 0)
            )
            inventory.remove(item_id)
        return {
            "status": 200,
            "username": username,
            "action": action,
            "player_health": player["player_health"],
            "combat_active": True,
            "message": "Item used",
        }

    if action == "flee":
        player = get_user_session(username)
        flee_cost = combat.get("enemy", {}).get("fleeCost", 10)
        player["player_health"] = max(0, player.get("player_health", 0) - flee_cost)
        player["current_location"] = combat.get("previous_location", "bison_hill")
        combats.pop(username)
        if player["player_health"] <= 0:
            player["current_location"] = "bison_hill"
            player["inventory"] = []
            player["player_health"] = player.get("max_health_points", 100)
            return {
                "status": 200,
                "username": username,
                "action": action,
                "player_health": player["player_health"],
                "current_location": player["current_location"],
                "combat_active": False,
                "message": "Player defeated. State reset to Bison Hill."
            }
        return{
            "status": 200,
            "username": username,
            "action": action,
            "player_health": player["player_health"],
            "current_location": player["current_location"],
            "combat_active": False,
            "message": "Fleeing fight"
        }


#FR-RTE-FAST-08	Must terminate the player's active combat session, returning a 400 error if no combat is active.
@app.post("/api/combat/end")
async def end_combat(payload: dict):
    username = payload.get("username")
    if not username:
        raise HTTPException(status_code=400, detail="Invalid or missing username")

    player = get_user_session(username)
    if username not in combats:
        raise HTTPException(status_code=400, detail="Player not in Combat")

    combats.pop(username)
    return {
        "status": 200,
        "username": username,
        "combat_active": False,
        "message": "Combat Ended",
        "player": player,
    }
        

if __name__ == "__main__":
    import uvicorn 
    uvicorn.run(app, host="0.0.0.0", port=8000)

