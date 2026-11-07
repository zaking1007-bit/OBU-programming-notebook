/*
 * GameApi routes gameplay requests to FastAPI or the local mock adapter.
 * AuthApi always uses Node's local HTTPS service for registration and login.
 * Each method keeps the route and request shape close to the matching UI action.
 */

const USE_SERVER = true;
const API_PROTOCOL =
    typeof window !== "undefined" &&
    new URLSearchParams(window.location.search).get("api") === "https"
        ? "https"
        : "http";
const API_BASE = `${API_PROTOCOL}://localhost:8000`;
// Node owns registration and login; keep its local HTTPS origin separate from FastAPI.
const AUTH_BASE = "https://localhost:3000";

// The error every route function throws on failure. `status` is the HTTP
// status (0 if the server couldn't be reached); `detail` is the message.
class ApiError extends Error {
    constructor(status, detail) {
        super(detail);
        this.status = status;
        this.detail = detail;
    }
}

/*
 * Send a game request and normalize connection and HTTP errors for the UI.
 * JSON bodies get the correct content type, and successful responses return JSON.
 *
 *   method: "GET" or "POST"
 *   path:   the route, for example "/api/items"
 *   body:   (optional) a JavaScript object to send as JSON
 *
 * If the server answers with an error status (400, 404, ...), request()
 * throws an ApiError carrying FastAPI's {"detail": "..."} message, and the
 * UI shows that message in the Adventure log.
 */
async function request(method, path, body) {
    const options = { method, headers: {} };
    if (body !== undefined) {
        options.headers["Content-Type"] = "application/json";
        options.body = JSON.stringify(body);
    }

    let response;
    try {
        response = await fetch(API_BASE + path, options);
    } catch {
        // fetch() only throws when there is no response at all.
        throw new ApiError(0, `Can't reach the game server at ${API_BASE}. Is uvicorn running?`);
    }

    const data = await response.json().catch(() => ({}));
    if (!response.ok) {
        const detail = typeof data.detail === "string" ? data.detail : `${response.status} ${response.statusText}`;
        throw new ApiError(response.status, detail);
    }
    return data;
}

async function authRequest(path, body) {
    let response;
    try {
        response = await fetch(`${AUTH_BASE}${path}`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(body)
        });
    } catch {
        throw new ApiError(0, `Can't reach Node authentication at ${AUTH_BASE}. Is the HTTPS service running and trusted by this browser?`);
    }

    const data = await response.json().catch(() => ({}));
    if (!response.ok) {
        throw new ApiError(response.status, data.error || data.detail || `${response.status} ${response.statusText}`);
    }
    return data;
}

// Usernames go in the URL path, so encode them in case they contain spaces or "/".
const user = (username) => encodeURIComponent(username);

const server = {
    ApiError,

    register(credentials) {
        return authRequest("/api/auth/register", credentials);
    },

    login(credentials) {
        return authRequest("/api/auth/login", credentials);
    },

    // GET /api/items (FR-RTE-FAST-11) returns the item catalog.
    async getItems() {
        // A GET needs no request body or extra options.
        const response = await fetch(`${API_BASE}/api/items`);

        const data = await response.json();

        // fetch() resolves for HTTP errors, so convert a failure to ApiError.
        if (!response.ok) {
            throw new ApiError(response.status, data.detail);
        }

        return data;
    },


    // GET /api/game/session/{username} (FR-RTE-FAST-04)
    // Returns the player state from PRD §7.5: inventory, hp, maxHp,
    // chapelCredits and currentLocation.
    // Follow the four steps in getItems(). Do NOT use request() here.
    // The username goes in the path: build the URL with a template literal
    // and user(username).
    async getSession(username) {
        const response = await fetch(`${API_BASE}/api/game/session/${user(username)}`);
        const data = await response.json();
        if (!response.ok) {
            throw new ApiError(response.status, data.detail);
        }
        return data;
    },

    // POST /api/map/move/{username} (FR-RTE-FAST-05)
    // Body: {"destinationNode": "<landmark id>"}. Returns the room (PRD §7.3).
    // Then try a move that isn't allowed and find the 400 in the Network tab.
    async move(username, destinationNode) {
        return request("POST", `/api/map/move/${user(username)}`, { destinationNode });
    },

    // POST /api/combat/turn/{username} (FR-RTE-FAST-07)
    // `action` is "attack", "use_item" or "flee". `itemId` is only set for
    // "use_item". Check PRD §7.4 for the request body and the response.
    async combatTurn(username, action, itemId) {
        const payload = itemId ? { action, itemId } : { action };
        return request("POST", `/api/combat/turn/${user(username)}`, payload);
    },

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

// app.js uses GameApi for gameplay and AuthApi for Node registration/login.
const GameApi = USE_SERVER ? server : MockApi;
// Authentication always belongs to the Node service, even when testing the game mock.
const AuthApi = server;
