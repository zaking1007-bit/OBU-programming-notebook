"""
Combat engine for the OBU Campus Adventure game.
Handles combat mechanics, damage calculation, and item usage during battles.

Instead of a class, this module keeps track of active combats in a plain
dictionary and exposes plain functions to start, update, and end combat.
"""

import random

# Stores each player's current combat, keyed by username.
combats = {}

