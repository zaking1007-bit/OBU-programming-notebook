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
from user_session import get_user_session
from combat_engine import combats
import json
import os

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

#FR-RTE-FAST-02 - Must return the full list of 
# landmarks loaded from landmarks.json, including id, name, 
# description, image URL, adjacent nodes, and spawns.
@app.get("/api/map/landmarks")
async def get_landmarks():
    return { "status": 200, "landmarks": landmarks_data }

# FR-RTE-FAST-11 - Must return the full catalog of items loaded from items.json.
@app.get("/api/map/items")
async def get_items():
    return { "status": 200, "items": items_data }

# FR-RTE-FAST-12 - Must return the full catalog of enemies loaded from enemies.json.
@app.get("/api/map/enemies")
async def get_enemies():
    return {"status": 200, "enemies": enemies_data }

# Select One Landmark and display that Data
@app.get("/api/map/landmarks/{landmark_id}")
async def get_landmark_by_id(landmark_id: str):
    if landmark_id not in landmarks_data:
        raise HTTPException(status_code=404, detail="Landmark not found")
    return {
        "status": 200,
        "landmarks": landmarks_data[landmark_id]
    }

# FR-RTE-FAST-05 Player move to a certain place 
@app.post("/api/map/move") #POST is used to send or submit data to the server
async def move_player(payload: dict): # payload is the data package being sent in json form here 
    username = payload.get("username") # retirieving the username from the request from the client 
    destination_node = payload.get("destinationNode") # retrieving the Destination/Location

    if not username or not destination_node: # if what the user enters is not either of these things:
        raise HTTPException(status_code= 400, detail= "Username or Destination are required") # return the status 400 

    if destination_node not in landmarks_data:
        raise HTTPException(status_code=404, detail="Destination not found")

    player = get_user_session(username) # the player name will be in the user_session as the username 
    current_location = player.get("current_location") 
    current_room = landmarks_data.get(current_location)


    if not current_room: 
        raise HTTPException(status_code=400, detail= "Player is not in valid location")

    if destination_node not in current_room.get("adjacentNodes", []): # Look at current room, get adjacent rooms, check if the requested room is in that list 
        raise HTTPException(status_code=400, detail= "Destination is not adjacent to players current location")

    player["current_location"] = destination_node # if the place the user selects is valid, than the player moves 

    destination_room = landmarks_data[destination_node] # Because the move is valid, return the details about the location

    return{
        "status": 200,
        "current_location": destination_node,
        "room": destination_room,
        "items": destination_room.get("spawns", {}).get("items",[]),
        "active_enemy": destination_room.get("spawns", {}).get("enemy")
    }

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
    combats[username] = {
        "enemy": enemy,
        "location": current_location
    }
    return{
        "status":200,
        "username": username,
        "location": current_location,
        "enemy": enemy,
        "combat_active": True
    }

        





if __name__ == "__main__":
    import uvicorn 
    uvicorn.run(app, host="0.0.0.0", port=8000)

