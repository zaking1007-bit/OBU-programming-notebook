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
@app.get("/api/map/landmark/{landmark_id}")
async def get_landmark_by_id(landmark_id: str):
    if landmark_id not in landmarks_data:
        raise HTTPException(status_code=404, detail="Landmark not found")
    return {
        "status": 200,
        "landmark": landmarks_data[landmark_id]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

