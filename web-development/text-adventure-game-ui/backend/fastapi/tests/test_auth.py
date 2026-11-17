"""
Tests for FR-AUTH-05: FastAPI checks the JWT on every route that acts on one player.

These tests keep the real token check (the auth marker turns off the
skip_token_check fixture in conftest.py). Tokens are made the same way the
Node.js service makes them: HS256, signed with JWT_SECRET, with username,
iat and exp claims.

For each of the 10 player routes, every kind of bad token must get a 401 and
leave every player's state unchanged, and a valid token must be accepted.
"""

import copy
import time

import pytest
from jose import jwt

import combat_engine
from user_session import user_sessions

pytestmark = pytest.mark.auth

SECRET = "test-secret"  # conftest.py sets JWT_SECRET to this
DETAIL = {"detail": "Valid authentication token required"}

# Every route that acts on one player, with a body where the route needs one
PLAYER_ROUTES = [
    ("get", "/api/game/session/{u}", None),
    ("post", "/api/map/move/{u}", {"destinationNode": "mabee_library"}),
    ("post", "/api/combat/start/{u}", None),
    ("post", "/api/combat/turn/{u}", {"action": "attack"}),
    ("post", "/api/combat/end/{u}", None),
    ("post", "/api/game/start/{u}", None),
    ("post", "/api/items/collect/{u}", {"itemIds": ["study_guide"]}),
    ("post", "/api/items/drop/{u}", {"itemId": "study_guide"}),
    ("post", "/api/items/use/{u}", {"itemId": "mug_of_coffee"}),
    ("post", "/api/game/graduate/{u}", None),
]

PUBLIC_ROUTES = [
    "/",
    "/api/map/landmarks",
    "/api/map/landmark/bison_hill",
    "/api/items",
    "/api/enemies",
]


def make_token(username, secret=SECRET, expires_in=3600):
    """Make a token like the Node.js login route does."""
    now = int(time.time())
    return jwt.encode(
        {"username": username, "iat": now, "exp": now + expires_in},
        secret,
        algorithm="HS256",
    )


def changed_payload_token():
    """A payload naming alice, glued to the header and signature of bob's genuine token."""
    alice_payload = make_token("alice").split(".")[1]
    header, _, signature = make_token("bob").split(".")
    return ".".join([header, alice_payload, signature])


# Every kind of bad Authorization header, each used against alice's routes
BAD_HEADERS = {
    "no header": lambda: None,
    "no Bearer prefix": lambda: {"Authorization": make_token("alice")},
    "garbled token": lambda: {"Authorization": "Bearer not-a-jwt"},
    "another secret": lambda: {"Authorization": f"Bearer {make_token('alice', secret='guess')}"},
    "changed payload": lambda: {"Authorization": f"Bearer {changed_payload_token()}"},
    "expired": lambda: {"Authorization": f"Bearer {make_token('alice', expires_in=-10)}"},
    "another player": lambda: {"Authorization": f"Bearer {make_token('bob')}"},
}


def call(client, method, path, body, headers=None):
    if method == "get":
        return client.get(path, headers=headers)
    return client.post(path, json=body, headers=headers)


def game_state():
    """A deep copy of every player's state and every active fight."""
    return copy.deepcopy(user_sessions), copy.deepcopy(combat_engine.combats)


@pytest.fixture
def alice_playing(test_client):
    """alice has started a game (using a valid token)."""
    response = test_client.post(
        "/api/game/start/alice",
        headers={"Authorization": f"Bearer {make_token('alice')}"},
    )
    assert response.status_code == 200


@pytest.mark.parametrize("path", PUBLIC_ROUTES)
def test_public_routes_need_no_token(test_client, path):
    """The catalog routes don't belong to a player, so they stay open."""
    assert test_client.get(path).status_code == 200


@pytest.mark.parametrize("bad", list(BAD_HEADERS))
@pytest.mark.parametrize("method,path,body", PLAYER_ROUTES)
def test_bad_token_is_refused_and_changes_nothing(
    test_client, alice_playing, method, path, body, bad
):
    before = game_state()

    response = call(
        test_client,
        method,
        path.format(u="alice"),
        body,
        BAD_HEADERS[bad](),
    )

    assert response.status_code == 401
    assert response.json() == DETAIL
    assert game_state() == before


@pytest.mark.parametrize("method,path,body", PLAYER_ROUTES)
def test_valid_token_is_accepted(test_client, alice_playing, method, path, body):
    """The route runs. It may still answer 400 for a game reason."""
    response = call(
        test_client,
        method,
        path.format(u="alice"),
        body,
        {"Authorization": f"Bearer {make_token('alice')}"},
    )

    assert response.status_code != 401


def test_valid_token_plays_the_game(test_client):
    headers = {"Authorization": f"Bearer {make_token('alice')}"}

    start = test_client.post("/api/game/start/alice", headers=headers)
    move = test_client.post(
        "/api/map/move/alice",
        json={"destinationNode": "mabee_library"},
        headers=headers,
    )
    session = test_client.get("/api/game/session/alice", headers=headers)

    assert start.status_code == 200
    assert move.status_code == 200
    assert session.json()["currentLocation"] == "mabee_library"
