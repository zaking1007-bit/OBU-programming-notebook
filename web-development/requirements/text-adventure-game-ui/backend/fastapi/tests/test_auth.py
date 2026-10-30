"""
Tests for FR-AUTH-05: FastAPI checks the JWT on every route that acts on one player.

These tests keep the real token check (the auth marker turns off the
skip_token_check fixture in conftest.py). Tokens are made the same way the
Node.js service makes them: HS256, signed with JWT_SECRET, with username,
iat and exp claims.
"""

import time

import pytest
from jose import jwt

pytestmark = pytest.mark.auth

SECRET = "test-secret"  # conftest.py sets JWT_SECRET to this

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
    return jwt.encode({"username": username, "iat": now, "exp": now + expires_in}, secret, algorithm="HS256")


def bearer(token):
    return {"Authorization": f"Bearer {token}"}


def call(client, method, path, body, headers=None):
    if method == "get":
        return client.get(path, headers=headers)
    return client.post(path, json=body, headers=headers)


@pytest.mark.parametrize("path", PUBLIC_ROUTES)
def test_public_routes_need_no_token(test_client, path):
    """The catalog routes don't belong to a player, so they stay open."""
    assert test_client.get(path).status_code == 200


@pytest.mark.parametrize("method,path,body", PLAYER_ROUTES)
def test_player_routes_reject_a_missing_token(test_client, method, path, body):
    response = call(test_client, method, path.format(u="alice"), body)

    assert response.status_code == 401
    assert response.json() == {"detail": "Valid authentication token required"}


@pytest.mark.parametrize("method,path,body", PLAYER_ROUTES)
def test_player_routes_reject_another_players_token(test_client, method, path, body):
    """A genuine token for bob doesn't let anyone act as alice."""
    response = call(test_client, method, path.format(u="alice"), body, bearer(make_token("bob")))

    assert response.status_code == 401


def test_valid_token_lets_the_player_in(test_client):
    headers = bearer(make_token("alice"))

    start = test_client.post("/api/game/start/alice", headers=headers)
    move = test_client.post("/api/map/move/alice", json={"destinationNode": "mabee_library"}, headers=headers)
    session = test_client.get("/api/game/session/alice", headers=headers)

    assert start.status_code == 200
    assert move.status_code == 200
    assert session.json()["currentLocation"] == "mabee_library"


def test_rejected_request_changes_nothing(test_client):
    """A refused move must not run the route: alice stays where she was."""
    headers = bearer(make_token("alice"))
    test_client.post("/api/game/start/alice", headers=headers)

    test_client.post("/api/map/move/alice", json={"destinationNode": "mabee_library"},
                     headers=bearer(make_token("bob")))

    session = test_client.get("/api/game/session/alice", headers=headers)
    assert session.json()["currentLocation"] == "bison_hill"


def test_missing_bearer_prefix_is_rejected(test_client):
    response = test_client.get("/api/game/session/alice", headers={"Authorization": make_token("alice")})

    assert response.status_code == 401


def test_token_signed_with_another_secret_is_rejected(test_client):
    """A forged token: right username, wrong secret."""
    response = test_client.get("/api/game/session/alice", headers=bearer(make_token("alice", secret="guess")))

    assert response.status_code == 401


def test_changed_payload_is_rejected(test_client):
    """Swap in a payload naming alice but keep bob's signature."""
    alice_payload = make_token("alice").split(".")[1]
    header, _, signature = make_token("bob").split(".")
    forged = ".".join([header, alice_payload, signature])

    response = test_client.get("/api/game/session/alice", headers=bearer(forged))

    assert response.status_code == 401


def test_expired_token_is_rejected(test_client):
    response = test_client.get("/api/game/session/alice", headers=bearer(make_token("alice", expires_in=-10)))

    assert response.status_code == 401


def test_garbled_token_is_rejected(test_client):
    response = test_client.get("/api/game/session/alice", headers=bearer("not-a-jwt"))

    assert response.status_code == 401
