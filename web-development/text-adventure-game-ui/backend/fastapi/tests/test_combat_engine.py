"""
Test suite for the combat engine module.
"""

import pytest

# Import the app module directly from the backend directory
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import combat_engine
from fastapi.testclient import TestClient

from main import app
from user_session import get_user_session

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_combats():
    """Clear out any active combats before and after each test."""
    combat_engine.combats.clear()
    yield
    combat_engine.combats.clear()


class TestCombatEngine:
    """Tests for combat state as exercised through the API."""

    def test_start_combat_rejects_missing_enemy(self):
        username = "combat_no_enemy"
        player = get_user_session(username)
        player["current_location"] = "bison_hill"

        response = client.post(f"/api/combat/start/{username}")

        assert response.status_code == 400
        assert response.json()["detail"] == "No enemy is present at this location"
        assert username not in combat_engine.combats

    def test_start_combat_rejects_second_active_combat(self):
        username = "combat_already_active"
        player = get_user_session(username)
        player["current_location"] = "raley_chapel"
        first_response = client.post(f"/api/combat/start/{username}")

        response = client.post(f"/api/combat/start/{username}")

        assert first_response.status_code == 200
        assert response.status_code == 400
        assert response.json()["detail"] == "Combat is already active"
        assert combat_engine.combats[username]["enemy"]["hp"] == 40

    def test_weakness_items_deal_bonus_damage_without_consuming_item(self):
        cases = [
            ("pop_quiz", "study_guide", 30, 12, 15, 12),
            ("parking_ticket_enforcer", "bison_pass", 45, 10, 10, 5),
        ]

        for enemy_id, item_id, hp, attack, expected_damage, expected_counter in cases:
            username = f"weakness_{enemy_id}"
            player = get_user_session(username)
            player["player_health"] = 100
            player["player_attack_damage"] = 5
            player["inventory"] = [item_id]
            combat_engine.combats[username] = {
                "enemy": {
                    "enemyId": enemy_id,
                    "name": enemy_id,
                    "hp": hp,
                    "attack": attack,
                    "weakness": item_id,
                },
                "location": "bison_hill",
                "previous_location": "bison_hill",
            }

            response = client.post(
                f"/api/combat/turn/{username}",
                json={"action": "use_item", "itemId": item_id},
            )

            assert response.status_code == 200
            assert response.json()["playerDamageDealt"] == expected_damage
            assert response.json()["enemyHp"] == hp - expected_damage
            assert response.json()["enemyDamageDealt"] == expected_counter
            assert response.json()["playerHp"] == 100 - expected_counter
            assert item_id in player["inventory"]
            combat_engine.combats.pop(username, None)

    def test_non_weakness_gear_is_rejected_without_state_changes(self):
        username = "combat_non_weakness_gear"
        player = get_user_session(username)
        player["player_health"] = 70
        player["inventory"] = ["bison_pass"]
        combat_engine.combats[username] = {
            "enemy": {
                "enemyId": "pop_quiz",
                "name": "Pop Quiz",
                "hp": 30,
                "attack": 12,
                "weakness": "study_guide",
            },
            "location": "bison_hill",
            "previous_location": "bison_hill",
        }

        response = client.post(
            f"/api/combat/turn/{username}",
            json={"action": "use_item", "itemId": "bison_pass"},
        )

        assert response.status_code == 400
        assert response.json()["detail"] == "Item cannot be used in combat"
        assert player["player_health"] == 70
        assert player["inventory"] == ["bison_pass"]
        assert combat_engine.combats[username]["enemy"]["hp"] == 30
