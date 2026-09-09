"""
User session management for the OBU Campus Adventure game.
Keeps track of each player's location, health, inventory, and progress.

Instead of a class, each player's state is just a dictionary. All of the
sessions are stored together in one big dictionary, keyed by username.
"""

# Stores every player's session. Key = username, value = that player's state dict.
user_sessions = {}

