/*
 * Browser API adapters for the FastAPI game service and Node auth/session
 * service. USE_SERVER selects live services or the in-browser mock.
 */

const USE_SERVER = true;
const API_PROTOCOL =
    typeof window !== "undefined" &&
    new URLSearchParams(window.location.search).get("api") === "https"
        ? "https"
        : "http";
const API_BASE = `${API_PROTOCOL}://localhost:8000`;
const NODE_BASE = "https://localhost:3000";
const AUTH_TOKEN_KEY = "token";
const LEGACY_AUTH_TOKEN_KEY = "obu-campus-token";

// The error every route function throws on failure. `status` is the HTTP
// status (0 if the server couldn't be reached); `detail` is the message.
class ApiError extends Error {
    constructor(status, detail) {
        super(detail);
        this.status = status;
        this.detail = detail;
    }
}

// Build the Authorization header used by FastAPI and Node session requests.
function authHeaders() {
    const token = sessionStorage.getItem(AUTH_TOKEN_KEY)
        || sessionStorage.getItem(LEGACY_AUTH_TOKEN_KEY);
    return token ? { Authorization: `Bearer ${token}` } : {};
}

async function request(method, path, body) {
    const options = { method, headers: { ...authHeaders() } };
    if (body !== undefined) {
        options.headers["Content-Type"] = "application/json";
        options.body = JSON.stringify(body);
    }

    let response;
    try {
        response = await fetch(API_BASE + path, options);
    } catch {
        // fetch() only throws when there is no response at all.
        throw new ApiError(0, `Can't reach the server at ${API_BASE}. Is uvicorn running?`);
    }

    const data = await response.json().catch(() => ({}));
    if (!response.ok) {
        const detail = typeof data.detail === "string" ? data.detail : `${response.status} ${response.statusText}`;
        throw new ApiError(response.status, detail);
    }
    return data;
}

async function nodeRequest(method, path, body, authenticated = false) {
    const options = { method, headers: authenticated ? { ...authHeaders() } : {} };
    if (body !== undefined) {
        options.headers["Content-Type"] = "application/json";
        options.body = JSON.stringify(body);
    }

    let response;
    try {
        response = await fetch(`${NODE_BASE}${path}`, options);
    } catch {
        throw new ApiError(0, `Can't reach the login server at ${NODE_BASE}. Is npm start running?`);
    }

    const data = await response.json().catch(() => ({}));
    if (!response.ok) {
        const detail = data.message || data.error || data.detail || `${response.status} ${response.statusText}`;
        throw new ApiError(response.status, detail);
    }
    return data;
}

// Usernames go in the URL path, so encode them in case they contain spaces or "/".
const user = (username) => encodeURIComponent(username);

const server = {
    ApiError,

    register(credentials) {
        return nodeRequest("POST", "/api/auth/register", credentials);
    },

    login(credentials) {
        return nodeRequest("POST", "/api/auth/login", credentials);
    },

    verifyToken(token) {
        return nodeRequest("GET", `/api/auth/verify/${encodeURIComponent(token)}`);
    },

    saveSession(username, gameState) {
        return nodeRequest(
            "POST",
            `/api/sessions/${user(username)}`,
            { gameState },
            true
        );
    },

    // ---------- WORKED EXAMPLE: fetch() by hand ----------
    // GET /api/items (FR-RTE-FAST-11) returns the item catalog.
    async getItems() {
        // 1. Send the request and wait for the response. A GET needs no options.
        const response = await fetch(`${API_BASE}/api/items`);

        // 2. Read the response body and parse it from JSON. This is also async.
        const data = await response.json();

        // 3. fetch() does NOT throw on 400, 404 or 500. Check the status yourself.
        //    On an error, FastAPI sends {"detail": "..."}; the UI shows that message.
        if (!response.ok) {
            throw new ApiError(response.status, data.detail);
        }

        // 4. Hand the parsed data back to app.js.
        return data;
    },


    //
    // ---------- fetch() by hand, with a path parameter ----------
    // GET /api/game/session/{username} (FR-RTE-FAST-04)
    // Returns the player state from PRD §7.5: inventory, hp, maxHp,
    // chapelCredits and currentLocation.
    // Follow the four steps in getItems(). Do NOT use request() here.
    // The username goes in the path: build the URL with a template literal
    // and user(username).

    async getSession(username) {
        const response = await fetch(`${API_BASE}/api/game/session/${user(username)}`, {
            headers: authHeaders()
        });
        const data = await response.json();
        if (!response.ok) {
            throw new ApiError(response.status, data.detail);
        }
        return data;
    },

    // ---------- POST with a JSON body, using request() ----------
    // POST /api/map/move/{username} (FR-RTE-FAST-05)
    // Body: {"destinationNode": "<landmark id>"}. Returns the room (PRD §7.3).
    // Then try a move that isn't allowed and find the 400 in the Network tab.
    async move(username, destinationNode) {
        return request("POST", `/api/map/move/${user(username)}`, { destinationNode });
    },

    // ---------- Combat turn with a JSON body, using request() ----------
    // POST /api/combat/turn/{username} (FR-RTE-FAST-07)
    // `action` is "attack", "use_item" or "flee". `itemId` is only set for
    // "use_item". Check PRD §7.4 for the request body and the response.
    async combatTurn(username, action, itemId) {
        const payload = itemId ? { action, itemId } : { action };
        return request("POST", `/api/combat/turn/${user(username)}`, payload);
    },

    // ---------- Provided: already connected ----------
    // Read these after the TODOs; they use the same patterns.

    // OPTIONAL STRETCH: rewrite collect() with fetch() directly, like TODO 1,
    // but as a POST: pass fetch() an options object with method, a
    // "Content-Type: application/json" header and a JSON.stringify'd body.
    // It works as written, so the game keeps working while you try.

    getLandmarks() {
        return request("GET", "/api/map/landmarks");
    },

    getEnemies() {
        return request("GET", "/api/enemies");
    },

    startGame(username) {
        return request("POST", `/api/game/start/${user(username)}`);
    },

    collect(username, itemIds) {
        return request("POST", `/api/items/collect/${user(username)}`, { itemIds });
    },

    useItem(username, itemId) {
        return request("POST", `/api/items/use/${user(username)}`, { itemId });
    },

    dropItem(username, itemId) {
        return request("POST", `/api/items/drop/${user(username)}`, { itemId });
    },

    combatStart(username) {
        return request("POST", `/api/combat/start/${user(username)}`);
    },

    combatEnd(username) {
        return request("POST", `/api/combat/end/${user(username)}`);
    },

    graduate(username) {
        return request("POST", `/api/game/graduate/${user(username)}`);
    },
};

// app.js uses GameApi for every call.
const GameApi = USE_SERVER ? server : MockApi;
const AuthApi = server;
