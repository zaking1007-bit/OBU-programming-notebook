"""
Integration tests for the complete game flow.

Each test follows one play-through scenario from PRD §7.6 step by step, with
the player named "alice". Player attack damage is random (10-20), so tests
that depend on it fix it with the player_damage fixture from conftest.py.
"""

import pytest

# Import the app module directly from the backend directory
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi.testclient import TestClient
from main import app
from user_session import user_sessions


# Create a test client
client = TestClient(app)

USER = "alice"


def start_game():
    response = client.post(f"/api/game/start/{USER}")
    assert response.status_code == 200
    return response.json()


def move(destination):
    return client.post(f"/api/map/move/{USER}", json={"destinationNode": destination})


def walk(*destinations):
    """Move through several rooms, checking each move succeeds."""
    for destination in destinations:
        response = move(destination)
        assert response.status_code == 200, response.json()
    return response.json()


def collect(*item_ids):
    return client.post(f"/api/items/collect/{USER}", json={"itemIds": list(item_ids)})


def use(item_id):
    return client.post(f"/api/items/use/{USER}", json={"itemId": item_id})


def drop(item_id):
    return client.post(f"/api/items/drop/{USER}", json={"itemId": item_id})


def start_combat():
    return client.post(f"/api/combat/start/{USER}")


def turn(action, item_id=None):
    body = {"action": action}
    if item_id is not None:
        body["itemId"] = item_id
    return client.post(f"/api/combat/turn/{USER}", json=body)


def session():
    response = client.get(f"/api/game/session/{USER}")
    assert response.status_code == 200
    return response.json()


def inventory_ids():
    return [item["itemId"] for item in session()["inventory"]]


def fight_to_the_end(already_started=False):
    """Start combat and attack until it ends. Returns (turns, last response)."""
    if not already_started:
        assert start_combat().status_code == 200
    turns = []
    while True:
        response = turn("attack")
        assert response.status_code == 200
        data = response.json()
        turns.append(data)
        if not data["combatActive"]:
            return turns, data
        assert len(turns) < 20, "combat did not end"


class TestPrdScenarios:
    """PRD §7.6 example play-through scenarios."""

    def test_scenario_a_explore_collect_and_win(self):
        start = start_game()
        assert start["message"] == "Welcome to OBU Campus Adventure, alice!"
        assert start["location"]["landmark"]["id"] == "bison_hill"
        assert start["location"]["activeEnemy"] is None

        assert session() == {
            "inventory": [], "hp": 100, "maxHp": 100,
            "chapelCredits": 0, "currentLocation": "bison_hill",
        }

        library = walk("mabee_library")
        assert library["roomName"] == "Mabee Learning Center"
        assert library["adjacentRooms"] == ["bison_hill", "thurmond_hall"]
        assert library["items"] == ["study_guide", "library_card", "chapel_voucher"]
        assert library["activeEnemy"] is None

        collected = collect("study_guide", "chapel_voucher")
        assert collected.status_code == 200
        assert collected.json()["inventoryCount"] == 1
        assert collected.json()["chapelCredits"] == 1

        hub = walk("bison_hill")
        assert hub["roomName"] == "Bison Hill (The Hub)"
        assert hub["activeEnemy"] is None
        assert walk("mabee_library")["items"] == ["library_card"]

        chapel = walk("bison_hill", "raley_chapel")
        assert chapel["items"] == ["chapel_voucher", "chapel_voucher"]
        assert chapel["activeEnemy"]["enemyId"] == "procrastination_monster"
        assert chapel["activeEnemy"]["hp"] == 40
        assert chapel["activeEnemy"]["attack"] == 8

        combat = start_combat()
        assert combat.status_code == 200
        assert combat.json()["combatActive"] is True
        assert combat.json()["playerHp"] == 100
        assert combat.json()["enemyHp"] == 40

        turns, last = fight_to_the_end(already_started=True)
        first = turns[0]
        assert first["combatActive"] is True
        assert first["outcome"] == "ongoing"
        assert first["enemyDamageDealt"] == 8
        assert first["playerHp"] == 92
        assert first["enemyHp"] == 40 - first["playerDamageDealt"]
        for ongoing in turns[:-1]:
            assert ongoing["enemyDamageDealt"] == 8
        assert last["outcome"] == "victory"
        assert last["enemyHp"] == 0
        assert last["enemyDamageDealt"] == 0

        state = session()
        assert state["chapelCredits"] == 3
        assert inventory_ids() == ["study_guide"]
        assert state["hp"] == 100 - 8 * (len(turns) - 1)
        assert state["currentLocation"] == "raley_chapel"

        chapel = walk("bison_hill", "raley_chapel")
        assert chapel["items"] == []
        assert chapel["activeEnemy"] is None

    def test_scenario_b_invalid_moves(self):
        start_game()
        assert move("thurmond_hall").status_code == 400
        assert move("student_union").status_code == 404
        assert client.get("/api/map/landmark/student_union").status_code == 404
        assert move("mabee_library").status_code == 200

    def test_scenario_c_combat_lock_flee_and_end(self):
        start_game()
        assert walk("raley_chapel")["activeEnemy"]["enemyId"] == "procrastination_monster"

        started = start_combat()
        assert started.json()["combatActive"] is True
        assert started.json()["enemyHp"] == 40

        attack = turn("attack")
        assert attack.status_code == 200
        assert attack.json()["combatActive"] is True
        assert attack.json()["playerHp"] == 92

        assert start_combat().status_code == 400
        assert move("bison_hill").status_code == 400
        assert turn("dance").status_code == 400
        assert turn("use_item", "study_guide").status_code == 400

        fled = turn("flee")
        assert fled.status_code == 200
        assert fled.json()["combatActive"] is False
        assert fled.json()["outcome"] == "fled"
        assert fled.json()["enemyDamageDealt"] == 0
        assert fled.json()["playerHp"] == 82

        state = session()
        assert state["currentLocation"] == "bison_hill"
        assert state["hp"] == 82

        assert turn("attack").status_code == 400

        assert move("raley_chapel").status_code == 200
        assert start_combat().status_code == 200
        assert client.post(f"/api/combat/end/{USER}").status_code == 200
        assert client.post(f"/api/combat/end/{USER}").status_code == 400

    def test_scenario_d_guarded_items_and_defensive_gear(self, player_damage):
        player_damage(10)
        start_game()
        walk("mabee_library")
        hall = walk("thurmond_hall")
        assert hall["items"] == ["diploma_application", "bison_pass"]
        assert hall["activeEnemy"] is None

        lot = walk("parking_lot")
        assert lot["items"] == ["chapel_voucher", "chapel_voucher"]
        assert lot["activeEnemy"]["enemyId"] == "parking_ticket_enforcer"
        assert lot["activeEnemy"]["hp"] == 45
        assert lot["activeEnemy"]["attack"] == 10

        assert collect("chapel_voucher").status_code == 400

        assert start_combat().json()["enemyHp"] == 45
        attack = turn("attack").json()
        assert attack["enemyDamageDealt"] == 10
        assert attack["playerHp"] == 90

        fled = turn("flee").json()
        assert fled["combatActive"] is False
        assert fled["playerHp"] == 80
        assert session()["currentLocation"] == "thurmond_hall"

        collected = collect("bison_pass")
        assert collected.status_code == 200
        assert collected.json()["inventoryCount"] == 1

        assert walk("parking_lot")["activeEnemy"]["enemyId"] == "parking_ticket_enforcer"
        assert start_combat().status_code == 200
        mitigated = turn("attack").json()
        assert mitigated["enemyDamageDealt"] == 5
        assert mitigated["playerHp"] == 75

    def test_scenario_e_use_and_drop_items(self):
        start_game()
        geiger = walk("geiger_center")
        assert geiger["items"] == ["mug_of_coffee", "gc_burger", "chapel_voucher"]
        assert geiger["activeEnemy"]["enemyId"] == "procrastination_monster"

        assert collect("mug_of_coffee").status_code == 400

        _, last = fight_to_the_end()
        assert last["outcome"] == "victory"

        state = session()
        assert state["chapelCredits"] == 1
        assert sorted(inventory_ids()) == ["gc_burger", "mug_of_coffee"]
        hp_after_fight = state["hp"]
        assert hp_after_fight <= 92

        used = use("mug_of_coffee")
        assert used.status_code == 200
        assert used.json()["hp"] == min(100, hp_after_fight + 20)
        assert used.json()["inventoryCount"] == 1

        assert session()["hp"] == min(100, hp_after_fight + 20)
        assert inventory_ids() == ["gc_burger"]

        assert use("mug_of_coffee").status_code == 400

        dropped = drop("gc_burger")
        assert dropped.status_code == 200
        assert dropped.json()["inventoryCount"] == 0
        assert dropped.json()["roomItems"] == ["gc_burger"]

        geiger = walk("bison_hill", "geiger_center")
        assert geiger["items"] == ["gc_burger"]
        assert geiger["activeEnemy"] is None

        recollected = collect("gc_burger")
        assert recollected.status_code == 200
        assert recollected.json()["inventoryCount"] == 1

        assert drop("gc_burger").status_code == 200
        assert drop("gc_burger").status_code == 400

    def test_scenario_f_defeat_and_reset(self):
        start_game()
        walk("mabee_library")
        assert collect("study_guide").status_code == 200
        walk("bison_hill")
        assert inventory_ids() == ["study_guide"]

        for expected_hp in [90, 80, 70, 60, 50, 40, 30, 20, 10]:
            walk("raley_chapel")
            assert start_combat().status_code == 200
            fled = turn("flee")
            assert fled.status_code == 200
            assert fled.json()["outcome"] == "fled"
            assert fled.json()["playerHp"] == expected_hp
            assert session()["currentLocation"] == "bison_hill"

        walk("raley_chapel")
        assert start_combat().status_code == 200
        defeat = turn("flee").json()
        assert defeat["playerHp"] == 0
        assert defeat["outcome"] == "defeat"
        assert defeat["combatActive"] is False

        assert session() == {
            "inventory": [], "hp": 100, "maxHp": 100,
            "chapelCredits": 0, "currentLocation": "bison_hill",
        }
        assert walk("mabee_library")["items"] == ["study_guide", "library_card", "chapel_voucher"]

    def test_scenario_g_graduation_requirements(self):
        start_game()
        assert client.post(f"/api/game/graduate/{USER}").status_code == 400

        walk("mabee_library", "thurmond_hall")
        assert collect("diploma_application").status_code == 200
        assert client.post(f"/api/game/graduate/{USER}").status_code == 400

        user = user_sessions[USER]
        user["current_location"] = "thurmond_hall"
        user["chapel_credits"] = 8
        assert "diploma_application" in user["inventory"]
        graduated = client.post(f"/api/game/graduate/{USER}")
        assert graduated.status_code == 200
        assert graduated.json()["graduated"] is True

    @pytest.mark.parametrize("damage", [10, 15, 20])
    def test_scenario_h_full_play_through(self, player_damage, damage):
        """Every hit at the minimum (10) is the hardest case; the player must still survive."""
        player_damage(damage)
        start_game()
        assert session()["chapelCredits"] == 0

        walk("raley_chapel")
        assert fight_to_the_end()[1]["outcome"] == "victory"
        assert session()["chapelCredits"] == 2

        walk("bison_hill", "mabee_library")
        assert collect("study_guide", "chapel_voucher").json()["chapelCredits"] == 3

        walk("thurmond_hall")
        collected = collect("diploma_application", "bison_pass")
        assert collected.status_code == 200
        assert collected.json()["inventoryCount"] == 3

        walk("mabee_library", "bison_hill", "geiger_center")
        assert fight_to_the_end()[1]["outcome"] == "victory"
        assert session()["chapelCredits"] == 4
        assert {"mug_of_coffee", "gc_burger"} <= set(inventory_ids())

        hp_before = session()["hp"]
        burger = use("gc_burger")
        assert burger.status_code == 200
        assert burger.json()["hp"] == min(100, hp_before + 35)

        walk("woodward_hall")
        assert fight_to_the_end()[1]["outcome"] == "victory"
        assert session()["chapelCredits"] == 6
        assert "graduation_gown" in inventory_ids()

        hp_before = session()["hp"]
        coffee = use("mug_of_coffee")
        assert coffee.status_code == 200
        assert coffee.json()["hp"] == min(100, hp_before + 20)

        walk("parking_lot")
        turns, last = fight_to_the_end()
        assert last["outcome"] == "victory"
        for ongoing in turns[:-1]:
            assert ongoing["enemyDamageDealt"] == 1
        assert session()["chapelCredits"] == 8

        walk("thurmond_hall")
        state = session()
        assert state["chapelCredits"] == 8
        assert sorted(inventory_ids()) == sorted(
            ["study_guide", "diploma_application", "bison_pass", "graduation_gown"]
        )
        assert state["hp"] > 0

        graduated = client.post(f"/api/game/graduate/{USER}")
        assert graduated.status_code == 200
        assert graduated.json() == {
            "message": "Congratulations, alice! You graduated from OBU!",
            "graduated": True,
        }
