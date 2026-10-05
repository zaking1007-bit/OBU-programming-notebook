"""
User session management for the OBU Campus Adventure game.
Keeps track of each player's location, health, inventory, progress, and room state.

Instead of a class, each player's state is just a dictionary. All of the
sessions are stored together in one big dictionary, keyed by username.
"""

from copy import deepcopy

# Stores every player's session. Key = username, value = that player's state dict.
user_sessions = {}
landmark_template = {}


def configure_landmarks(landmarks):
    """Set the immutable source used to create each player's room copies."""
    global landmark_template
    landmark_template = deepcopy(landmarks)


def create_player_rooms():
    """Return a fresh copy of every room and its starting contents."""
    return deepcopy(landmark_template)

# FR-RTE-FAST-09 - Must initialize a new player session at Bison Hill for the given username and return
#  a welcome message plus the starting location's details.
def create_user_state(username):
    return{
        "username" : username,
        "current_location" : "bison_hill",
        "previous_location" : "bison_hill",
        "rooms": create_player_rooms(),
        "inventory" : [], 
        "player_health": 100,
        "max_health_points": 100,
        "player_attack_damage": 15,
        "chapel_credits": 0
    }

def start_new_game(username):
    user_sessions[username] = create_user_state(username)
    return user_sessions[username]


def get_user_session(username):
    if username not in user_sessions:
        user_sessions[username] = create_user_state(username)
    return user_sessions[username]