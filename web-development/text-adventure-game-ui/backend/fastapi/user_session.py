"""
User session management for the OBU Campus Adventure game.
Keeps track of each player's location, health, inventory, and progress.

Instead of a class, each player's state is just a dictionary. All of the
sessions are stored together in one big dictionary, keyed by username.
"""

# Stores every player's session. Key = username, value = that player's state dict.
user_sessions = {}

# FR-RTE-FAST-09 - Must initialize a new player session at Bison Hill for the given username and return
#  a welcome message plus the starting location's details.
def create_user_state(username):
    return{
        "username" : username,
        "current_location" : "bison_hill",
        "previous_location" : "bison_hill",
        "inventory" : [], 
        "player_health": 100,
        "max_health_points": 100,
        "player_attack_damage": 15,
        "chapel_credits": 0
    }

def start_new_game(username):
    user_sessions[username] = create_user_state(username)
    chapel_credits = 0
    return user_sessions[username]


def get_user_session(username):
    if username not in user_sessions:
        user_sessions[username] = create_user_state(username)
    return user_sessions[username]