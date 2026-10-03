"""
Integration tests for the complete game flow.
"""

import pytest

# Import the app module directly from the backend directory
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi.testclient import TestClient
from main import app
from user_session import get_user_session


# Create a test client
client = TestClient(app)


class TestCompleteGameFlow:
    """Tests for the complete game flow."""

    def test_complete_game_flow(self):
        """
        Test a complete game flow from start to movement.
        
        This is a basic integration test that verifies the main endpoints work together.
        """
        username = "integration_game_flow_user"
        start_response = client.post(f"/api/game/start/{username}")
        assert start_response.status_code == 200

        move_response = client.post(
            f"/api/map/move/{username}",
            json={"destinationNode": "mabee_library"},
        )
        assert move_response.status_code == 200
        assert move_response.json()["roomName"] == "Mabee Learning Center"

        collect_response = client.post(
            f"/api/items/collect/{username}",
            json={"itemIds": ["chapel_voucher", "study_guide"]},
        )
        assert collect_response.status_code == 200
        assert collect_response.json()["chapelCredits"] == 1
        assert collect_response.json()["inventoryCount"] == 1

        session_response = client.get(f"/api/game/session/{username}")
        assert session_response.status_code == 200
        assert session_response.json()["currentLocation"] == "mabee_library"
        assert session_response.json()["chapelCredits"] == 1


class TestCombatIntegration:
    """Tests for combat integration."""

    def test_combat_integration(self):
        """
        Test a complete combat flow from start to resolution.
        
        This is a basic integration test that verifies combat endpoints work together.
        """
        username = "integration_combat_user"
        assert client.post(f"/api/game/start/{username}").status_code == 200
        move_response = client.post(
            f"/api/map/move/{username}",
            json={"destinationNode": "raley_chapel"},
        )
        assert move_response.status_code == 200
        assert move_response.json()["activeEnemy"]["hp"] == 40

        start_response = client.post(f"/api/combat/start/{username}")
        assert start_response.status_code == 200
        assert start_response.json()["outcome"] == "ongoing"

        outcomes = []
        for _ in range(3):
            turn_response = client.post(
                f"/api/combat/turn/{username}",
                json={"action": "attack"},
            )
            assert turn_response.status_code == 200
            outcomes.append(turn_response.json()["outcome"])

        assert outcomes == ["ongoing", "ongoing", "victory"]
        session = client.get(f"/api/game/session/{username}").json()
        assert session["chapelCredits"] == 2
        assert session["currentLocation"] == "raley_chapel"

class TestItemCollectionIntegration:
    """Tests for item collection integration."""

    def test_item_collection_flow(self):
        """
        Test the complete flow of item collection and usage.
        """
        username = "integration_items_user"
        assert client.post(f"/api/game/start/{username}").status_code == 200
        move_response = client.post(
            f"/api/map/move/{username}",
            json={"destinationNode": "mabee_library"},
        )
        assert move_response.status_code == 200

        collect_response = client.post(
            f"/api/items/collect/{username}",
            json={"itemIds": ["study_guide", "library_card", "chapel_voucher"]},
        )
        assert collect_response.status_code == 200
        assert collect_response.json()["inventoryCount"] == 2
        assert collect_response.json()["chapelCredits"] == 1

        drop_response = client.post(
            f"/api/items/drop/{username}",
            json={"itemId": "library_card"},
        )
        assert drop_response.status_code == 200
        assert drop_response.json()["roomItems"] == ["library_card"]


class TestWinConditionIntegration:
    """Tests for win condition integration."""

    def test_chapel_credit_accumulation(self):
        """
        Test that chapel credits can be accumulated.
        
        Note: This test doesn't actually simulate collecting 8 chapel credits
        but verifies the tracking mechanism exists.
        """
        username = "integration_graduate_user"
        assert client.post(f"/api/game/start/{username}").status_code == 200
        player = get_user_session(username)
        player["current_location"] = "thurmond_hall"
        player["chapel_credits"] = 8
        player["inventory"] = ["diploma_application"]

        response = client.post(f"/api/game/graduate/{username}")

        assert response.status_code == 200
        assert response.json()["graduated"] is True


class TestNavigationValidation:
    """Tests for navigation validation."""

    def test_navigation_to_adjacent_rooms(self):
        """
        Test that navigation to adjacent rooms is allowed.
        """
        username = "integration_navigation_user"
        client.post(f"/api/game/start/{username}")

        response = client.post(
            f"/api/map/move/{username}",
            json={"destinationNode": "geiger_center"},
        )

        assert response.status_code == 200
        assert response.json()["roomName"] == "Geiger Center"
        assert get_user_session(username)["current_location"] == "geiger_center"


class TestErrorScenarios:
    """Tests for error scenarios in the game flow."""

    def test_move_without_starting_game(self):
        """
        Test that moving without starting a game session fails gracefully.
        """
        username = "integration_implicit_session_user"
        response = client.post(
            f"/api/map/move/{username}",
            json={"destinationNode": "mabee_library"},
        )

        assert response.status_code == 200
        assert get_user_session(username)["current_location"] == "mabee_library"

    def test_invalid_move_destination(self):
        """
        Test that an invalid move destination is handled correctly.
        """
        username = "integration_invalid_move_user"
        client.post(f"/api/game/start/{username}")

        response = client.post(
            f"/api/map/move/{username}",
            json={"destinationNode": "not_a_room"},
        )

        assert response.status_code == 404
