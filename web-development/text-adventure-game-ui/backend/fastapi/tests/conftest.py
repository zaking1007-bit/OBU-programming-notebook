"""
Pytest configuration and fixtures for OBU Campus Adventure tests.
"""

import sys
import os
import pytest

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# A known secret for the tests, set before main.py reads it (FR-AUTH-05)
os.environ["JWT_SECRET"] = "test-secret"

from fastapi.testclient import TestClient
from main import app, require_player


@pytest.fixture(autouse=True)
def skip_token_check(request):
    """
    Let the game-logic tests call player routes without a token.

    FastAPI's dependency_overrides swaps require_player for a function that
    allows everything. Tests marked @pytest.mark.auth (tests/test_auth.py)
    keep the real token check.
    """
    if request.node.get_closest_marker("auth"):
        yield
        return
    app.dependency_overrides[require_player] = lambda: None
    yield
    app.dependency_overrides.pop(require_player, None)


@pytest.fixture(scope="module")
def test_client():
    """Create a test client for API testing."""
    return TestClient(app)


@pytest.fixture
def player_damage(monkeypatch):
    """Set the default player attack damage for new and existing sessions."""
    import user_session

    current_damage = 15

    def _set_damage(value):
        nonlocal current_damage
        current_damage = int(value)
        for session in user_session.user_sessions.values():
            session["player_attack_damage"] = current_damage

    original_factory = user_session.create_user_state

    def patched_create_user_state(username):
        state = original_factory(username)
        state["player_attack_damage"] = current_damage
        return state

    monkeypatch.setattr(user_session, "create_user_state", patched_create_user_state)
    return _set_damage


@pytest.fixture
def sample_username():
    """Generate a sample username for testing."""
    import uuid
    return f"testuser_{uuid.uuid4().hex[:8]}"


@pytest.fixture
def start_game_session(test_client, sample_username):
    """Fixture to start a new game session and return the username."""
    response = test_client.post(
        f"/api/game/start/{sample_username}"
    )
    assert response.status_code == 200
    return sample_username


@pytest.fixture
def reset_user_sessions():
    """Fixture to reset user sessions before each test."""
    from user_session import user_sessions
    
    # Clear all user sessions
    original_sessions = dict(user_sessions)
    user_sessions.clear()
    
    yield
    
    # Restore original sessions (optional: for cleanup)
    user_sessions.clear()
    user_sessions.update(original_sessions)


@pytest.fixture
def sample_landmark_data():
    """Sample landmark data for testing."""
    return {
        "id": "test_location",
        "name": "Test Location",
        "description": "A test location",
        "imageUrl": "/assets/test.jpg",
        "adjacentNodes": ["bison_hill"],
        "spawns": {
            "items": [],
            "enemy": None
        }
    }


@pytest.fixture
def sample_enemy_data():
    """Sample enemy data for testing."""
    return {
        "enemyId": "test_enemy",
        "name": "Test Enemy",
        "hp": 30,
        "attack": 5,
        "description": "A test enemy",
        "weakness": None
    }


@pytest.fixture
def sample_item_data():
    """Sample item data for testing."""
    return {
        "itemId": "test_item",
        "name": "Test Item",
        "type": "consumable",
        "description": "A test item",
        "effectValue": 20
    }
