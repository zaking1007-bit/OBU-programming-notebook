"""
Test suite for the main FastAPI application endpoints.
"""

import pytest
from fastapi.testclient import TestClient
from user_session import get_user_session, user_sessions
from combat_engine import combats

# Import the app module directly from the backend directory
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import app, landmarks_data, items_data, enemies_data

# Create a test client
client = TestClient(app)


class TestRootEndpoint:
    """Tests for the root endpoint."""

    def test_root_endpoint(self):
        """Test that the root endpoint returns status information."""
        # Act: send a GET request to the endpoint.
        response = client.get("/")

        # Assert: verify the HTTP status and the JSON response body.
        assert response.status_code == 200
        assert response.json() == {
            "message": "OBU Campus Adventure API",
            "status": "running",
        }


class TestLandmarksEndpoints:
    """Tests for landmarks endpoints."""

    def test_get_all_landmarks(self):
        """Test retrieving all landmarks."""
        response = client.get("/api/map/landmarks")
        landmarks_data = response.json()["landmarks"] #square brackets = key
        print(landmarks_data)

        assert response.status_code == 200
        ## TDarr - I made this change and it passed the
        ## tests
##        assert response.json() == {
##            "status": 200
##        }
        assert response.json()["status"] == 200
        ## TDarr - this is a little different than
        ## what I showed in class
        assert landmarks_data["bison_hill"]["id"] == "bison_hill"
        assert landmarks_data["bison_hill"]["name"] == "Bison Hill (The Hub)"

    def test_get_landmark_by_id(self):
        """Test retrieving a specific landmark by ID."""
        response = client.get("/api/map/landmark/bison_hill")
        data = response.json()

        assert response.status_code == 200
        assert data["status"] == 200
        assert data["landmark"]["id"] == "bison_hill"
        return

    def test_get_nonexistent_landmark(self):
        """Test retrieving a non-existent landmark."""
        response = client.get("/api/map/landmark/not_a_real_place")

        assert response.status_code == 404
        assert response.json()["detail"] == "Landmark not found"
        return


class TestStartGameEndpoint:
    """Tests for the game start endpoint."""

    def test_start_game(self):
        """Test starting a new game session."""
        username = "start_game_test_user"
        user_sessions.pop(username, None)

        response = client.post(
            "/api/game/start",
            json={"username": username}
        )

        assert response.status_code == 200
        data = response.json()
        expected_items = landmarks_data["bison_hill"]["spawns"]["items"]

        assert data["message"] == f"Welcome to OBU Campus Adventure, {username}!"
        assert data["location"]["landmark"]["id"] == "bison_hill"
        assert data["location"]["items"] == expected_items
        assert username in user_sessions
        assert user_sessions[username]["current_location"] == "bison_hill"


class TestSessionEndpoint:
    """Tests for the session endpoint."""

    def test_get_user_session(self):
        """Test retrieving a user's session state."""
        username = "session_test_user"
        user_sessions.pop(username, None)

        player = get_user_session(username)

        assert player["username"] == username
        assert player["current_location"] == "bison_hill"
        assert player["inventory"] == []
        assert player["chapel_credits"] == 0


class TestMoveEndpoint:
    """Tests for the move endpoint."""

    def test_move_to_adjacent_room(self):
        """Test moving to an adjacent room."""
        username = "test_player"

        # Arrange: create/get the player session
        player = get_user_session(username)

        # Put player in a known starting location
        player["current_location"] = "bison_hill"

        # Make sure destination is adjacent to bison_hill
        destination = landmarks_data["bison_hill"]["adjacentNodes"][0]

        # Act: send move request
        response = client.post(
            "/api/game/move",
            json={
                "username": username,
                "destinationNode": destination
            }
        )

        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == 200
        assert data["current_location"] == destination
        assert data["room"]["id"] == destination
        return


class TestItemsEndpoints:
    """Tests for the items endpoints."""

    def test_get_all_items(self):
        """Test retrieving all items."""
        response = client.get("/api/items")

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == 200
        assert data["items"] == items_data

    def test_get_all_enemies(self):
        """Test retrieving all enemies."""
        response = client.get("/api/enemies")

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == 200
        assert data["enemies"] == enemies_data


class TestCombatEndpoints:
    """Tests for combat endpoints."""

    def test_start_combat_when_enemy_present(self):
        """Test starting combat at a location with an enemy."""
        username = "combat_player_06"
        combats.pop(username, None)

        player = get_user_session(username)
        player["current_location"] = "raley_chapel"

        response = client.post(
            "/api/combat/start",
            json={"username": username}
        )

        assert response.status_code == 200
        data = response.json()
        assert data["combat_active"] is True
        assert data["location"] == "raley_chapel"
        assert data["enemy"]["enemyId"] == "procrastination_monster"

    def test_attack_processes_damage(self):
        """Test that an attack damages both combatants."""
        username = "combat_player_07_attack"
        combats.pop(username, None)
        player = get_user_session(username)
        player["player_health"] = 100
        player["player_attack_damage"] = 15
        combats[username] = {
            "enemy": {"enemyId": "test_enemy", "hp": 30, "attack": 5},
            "location": "raley_chapel"
        }

        response = client.post(
            "/api/combat/turn",
            json={"username": username, "action": "attack"}
        )

        assert response.status_code == 200
        data = response.json()
        assert data["enemy_health"] == 15
        assert data["player_health"] == 95
        assert data["combat_active"] is True
        combats.pop(username, None)

    def test_victory_collects_rewards_and_chapel_credit(self):
        """Test that combat victory applies item collection effects."""
        username = "combat_player_07_victory"
        combats.pop(username, None)
        player = get_user_session(username)
        player["inventory"] = []
        player["chapel_credits"] = 0
        player["player_health"] = 100
        player["player_attack_damage"] = 15
        combats[username] = {
            "enemy": {"enemyId": "test_enemy", "hp": 10, "attack": 5},
            "location": "raley_chapel"
        }

        response = client.post(
            "/api/combat/turn",
            json={"username": username, "action": "attack"}
        )

        assert response.status_code == 200
        assert response.json()["combat_active"] is False
        assert player["inventory"] == ["chapel_voucher"]
        assert player["chapel_credits"] == 1
        assert username not in combats

    def test_use_item_consumable(self): #had Ai help with testcase
        """Test that using a consumable restores health and removes it."""
        username = "combat_player_07_item"
        combats.pop(username, None)
        player = get_user_session(username)
        player["player_health"] = 50
        player["inventory"] = ["mug_of_coffee"]
        combats[username] = {
            "enemy": {"enemyId": "test_enemy", "hp": 30, "attack": 5},
            "location": "raley_chapel"
        }

        response = client.post(
            "/api/combat/turn",
            json={
                "username": username,
                "action": "use_item",
                "item_id": "mug_of_coffee"
            }
        )

        assert response.status_code == 200
        data = response.json()
        assert data["player_health"] == 70
        assert "mug_of_coffee" not in player["inventory"]
        combats.pop(username, None)

    def test_use_item_requires_owned_item(self): # had AI help with this testcase 
        """Test that missing or unowned combat items return 400."""
        username = "combat_player_07_item_errors"
        player = get_user_session(username)
        player["inventory"] = []

        for payload in (
            {"username": username, "action": "use_item"},
            {"username": username, "action": "use_item", "item_id": "mug_of_coffee"},
        ):
            combats[username] = {
                "enemy": {"enemyId": "test_enemy", "hp": 30, "attack": 5},
                "location": "raley_chapel"
            }
            response = client.post("/api/combat/turn", json=payload)
            assert response.status_code == 400
            combats.pop(username, None)

    def test_flee_ends_combat(self):
        """Test that fleeing removes the active combat."""
        username = "combat_player_07_flee"
        combats[username] = {
            "enemy": {"enemyId": "test_enemy", "hp": 30, "attack": 5},
            "location": "raley_chapel"
        }

        response = client.post(
            "/api/combat/turn",
            json={"username": username, "action": "flee"}
        )

        assert response.status_code == 200
        assert response.json()["combat_active"] is False
        assert username not in combats

    def test_invalid_combat_action_returns_400(self):
        """Test that an unsupported combat action is rejected."""
        username = "combat_player_07_invalid"
        combats[username] = {
            "enemy": {"enemyId": "test_enemy", "hp": 30, "attack": 5},
            "location": "raley_chapel"
        }

        response = client.post(
            "/api/combat/turn",
            json={"username": username, "action": "dance"}
        )

        assert response.status_code == 400
        assert response.json()["detail"] == "Invalid action"
        combats.pop(username, None)

    def test_combat_turn_without_active_combat_returns_400(self):
        """Test that a turn is rejected without active combat."""
        username = "combat_player_07_none"
        combats.pop(username, None)

        response = client.post(
            "/api/combat/turn",
            json={"username": username, "action": "attack"}
        )

        assert response.status_code == 400
        assert response.json()["detail"] == "No active Combat"


class TestErrorHandling:
    """Tests for error handling."""

    def test_missing_username_parameter(self):
        """Test that missing username parameter returns appropriate error."""
        return

    def test_invalid_json_request(self):
        """Test handling of invalid JSON request."""
        return


class TestWinConditions:
    """Tests for win condition logic."""

    def test_chapel_credits_tracking(self):
        """Test that chapel credits are tracked correctly."""
        username = "chapel_test_user"
        user_sessions.pop(username, None)

        response = client.post(
            "/api/items/collect",
            json={"username": username, "item_ids": ["chapel_voucher", "chapel_voucher"]}
        )

        assert response.status_code == 200
        data = response.json()
        assert data["chapel_credits"] == 1
        assert "chapel_voucher" in data["inventory"]
        assert user_sessions[username]["chapel_credits"] == 1

    def test_inventory_tracking(self):
        """Test that inventory is tracked correctly."""
        username = "inventory_test_user"
        user_sessions.pop(username, None)

        response = client.post(
            "/api/items/collect",
            json={
                "username": username,
                "item_ids": ["mug_of_coffee", "mug_of_coffee", "study_guide"]
            }
        )

        assert response.status_code == 200
        data = response.json()
        assert data["inventory"] == ["mug_of_coffee", "study_guide"]
        assert data["inventory"] == user_sessions[username]["inventory"]


class TestDataModels:
    """Tests for data model validation."""

    def test_landmark_model_structure(self):
        """Test that landmark model has required fields."""
        return
