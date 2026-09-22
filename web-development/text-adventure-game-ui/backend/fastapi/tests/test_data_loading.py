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
