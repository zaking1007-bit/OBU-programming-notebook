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

import main as main_module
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

    def test_api_routes_are_registered_once(self):
        routes = [
            (method, route.path)
            for route in main_module.app.routes
            for method in (route.methods or set())
            if route.path.startswith("/api/")
        ]

        assert len(routes) == len(set(routes))


class TestLandmarksEndpoints:
    """Tests for landmarks endpoints."""

    def test_get_all_landmarks(self):
        """Test retrieving all landmarks."""
        response = client.get("/api/map/landmarks")
        returned_landmarks = response.json()

        assert response.status_code == 200
        assert isinstance(returned_landmarks, list)
        assert returned_landmarks[0]["id"] == "bison_hill"
        assert returned_landmarks[0]["name"] == "Bison Hill (The Hub)"

    def test_get_landmark_by_id(self):
        """Test retrieving a specific landmark by ID."""
        response = client.get("/api/map/landmark/bison_hill")
        data = response.json()

        assert response.status_code == 200
        assert data["id"] == "bison_hill"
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
            f"/api/game/start/{username}"
        )

        assert response.status_code == 200
        data = response.json()
        expected_items = user_sessions[username]["rooms"]["bison_hill"]["spawns"]["items"]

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

    def test_get_user_session_returns_full_item_details_and_stats(self):
        """FR-RTE-FAST-04: the session endpoint must include full item details and HP info."""
        username = "session_fast_04_user"
        user_sessions.pop(username, None)

        player = get_user_session(username)
        player["inventory"] = ["mug_of_coffee", "chapel_voucher"]
        player["player_health"] = 70
        player["max_health_points"] = 100
        player["chapel_credits"] = 2

        response = client.get(f"/api/game/session/{username}")

        assert response.status_code == 200
        data = response.json()
        assert data["currentLocation"] == "bison_hill"
        assert data["hp"] == 70
        assert data["maxHp"] == 100
        assert data["chapelCredits"] == 2
        assert {item["itemId"] for item in data["inventory"]} == {"mug_of_coffee", "chapel_voucher"}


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
            f"/api/map/move/{username}",
            json={"destinationNode": destination},
        )

        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["roomName"] == landmarks_data[destination]["name"]
        assert data["items"] == user_sessions[username]["rooms"][destination]["spawns"]["items"]
        assert get_user_session(username)["previous_location"] == "bison_hill"
        return


class TestItemsEndpoints:
    """Tests for the items endpoints."""

    def test_get_all_items(self):
        """Test retrieving all items."""
        response = client.get("/api/items")

        assert response.status_code == 200
        assert response.json() == items_data

    def test_get_all_enemies(self):
        """Test retrieving all enemies."""
        response = client.get("/api/enemies")

        assert response.status_code == 200
        assert response.json() == enemies_data

    def test_use_item_route_caps_healing_and_consumes_item(self):
        username = "standalone_item_use_user"
        player = get_user_session(username)
        player["player_health"] = 90
        player["inventory"] = ["mug_of_coffee"]

        response = client.post(
            f"/api/items/use/{username}",
            json={"itemId": "mug_of_coffee"},
        )

        assert response.status_code == 200
        assert response.json() == {
            "message": "You used Mug of Coffee. HP +10.",
            "hp": 100,
            "inventoryCount": 0,
        }
        assert player["inventory"] == []

    def test_use_item_route_rejects_unusable_and_unowned_items(self):
        username = "invalid_standalone_item_use_user"
        player = get_user_session(username)
        player["inventory"] = ["study_guide"]

        unusable_response = client.post(
            f"/api/items/use/{username}",
            json={"itemId": "study_guide"},
        )
        unowned_response = client.post(
            f"/api/items/use/{username}",
            json={"itemId": "mug_of_coffee"},
        )

        assert unusable_response.status_code == 400
        assert unusable_response.json()["detail"] == "Item cannot be used"
        assert unowned_response.status_code == 400
        assert unowned_response.json()["detail"] == "Item not in inventory"

    def test_collect_rejects_guarded_room_without_changing_items(self):
        username = "guarded_room_collect_user"
        player = get_user_session(username)
        player["current_location"] = "raley_chapel"
        original_room_items = list(
            player["rooms"]["raley_chapel"]["spawns"]["items"]
        )

        response = client.post(
            f"/api/items/collect/{username}",
            json={"itemIds": ["chapel_voucher"]},
        )

        assert response.status_code == 400
        assert player["rooms"]["raley_chapel"]["spawns"]["items"] == original_room_items

    @pytest.mark.parametrize(
        ("payload", "detail"),
        [
            ({}, "Invalid or missing itemIds"),
            ({"itemIds": []}, "Invalid or missing itemIds"),
            ({"itemIds": "study_guide"}, "Invalid or missing itemIds"),
            ({"itemIds": [{}]}, "Invalid or missing itemIds"),
            ({"itemIds": ["not_a_real_item"]}, "Item not found: not_a_real_item"),
            ({"itemIds": ["mug_of_coffee"]}, "Item is not in this room: mug_of_coffee"),
            (
                {"itemIds": ["study_guide", "study_guide"]},
                "Item is not in this room: study_guide",
            ),
        ],
    )
    def test_invalid_collection_requests_leave_player_state_unchanged(
        self, payload, detail
    ):
        username = f"invalid_collect_{len(user_sessions)}_{len(payload)}"
        player = get_user_session(username)
        player["current_location"] = "mabee_library"
        player["inventory"] = ["library_card"]
        player["chapel_credits"] = 3
        before = {
            "items": list(player["rooms"]["mabee_library"]["spawns"]["items"]),
            "inventory": list(player["inventory"]),
            "credits": player["chapel_credits"],
        }

        response = client.post(f"/api/items/collect/{username}", json=payload)

        assert response.status_code == 400
        assert response.json()["detail"] == detail
        assert player["rooms"]["mabee_library"]["spawns"]["items"] == before["items"]
        assert player["inventory"] == before["inventory"]
        assert player["chapel_credits"] == before["credits"]

    def test_collecting_vouchers_caps_credits_at_eight(self):
        username = "collect_voucher_credit_cap"
        player = get_user_session(username)
        player["current_location"] = "mabee_library"
        player["chapel_credits"] = 7
        player["rooms"]["mabee_library"]["spawns"]["items"] = [
            "chapel_voucher",
            "chapel_voucher",
        ]

        response = client.post(
            f"/api/items/collect/{username}",
            json={"itemIds": ["chapel_voucher", "chapel_voucher"]},
        )

        assert response.status_code == 200
        assert response.json()["chapelCredits"] == 8
        assert player["chapel_credits"] == 8
        assert player["inventory"] == []
        assert player["rooms"]["mabee_library"]["spawns"]["items"] == []

    def test_players_have_independent_room_contents(self):
        first_username = "world_isolation_first"
        second_username = "world_isolation_second"
        for username in (first_username, second_username):
            client.post(f"/api/game/start/{username}")
            response = client.post(
                f"/api/map/move/{username}",
                json={"destinationNode": "mabee_library"},
            )
            assert response.status_code == 200
        second_player_items = list(
            user_sessions[second_username]["rooms"]["mabee_library"]["spawns"]["items"]
        )

        response = client.post(
            f"/api/items/collect/{first_username}",
            json={"itemIds": ["study_guide"]},
        )

        assert response.status_code == 200
        assert "study_guide" in user_sessions[first_username]["inventory"]
        assert "study_guide" not in user_sessions[second_username]["inventory"]
        assert user_sessions[second_username]["rooms"]["mabee_library"]["spawns"]["items"] == second_player_items
        assert "study_guide" in landmarks_data["mabee_library"]["spawns"]["items"]

    def test_collect_skips_owned_items_and_leaves_them_in_the_room(self):
        username = "owned_item_stays_in_room_user"
        player = get_user_session(username)
        player["current_location"] = "mabee_library"
        player["inventory"] = ["study_guide"]
        player["rooms"]["mabee_library"]["spawns"]["items"] = [
            "study_guide",
            "library_card",
        ]

        response = client.post(
            f"/api/items/collect/{username}",
            json={"itemIds": ["study_guide", "library_card"]},
        )

        assert response.status_code == 200
        assert response.json()["inventoryCount"] == 2
        assert response.json()["message"] == "Collected 1 item"
        assert player["inventory"] == ["study_guide", "library_card"]
        assert player["rooms"]["mabee_library"]["spawns"]["items"] == ["study_guide"]


class TestCombatEndpoints:
    """Tests for combat endpoints."""

    @pytest.mark.parametrize("damage", [10, 20])
    def test_default_player_attack_uses_prd_damage_range(self, monkeypatch, damage):
        username = f"default_attack_damage_{damage}"
        player = get_user_session(username)
        player["current_location"] = "bison_hill"
        player["player_health"] = 100
        player.pop("player_attack_damage", None)
        monkeypatch.setattr(main_module.random, "randint", lambda low, high: damage)
        combats[username] = {
            "enemy": {
                "enemyId": "test_enemy",
                "name": "Test Enemy",
                "hp": 100,
                "attack": 1,
            },
            "location": "bison_hill",
            "previous_location": "bison_hill",
        }

        response = client.post(
            f"/api/combat/turn/{username}",
            json={"action": "attack"},
        )

        assert response.status_code == 200
        assert response.json()["playerDamageDealt"] == damage
        assert response.json()["enemyHp"] == 100 - damage

    def test_start_combat_when_enemy_present(self):
        """Test starting combat at a location with an enemy."""
        username = "combat_player_06"
        combats.pop(username, None)

        player = get_user_session(username)
        player["current_location"] = "raley_chapel"

        response = client.post(
            f"/api/combat/start/{username}"
        )

        assert response.status_code == 200
        data = response.json()
        assert data["combatActive"] is True
        assert data["playerDamageDealt"] == 0
        assert data["enemyHp"] == 40
        assert data["outcome"] == "ongoing"

    def test_start_combat_copies_landmark_enemy(self):
        """Combat damage must not mutate the shared landmark spawn data."""
        username = "combat_enemy_copy_user"
        combats.pop(username, None)
        player = get_user_session(username)
        player["current_location"] = "raley_chapel"
        player["player_attack_damage"] = 1
        landmark_enemy = landmarks_data["raley_chapel"]["spawns"]["enemy"]
        original_hp = landmark_enemy["hp"]

        response = client.post(f"/api/combat/start/{username}")

        assert response.status_code == 200
        assert combats[username]["enemy"] is not landmark_enemy
        attack_response = client.post(
            f"/api/combat/turn/{username}",
            json={"action": "attack"},
        )

        assert attack_response.status_code == 200
        assert combats[username]["enemy"]["hp"] == original_hp - 1
        assert landmark_enemy["hp"] == original_hp
        combats.pop(username, None)

    def test_attack_processes_damage(self):
        """Test that an attack damages both combatants."""
        username = "combat_player_07_attack"
        combats.pop(username, None)
        player = get_user_session(username)
        player["player_health"] = 100
        player["player_attack_damage"] = 15
        combats[username] = {
            "enemy": {"enemyId": "test_enemy", "name": "Test Enemy", "hp": 30, "attack": 5},
            "location": "raley_chapel",
            "previous_location": "bison_hill",
        }

        response = client.post(
            f"/api/combat/turn/{username}",
            json={"action": "attack"},
        )

        assert response.status_code == 200
        data = response.json()
        assert data["enemyHp"] == 15
        assert data["playerHp"] == 95
        assert data["enemyDamageDealt"] == 5
        assert data["combatActive"] is True
        assert data["outcome"] == "ongoing"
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
            "enemy": {"enemyId": "test_enemy", "name": "Test Enemy", "hp": 10, "attack": 5},
            "location": "raley_chapel",
            "previous_location": "bison_hill",
        }

        response = client.post(
            f"/api/combat/turn/{username}",
            json={"action": "attack"},
        )

        assert response.status_code == 200
        assert response.json()["combatActive"] is False
        assert response.json()["outcome"] == "victory"
        assert player["inventory"] == []
        assert player["chapel_credits"] == 2
        assert player["rooms"]["raley_chapel"]["spawns"]["items"] == []
        assert player["rooms"]["raley_chapel"]["spawns"]["enemy"] is None
        assert username not in combats

    def test_victory_leaves_already_owned_reward_in_the_room(self):
        username = "combat_duplicate_reward_user"
        player = get_user_session(username)
        player["current_location"] = "raley_chapel"
        player["player_health"] = 100
        player["player_attack_damage"] = 1
        player["inventory"] = ["study_guide"]
        player["rooms"]["raley_chapel"]["spawns"]["items"] = [
            "study_guide",
            "chapel_voucher",
        ]
        combats[username] = {
            "enemy": {
                "enemyId": "test_enemy",
                "name": "Test Enemy",
                "hp": 1,
                "attack": 5,
            },
            "location": "raley_chapel",
            "previous_location": "bison_hill",
        }

        response = client.post(
            f"/api/combat/turn/{username}",
            json={"action": "attack"},
        )

        assert response.status_code == 200
        assert response.json()["outcome"] == "victory"
        assert player["inventory"] == ["study_guide"]
        assert player["chapel_credits"] == 1
        assert player["rooms"]["raley_chapel"]["spawns"]["items"] == [
            "study_guide"
        ]
        assert player["rooms"]["raley_chapel"]["spawns"]["enemy"] is None

    def test_use_item_consumable(self): #had Ai help with testcase
        """Test that using a consumable restores health and removes it."""
        username = "combat_player_07_item"
        combats.pop(username, None)
        player = get_user_session(username)
        player["player_health"] = 50
        player["inventory"] = ["mug_of_coffee"]
        combats[username] = {
            "enemy": {"enemyId": "test_enemy", "name": "Test Enemy", "hp": 30, "attack": 5},
            "location": "raley_chapel",
            "previous_location": "bison_hill",
        }

        response = client.post(
            f"/api/combat/turn/{username}",
            json={
                "action": "use_item",
                "itemId": "mug_of_coffee",
            }
        )

        assert response.status_code == 200
        data = response.json()
        assert data["playerHp"] == 65
        assert data["enemyDamageDealt"] == 5
        assert "mug_of_coffee" not in player["inventory"]
        combats.pop(username, None)

    def test_use_item_requires_owned_item(self): # had AI help with this testcase 
        """Test that missing or unowned combat items return 400."""
        username = "combat_player_07_item_errors"
        player = get_user_session(username)
        player["inventory"] = []

        for payload in (
            {"action": "use_item"},
            {"action": "use_item", "itemId": "mug_of_coffee"},
        ):
            combats[username] = {
                "enemy": {"enemyId": "test_enemy", "name": "Test Enemy", "hp": 30, "attack": 5},
                "location": "raley_chapel",
                "previous_location": "bison_hill",
            }
            response = client.post(f"/api/combat/turn/{username}", json=payload)
            assert response.status_code == 400
            combats.pop(username, None)

    def test_flee_ends_combat(self):
        """Fleeing costs HP, returns to the previous room, and ends combat."""
        username = "combat_player_07_flee"
        player = get_user_session(username)
        player["current_location"] = "raley_chapel"
        player["previous_location"] = "bison_hill"
        player["player_health"] = 40
        combats[username] = {
            "enemy": {"enemyId": "test_enemy", "name": "Test Enemy", "hp": 30, "attack": 5, "fleeCost": 10},
            "location": "raley_chapel",
            "previous_location": player["previous_location"],
        }

        response = client.post(
            f"/api/combat/turn/{username}",
            json={"action": "flee"},
        )

        assert response.status_code == 200
        assert response.json()["combatActive"] is False
        assert response.json()["outcome"] == "fled"
        assert response.json()["playerHp"] == 30
        assert player["current_location"] == "bison_hill"
        assert player["rooms"]["raley_chapel"]["spawns"]["enemy"] is not None
        assert username not in combats

    def test_fleeing_at_zero_hp_resets_player(self):
        """Flee damage can defeat the player and applies the normal defeat reset."""
        username = "combat_player_07_flee_defeat"
        player = get_user_session(username)
        player["current_location"] = "raley_chapel"
        player["previous_location"] = "bison_hill"
        player["player_health"] = 10
        player["inventory"] = ["study_guide"]
        combats[username] = {
            "enemy": {"enemyId": "test_enemy", "name": "Test Enemy", "hp": 30, "attack": 5, "fleeCost": 10},
            "location": "raley_chapel",
            "previous_location": "bison_hill",
        }

        response = client.post(
            f"/api/combat/turn/{username}",
            json={"action": "flee"},
        )

        assert response.status_code == 200
        assert response.json()["outcome"] == "defeat"
        assert response.json()["playerHp"] == 0
        reset_player = user_sessions[username]
        assert reset_player["player_health"] == reset_player["max_health_points"]
        assert reset_player["current_location"] == "bison_hill"
        assert reset_player["inventory"] == []
        assert username not in combats

    def test_combat_end_route_terminates_active_combat(self):
        username = "combat_end_route_user"
        player = get_user_session(username)
        player["current_location"] = "raley_chapel"
        start_response = client.post(f"/api/combat/start/{username}")
        assert start_response.status_code == 200

        response = client.post(f"/api/combat/end/{username}")

        assert response.status_code == 200
        assert response.json() == {"message": "Combat ended."}
        assert username not in combats
        assert player["rooms"]["raley_chapel"]["spawns"]["enemy"] is not None

    def test_combat_end_route_rejects_missing_combat(self):
        response = client.post("/api/combat/end/no_active_combat_user")

        assert response.status_code == 400

    @pytest.mark.parametrize(
        ("enemy_id", "attack", "inventory", "expected_damage"),
        [
            ("parking_ticket_enforcer", 10, ["bison_pass"], 5),
            ("procrastination_monster", 8, ["bison_pass"], 8),
            ("pop_quiz", 12, ["graduation_gown"], 4),
        ],
    )
    def test_defensive_gear_reduces_only_applicable_damage(
        self, enemy_id, attack, inventory, expected_damage
    ):
        username = f"gear_defense_{enemy_id}_{expected_damage}"
        player = get_user_session(username)
        player["player_health"] = 100
        player["inventory"] = inventory
        combats[username] = {
            "enemy": {
                "enemyId": enemy_id,
                "name": "Test Enemy",
                "hp": 100,
                "attack": attack,
                "fleeCost": 10,
            },
            "location": "bison_hill",
            "previous_location": "bison_hill",
        }

        response = client.post(
            f"/api/combat/turn/{username}",
            json={"action": "attack"},
        )

        assert response.status_code == 200
        assert response.json()["enemyDamageDealt"] == expected_damage
        assert player["player_health"] == 100 - expected_damage
        combats.pop(username, None)

    def test_invalid_combat_action_returns_400(self):
        """Test that an unsupported combat action is rejected."""
        username = "combat_player_07_invalid"
        combats[username] = {
            "enemy": {"enemyId": "test_enemy", "name": "Test Enemy", "hp": 30, "attack": 5},
            "location": "raley_chapel",
            "previous_location": "bison_hill",
        }

        response = client.post(
            f"/api/combat/turn/{username}",
            json={"action": "dance"},
        )

        assert response.status_code == 400
        assert response.json()["detail"] == "Invalid action"
        combats.pop(username, None)

    def test_combat_turn_without_active_combat_returns_400(self):
        """Test that a turn is rejected without active combat."""
        username = "combat_player_07_none"
        combats.pop(username, None)

        response = client.post(
            f"/api/combat/turn/{username}",
            json={"action": "attack"},
        )

        assert response.status_code == 400
        assert response.json()["detail"] == "No active Combat"

    def test_fr_cmb_03_blocks_movement_while_in_combat(self):
        """FR-CMB-03: navigation must be locked while a combat encounter is active."""
        username = "fr_cmb_03_user"
        combats.pop(username, None)
        player = get_user_session(username)
        player["current_location"] = "bison_hill"
        destination = landmarks_data["bison_hill"]["adjacentNodes"][0]
        combats[username] = {
            "enemy": {"enemyId": "test_enemy", "hp": 20, "attack": 5},
            "location": "bison_hill",
        }

        response = client.post(
            f"/api/map/move/{username}",
            json={"destinationNode": destination},
        )

        assert response.status_code == 400
        assert response.json()["detail"] == "User in Combat"
        combats.pop(username, None)

    def test_fr_cmb_04_resets_state_after_player_defeat(self):
        """FR-CMB-04: defeat resets the player to Bison Hill and clears inventory."""
        username = "fr_cmb_04_user"
        combats.pop(username, None)
        player = get_user_session(username)
        player["current_location"] = "raley_chapel"
        player["inventory"] = ["study_guide", "mug_of_coffee"]
        player["player_health"] = 10
        player["max_health_points"] = 100
        player["player_attack_damage"] = 5
        player["chapel_credits"] = 3
        player["rooms"]["raley_chapel"]["spawns"]["items"] = []
        player["rooms"]["raley_chapel"]["spawns"]["enemy"] = None
        combats[username] = {
            "enemy": {"enemyId": "test_enemy", "name": "Test Enemy", "hp": 20, "attack": 20},
            "location": "raley_chapel",
            "previous_location": "bison_hill",
        }

        response = client.post(
            f"/api/combat/turn/{username}",
            json={"action": "attack"},
        )

        assert response.status_code == 200
        assert response.json()["combatActive"] is False
        assert response.json()["outcome"] == "defeat"
        assert response.json()["playerHp"] == 0
        assert user_sessions[username]["current_location"] == "bison_hill"
        assert user_sessions[username]["inventory"] == []
        assert user_sessions[username]["player_health"] == 100
        assert user_sessions[username]["chapel_credits"] == 0
        assert user_sessions[username]["rooms"]["raley_chapel"]["spawns"]["items"] == [
            "chapel_voucher", "chapel_voucher"
        ]
        assert user_sessions[username]["rooms"]["raley_chapel"]["spawns"]["enemy"]["hp"] == 40
        assert user_sessions[username]["chapel_credits"] == 0
        combats.pop(username, None)

    def test_fr_inv_02_use_consumable_heals_and_removes_item(self):
        """FR-INV-02: using a consumable restores health and removes the item from inventory."""
        username = "fr_inv_02_user"
        combats.pop(username, None)
        player = get_user_session(username)
        player["player_health"] = 50
        player["inventory"] = ["mug_of_coffee"]
        combats[username] = {
            "enemy": {"enemyId": "test_enemy", "name": "Test Enemy", "hp": 30, "attack": 5},
            "location": "bison_hill",
            "previous_location": "bison_hill",
        }

        response = client.post(
            f"/api/combat/turn/{username}",
            json={"action": "use_item", "itemId": "mug_of_coffee"},
        )

        assert response.status_code == 200
        assert response.json()["playerHp"] == 65
        assert "mug_of_coffee" not in user_sessions[username]["inventory"]
        combats.pop(username, None)

    def test_fr_inv_03_drop_item_returns_it_to_room(self):
        """FR-INV-03: dropping an item removes it from inventory and adds it to the current room."""
        username = "fr_inv_03_user"
        player = get_user_session(username)
        player["current_location"] = "bison_hill"
        player["inventory"] = ["study_guide"]

        response = client.post(
            f"/api/items/drop/{username}",
            json={"itemId": "study_guide"},
        )

        assert response.status_code == 200
        assert response.json()["message"] == "You dropped Study Guide."
        assert "study_guide" not in user_sessions[username]["inventory"]
        assert "study_guide" in response.json()["roomItems"]
        assert "study_guide" not in landmarks_data["bison_hill"]["spawns"]["items"]


class TestErrorHandling:
    """Tests for error handling."""

    def test_missing_username_parameter(self):
        """Player routes require username in the REST path, not the request body."""
        response = client.post("/api/game/start", json={"username": "missing_path_user"})

        assert response.status_code == 404

    def test_invalid_json_request(self):
        """Malformed JSON action bodies are rejected by FastAPI validation."""
        response = client.post(
            "/api/map/move/invalid_json_user",
            content="{",
            headers={"content-type": "application/json"},
        )

        assert response.status_code == 422


class TestWinConditions:
    """Tests for win condition logic."""

    def test_chapel_credits_tracking(self):
        """Test that chapel credits are tracked correctly."""
        username = "chapel_test_user"
        player = get_user_session(username)
        player["current_location"] = "bison_hill"
        player["rooms"]["bison_hill"]["spawns"]["items"] = [
            "chapel_voucher", "chapel_voucher"
        ]

        response = client.post(
            f"/api/items/collect/{username}",
            json={"itemIds": ["chapel_voucher", "chapel_voucher"]},
        )

        assert response.status_code == 200
        data = response.json()
        assert data["chapelCredits"] == 2
        assert data["inventoryCount"] == 0
        assert "chapel_voucher" not in player["inventory"]
        assert player["chapel_credits"] == 2
        assert player["rooms"]["bison_hill"]["spawns"]["items"] == []

    def test_inventory_tracking(self):
        """Test that inventory is tracked correctly."""
        username = "inventory_test_user"
        player = get_user_session(username)
        player["current_location"] = "bison_hill"
        player["rooms"]["bison_hill"]["spawns"]["items"] = [
            "mug_of_coffee", "mug_of_coffee", "study_guide"
        ]

        response = client.post(
            f"/api/items/collect/{username}",
            json={"itemIds": ["mug_of_coffee", "mug_of_coffee", "study_guide"]},
        )

        assert response.status_code == 200
        data = response.json()
        assert data["inventoryCount"] == 2
        assert player["inventory"] == ["mug_of_coffee", "study_guide"]
        assert player["rooms"]["bison_hill"]["spawns"]["items"] == ["mug_of_coffee"]

def test_graduate_requires_path_username():
    response = client.post("/api/game/graduate")

    assert response.status_code == 404


def test_graduate_fails_without_requirements():
    response = client.post(
        "/api/game/graduate/zachary"
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "You must be at Thurmond Hall to graduate."


def test_graduate_succeeds_with_all_requirements():
    username = "graduate_success_user"
    player = get_user_session(username)
    player["current_location"] = "thurmond_hall"
    player["chapel_credits"] = 8
    player["inventory"] = ["diploma_application"]

    response = client.post(f"/api/game/graduate/{username}")

    assert response.status_code == 200
    assert response.json() == {
        "message": f"Congratulations, {username}! You graduated from OBU!",
        "graduated": True,
    }


@pytest.mark.parametrize(
    ("location", "credits", "inventory", "detail"),
    [
        (
            "mabee_library",
            8,
            ["diploma_application"],
            "You must be at Thurmond Hall to graduate.",
        ),
        (
            "thurmond_hall",
            7,
            ["diploma_application"],
            "You need 8 Chapel Credits to graduate.",
        ),
        (
            "thurmond_hall",
            8,
            [],
            "You need the Diploma Application to graduate.",
        ),
    ],
)
def test_graduation_rejects_each_missing_requirement_without_marking_graduated(
    location, credits, inventory, detail
):
    username = f"graduate_missing_{location}_{credits}_{len(inventory)}"
    player = get_user_session(username)
    player["current_location"] = location
    player["chapel_credits"] = credits
    player["inventory"] = inventory
    player.pop("graduated", None)

    response = client.post(f"/api/game/graduate/{username}")

    assert response.status_code == 400
    assert response.json()["detail"] == detail
    assert "graduated" not in player


def test_normalize_session_migrates_legacy_keys_and_adds_defaults():
    player = {
        "currentLocation": "raley_chapel",
        "playerHp": 65,
        "chapelCredits": 4,
    }

    normalized = main_module.normalize_session(player)

    assert normalized is player
    assert normalized["current_location"] == "raley_chapel"
    assert normalized["player_health"] == 65
    assert normalized["chapel_credits"] == 4
    assert normalized["previous_location"] == "bison_hill"
    assert normalized["inventory"] == []
    assert not {"currentLocation", "playerHp", "chapelCredits"} & normalized.keys()


def test_normalize_session_keeps_canonical_values_and_removes_legacy_aliases():
    player = {
        "current_location": "thurmond_hall",
        "currentLocation": "bison_hill",
        "player_health": 25,
        "playerHp": 99,
        "chapel_credits": 8,
        "chapelCredits": 1,
        "inventory": ["diploma_application"],
    }

    normalized = main_module.normalize_session(player)

    assert normalized["current_location"] == "thurmond_hall"
    assert normalized["player_health"] == 25
    assert normalized["chapel_credits"] == 8
    assert normalized["inventory"] == ["diploma_application"]
    assert not {"currentLocation", "playerHp", "chapelCredits"} & normalized.keys()


@pytest.mark.parametrize(
    ("spawn_enemy", "catalog_enemy", "message"),
    [
        (
            {"enemyId": "missing_enemy", "hp": 10, "attack": 2},
            {"enemyId": "known_enemy", "hp": 10, "attack": 2},
            "Unknown enemy in landmark raley_chapel: missing_enemy",
        ),
        (
            {"enemyId": "known_enemy", "hp": 11, "attack": 2},
            {"enemyId": "known_enemy", "hp": 10, "attack": 2},
            "raley_chapel enemy hp must match enemies.json",
        ),
        (
            {"enemyId": "known_enemy", "hp": 10, "attack": 3},
            {"enemyId": "known_enemy", "hp": 10, "attack": 2},
            "raley_chapel enemy attack must match enemies.json",
        ),
    ],
)
def test_initialize_data_rejects_invalid_enemy_catalog_references(
    monkeypatch, spawn_enemy, catalog_enemy, message
):
    data = {
        "landmarks.json": [
            {
                "id": "raley_chapel",
                "spawns": {"enemy": spawn_enemy},
            }
        ],
        "items.json": [],
        "enemies.json": [catalog_enemy],
    }
    original_globals = {
        name: getattr(main_module, name)
        for name in ("landmarks_data", "items_data", "enemies_data")
    }
    monkeypatch.setattr(
        main_module,
        "load_json_file",
        lambda filename: data[filename],
    )

    try:
        with pytest.raises(ValueError, match=message):
            main_module.initialize_data()
    finally:
        for name, value in original_globals.items():
            setattr(main_module, name, value)


class TestDataModels:
    """Tests for data model validation."""

    def test_landmark_model_structure(self):
        """Test that landmark model has required fields."""
        landmark = landmarks_data["bison_hill"]

        assert set(("id", "name", "description", "imageUrl", "adjacentNodes", "spawns")) <= set(landmark)
        assert set(("items", "enemy")) <= set(landmark["spawns"])
