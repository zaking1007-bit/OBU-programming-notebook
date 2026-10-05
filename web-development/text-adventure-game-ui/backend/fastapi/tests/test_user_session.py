"""
Test suite for the user session module.
"""

import pytest
from copy import deepcopy

# Import the app module directly from the backend directory
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from user_session import (
    configure_landmarks,
    create_user_state,
    get_user_session,
    start_new_game,
    user_sessions,
)
import user_session as user_session_module


@pytest.fixture(autouse=True)
def restore_landmark_template():
    original_template = deepcopy(user_session_module.landmark_template)
    yield
    configure_landmarks(original_template)


class TestCreateUserState:
    """Tests for the create_user_state function."""

    def test_create_user_state(self):
        """Test creating a new user state."""
        configure_landmarks({"bison_hill": {"spawns": {"items": [], "enemy": None}}})
        state = create_user_state("session_state_user")

        assert state["current_location"] == "bison_hill"
        assert state["player_health"] == state["max_health_points"] == 100
        assert state["chapel_credits"] == 0
        assert state["rooms"]["bison_hill"]["spawns"]["items"] == []

class TestGetUserSession:
    """Tests for get_user_session function."""

    def test_get_existing_user_session(self):
        """Test retrieving an existing user session."""
        username = "existing_session_user"
        user_sessions[username] = create_user_state(username)

        assert get_user_session(username) is user_sessions[username]


class TestStartNewGame:
    """Tests for start_new_game function."""

    def test_start_new_game(self):
        """Test starting a new game."""
        username = "new_game_session_user"
        player = get_user_session(username)
        player["chapel_credits"] = 4
        player["inventory"].append("study_guide")

        restarted_player = start_new_game(username)

        assert restarted_player["chapel_credits"] == 0
        assert restarted_player["inventory"] == []
        assert restarted_player["current_location"] == "bison_hill"


class TestGlobalUserSessions:
    """Tests for the global user_sessions storage."""

    def test_user_sessions_storage(self):
        """Test that user sessions are stored globally."""
        username = "stored_session_user"
        user_sessions.pop(username, None)

        player = get_user_session(username)

        assert user_sessions[username] is player

    def test_player_rooms_are_independent_copies(self):
        """A player's room mutations do not affect the template or another player."""
        template = {
            "bison_hill": {
                "spawns": {"items": ["study_guide"], "enemy": None}
            }
        }
        configure_landmarks(template)
        first_player = create_user_state("first_world_user")
        second_player = create_user_state("second_world_user")
        first_player["rooms"]["bison_hill"]["spawns"]["items"].clear()

        assert second_player["rooms"]["bison_hill"]["spawns"]["items"] == ["study_guide"]
        assert template["bison_hill"]["spawns"]["items"] == ["study_guide"]
