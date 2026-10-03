"""Test suite for data loading from JSON files."""

import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]


def load_json(filename):
    with open(BASE_DIR / filename, "r", encoding="utf-8") as file:
        return json.load(file)


class TestDataFilesExist:
    """Tests to verify that required data files exist."""

    def test_landmarks_file_exists(self):
        assert (BASE_DIR / "landmarks.json").exists()

    def test_items_file_exists(self):
        assert (BASE_DIR / "items.json").exists()

    def test_enemies_file_exists(self):
        assert (BASE_DIR / "enemies.json").exists()


class TestDataFileContents:
    """Tests for data file contents."""

    def test_landmarks_file_valid_json(self):
        data = load_json("landmarks.json")
        assert isinstance(data, list)
        assert len(data) > 0

    def test_items_file_valid_json(self):
        data = load_json("items.json")
        assert isinstance(data, list)
        assert len(data) > 0

    def test_enemies_file_valid_json(self):
        data = load_json("enemies.json")
        assert isinstance(data, list)
        assert len(data) > 0


class TestDataConsistency:
    """Tests for data consistency."""

    def test_all_landmark_ids_unique(self):
        landmark_ids = [landmark["id"] for landmark in load_json("landmarks.json")]
        assert len(landmark_ids) == len(set(landmark_ids))

    def test_all_item_ids_unique(self):
        item_ids = [item["itemId"] for item in load_json("items.json")]
        assert len(item_ids) == len(set(item_ids))

    def test_all_enemy_ids_unique(self):
        enemy_ids = [enemy["enemyId"] for enemy in load_json("enemies.json")]
        assert len(enemy_ids) == len(set(enemy_ids))

    def test_landmark_enemy_stats_match_enemy_catalog(self):
        enemy_catalog = {
            enemy["enemyId"]: enemy for enemy in load_json("enemies.json")
        }
        for landmark in load_json("landmarks.json"):
            enemy = landmark["spawns"]["enemy"]
            if enemy is None:
                continue
            catalog_enemy = enemy_catalog[enemy["enemyId"]]
            assert enemy["hp"] == catalog_enemy["hp"]
            assert enemy["attack"] == catalog_enemy["attack"]

    def test_map_has_eight_chapel_vouchers_and_prd_item_placements(self):
        landmarks = {item["id"]: item for item in load_json("landmarks.json")}
        voucher_distribution = {
            room_id: room["spawns"]["items"].count("chapel_voucher")
            for room_id, room in landmarks.items()
        }
        assert voucher_distribution == {
            "bison_hill": 0,
            "raley_chapel": 2,
            "geiger_center": 1,
            "mabee_library": 1,
            "woodward_hall": 2,
            "parking_lot": 2,
            "thurmond_hall": 0,
        }
        assert landmarks["thurmond_hall"]["spawns"]["items"] == [
            "diploma_application", "bison_pass"
        ]
        assert "graduation_gown" in landmarks["woodward_hall"]["spawns"]["items"]
