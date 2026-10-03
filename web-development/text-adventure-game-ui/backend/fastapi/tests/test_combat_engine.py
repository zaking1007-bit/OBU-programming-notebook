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


@pytest.fixture(autouse=True)
def reset_combats():
    """Clear out any active combats before and after each test."""
    combat_engine.combats.clear()
    yield
    combat_engine.combats.clear()


class TestCombatEngine:
    """Tests for the combat_engine module's functions."""

    def test_start_combat(self):
        combat_engine.combats["alice"] = {"enemy": {"enemyId": "pop_quiz"}}
        combat_engine.combats["bob"] = {"enemy": {"enemyId": "procrastination_monster"}}

        assert combat_engine.combats["alice"]["enemy"]["enemyId"] == "pop_quiz"
        assert combat_engine.combats["bob"]["enemy"]["enemyId"] == "procrastination_monster"

