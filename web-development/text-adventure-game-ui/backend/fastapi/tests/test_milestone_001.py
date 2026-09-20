"""
Milestone 001 test suite - FastAPI Service Route Requirements (PRD §5.6.2)

Covers:
- FR-RTE-FAST-01: GET /            -> status message confirming the engine is running.
- FR-RTE-FAST-02: GET /api/map/landmarks -> full landmark list w/ id, name, description,
                   image URL, adjacent nodes, and spawns.
- FR-RTE-FAST-03: GET /api/map/landmark/{landmark_id} -> landmark details, or 404.
- FR-RTE-FAST-05: POST /api/map/move -> validates adjacency, updates location, returns
                   room/items/active enemy; 404 unknown destination, 400 non-adjacent.
- FR-RTE-FAST-11: GET /api/items    -> full item catalog loaded from items.json.
- FR-RTE-FAST-12: GET /api/enemies  -> full enemy catalog loaded from enemies.json.
"""

import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi.testclient import TestClient

from main import app, landmarks_data, items_data, enemies_data
from user_session import get_user_session

client = TestClient(app)


class TestRootStatus:
    """FR-RTE-FAST-01: root endpoint confirms the game engine is running."""

    def test_root_returns_200_with_status_message(self):
        response = client.get("/")

        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert data["status"] == "running"


class TestLandmarksList:
    """FR-RTE-FAST-02: full landmark list with required fields."""

    def test_get_all_landmarks_returns_full_catalog(self):
        response = client.get("/api/map/landmarks")

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == 200
        assert set(data["landmarks"].keys()) == set(landmarks_data.keys())

    def test_landmark_entries_include_required_fields(self):
        response = client.get("/api/map/landmarks")
        landmark = response.json()["landmarks"]["bison_hill"]

        for field in ("id", "name", "description", "imageUrl", "adjacentNodes", "spawns"):
            assert field in landmark

        assert landmark["id"] == "bison_hill"
        assert landmark["adjacentNodes"] == ["raley_chapel", "geiger_center", "mabee_library"]


class TestLandmarkById:
    """FR-RTE-FAST-03: single landmark lookup with 404 fallback."""

    def test_get_existing_landmark_returns_details(self):
        response = client.get("/api/map/landmark/raley_chapel")

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == 200
        assert data["landmark"]["id"] == "raley_chapel"
        assert data["landmark"]["name"] == "Raley Chapel"

    def test_get_unknown_landmark_returns_404(self):
        response = client.get("/api/map/landmark/not_a_real_place")

        assert response.status_code == 404
        assert response.json()["detail"] == "Landmark not found"


class TestMovePlayer:
    """FR-RTE-FAST-05: adjacency validation, location update, and error codes."""

    def test_move_to_adjacent_destination_updates_location(self):
        username = "milestone001_move_success"
        player = get_user_session(username)
        player["current_location"] = "bison_hill"

        response = client.post(
            "/api/map/move",
            json={"username": username, "destinationNode": "raley_chapel"},
        )

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == 200
        assert data["current_location"] == "raley_chapel"
        assert data["room"]["id"] == "raley_chapel"
        assert data["items"] == ["chapel_voucher"]
        assert data["active_enemy"]["enemyId"] == "procrastination_monster"
        assert player["current_location"] == "raley_chapel"

    def test_move_to_unknown_destination_returns_404(self):
        username = "milestone001_move_unknown"
        player = get_user_session(username)
        player["current_location"] = "bison_hill"

        response = client.post(
            "/api/map/move",
            json={"username": username, "destinationNode": "not_a_real_place"},
        )

        assert response.status_code == 404
        assert response.json()["detail"] == "Destination not found"
        assert player["current_location"] == "bison_hill"

    def test_move_to_non_adjacent_destination_returns_400(self):
        username = "milestone001_move_non_adjacent"
        player = get_user_session(username)
        player["current_location"] = "bison_hill"

        response = client.post(
            "/api/map/move",
            json={"username": username, "destinationNode": "woodward_hall"},
        )

        assert response.status_code == 400
        assert response.json()["detail"] == "Destination is not adjacent to players current location"
        assert player["current_location"] == "bison_hill"


class TestItemsCatalog:
    """FR-RTE-FAST-11: full item catalog loaded from items.json."""

    def test_get_all_items_returns_full_catalog(self):
        response = client.get("/api/items")

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == 200
        assert data["items"] == items_data
        item_ids = {item["itemId"] for item in data["items"]}
        assert "chapel_voucher" in item_ids
        assert "mug_of_coffee" in item_ids


class TestEnemiesCatalog:
    """FR-RTE-FAST-12: full enemy catalog loaded from enemies.json."""

    def test_get_all_enemies_returns_full_catalog(self):
        response = client.get("/api/enemies")

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == 200
        assert data["enemies"] == enemies_data
        enemy_ids = {enemy["enemyId"] for enemy in data["enemies"]}
        assert "procrastination_monster" in enemy_ids
        assert "pop_quiz" in enemy_ids
