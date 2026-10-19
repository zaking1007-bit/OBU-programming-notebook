"""
Scoreboard server for the integration tutorial.

A tiny FastAPI app with three routes, built the same way as the game
backend: plain dictionaries, the username in the URL path, a JSON object
body for POST, and every error sent as {"detail": "..."}.

Run it from this folder:

    uvicorn main:app --reload --port 8001

Port 8001 keeps it out of the way of your game server on port 8000.
"""

from fastapi import Body, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Tutorial Scoreboard")

# Let the tutorial page call this server even though the page comes from a
# different origin (a file:// page, or another port). README step 1 explains.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Every player's points, keyed by username. They live in memory, so
# restarting the server puts the scores back to these values.
scores = {"freshman": 0, "sophomore": 15, "senior": 42}


def player_info(username):
    """Return {"username", "points"} for one player, or raise 404 if there's no such player."""
    if username not in scores:
        raise HTTPException(status_code=404, detail=f"No player named '{username}'")
    return {"username": username, "points": scores[username]}


# GET /api/players: every player and their points.
@app.get("/api/players")
def get_players():
    return [player_info(username) for username in scores]


# GET /api/players/{username}: one player. 404 if the player doesn't exist.
@app.get("/api/players/{username}")
def get_player(username: str):
    return player_info(username)


# POST /api/points/{username} with the body {"points": 5}: add points to a player.
# 404 if the player doesn't exist; 400 if "points" isn't a whole number.
@app.post("/api/points/{username}")
def add_points(username: str, request: dict = Body(...)):
    player_info(username)  # raises 404 for an unknown player

    points = request.get("points")
    # bool is a kind of int in Python, so rule out true/false explicitly.
    if not isinstance(points, int) or isinstance(points, bool):
        raise HTTPException(status_code=400, detail="'points' must be a whole number")

    scores[username] += points
    return player_info(username)
