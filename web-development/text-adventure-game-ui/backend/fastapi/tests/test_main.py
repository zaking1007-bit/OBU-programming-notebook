"""
Test suite for the main FastAPI application endpoints.
"""

import pytest
from fastapi.testclient import TestClient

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
        return

    def test_get_nonexistent_landmark(self):
        """Test retrieving a non-existent landmark."""
        return


class TestStartGameEndpoint:
    """Tests for the game start endpoint."""

    def test_start_game(self):
        """Test starting a new game session."""
        return


class TestSessionEndpoint:
    """Tests for the session endpoint."""

    def test_get_user_session(self):
        """Test retrieving a user's session state."""
        return


class TestMoveEndpoint:
    """Tests for the move endpoint."""

    def test_move_to_adjacent_room(self):
        """Test moving to an adjacent room."""
        return


class TestItemsEndpoints:
    """Tests for the items endpoints."""

    def test_get_all_items(self):
        """Test retrieving all items."""
        return

    def test_get_all_enemies(self):
        """Test retrieving all enemies."""
        return


class TestCombatEndpoints:
    """Tests for combat endpoints."""

    def test_start_combat_when_no_enemy(self):
        """Test starting combat at a location with no enemy."""
        return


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
        return

    def test_inventory_tracking(self):
        """Test that inventory is tracked correctly."""
        return


class TestDataModels:
    """Tests for data model validation."""

    def test_landmark_model_structure(self):
        """Test that landmark model has required fields."""
        return
