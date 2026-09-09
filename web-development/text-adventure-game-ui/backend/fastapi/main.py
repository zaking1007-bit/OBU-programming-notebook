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
from user_session import get_user_session, start_new_game, user_sessions
import combat_engine

# Initialize the FastAPI app
app = FastAPI(title="OBU Campus Adventure API",
              description="Backend API for OBU Campus Adventure Game")

# Global state - each of these is a dict keyed by id, holding plain dicts of data
landmarks_data = {}
items_data = {}
enemies_data = {}

# Load data files
def load_json_file(filepath):
    return

def initialize_data():
    return

# Initialize data on startup
initialize_data()

@app.get("/")
async def root():
    """Root endpoint to check if the API is running."""
    return {"message": "OBU Campus Adventure API", "status": "running"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

