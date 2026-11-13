/*
 * api.js — connects the game UI to the FastAPI backend (Milestone 5, FR-INT-01/02).
 *
 * THIS IS THE ONLY FILE YOU EDIT. app.js calls the functions in `server`
 * below; you don't need to read app.js or mock-api.js.
 *
 * How it works
 * ------------
 * - USE_SERVER = false: the whole game runs on mock-api.js, a fake backend
 *   that lives in the browser. Use this to see how the game should behave.
 * - USE_SERVER = true: every call goes to your FastAPI server at API_BASE.
 *   The game uses one or the other, never a mix, so the two never disagree
 *   about where the player is.
 *
 * Your tasks (details in README.md, section 4)
 * ----------
 * 1. Start your FastAPI server, set USE_SERVER to true, and reload the page.
 *    It fails with "TODO 1" in the Adventure log. That's expected.
 * 2. Read the worked example, getItems(). It calls fetch() directly.
 * 3. TODO 1: write getSession() the same way, with fetch() directly.
 * 4. Read request(). It packages the same steps so every route can share them.
 * 5. TODO 2 and TODO 3: write move() and combatTurn() using request().
 * 6. Optional stretch: rewrite collect() with fetch() directly.
 *
 * After each step, reload the page, try the feature, and look at the request
 * in your browser's DevTools Network tab: method, URL, request body, status
 * and response.
 */

const USE_SERVER = true;
const API_PROTOCOL =
    typeof window !== "undefined" &&
    new URLSearchParams(window.location.search).get("api") === "https"
        ? "https"
        : "http";
const API_BASE = `${API_PROTOCOL}://localhost:8000`;
const AUTH_BASE = "http://localhost:3000";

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
 * request() — read this AFTER you finish TODO 1.
 *
 * It does what you wrote by hand in getSession(), for any route:
 *   - adds a JSON body and the Content-Type header when there is one
 *   - turns "the server couldn't be reached" into a clear message
 *   - turns error responses (400, 404, ...) into an ApiError
 *
 * request() sends one HTTP request and returns the JSON response body.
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
        throw new ApiError(0, `Can't reach the server at ${API_BASE}. Is uvicorn running?`);
    }

    const data = await response.json().catch(() => ({}));
    if (!response.ok) {
        const detail = typeof data.detail === "string" ? data.detail : `${response.status} ${response.statusText}`;
        throw new ApiError(response.status, detail);
    }
    return data;
}

// Throws the "not connected yet" error for an unfinished TODO.
function notConnected(todo, route) {
    throw new ApiError(0, `${todo}: connect this to ${route} in api.js.`);
}

async function authRequest(method, path, body) {
    const options = { method, headers: {} };
    if (body !== undefined) {
        options.headers["Content-Type"] = "application/json";
        options.body = JSON.stringify(body);
    }

    let response;
    try {
        response = await fetch(`${AUTH_BASE}${path}`, options);
    } catch {
        throw new ApiError(0, `Can't reach Node authentication at ${AUTH_BASE}. Is the HTTP service running?`);
    }

    const data = await response.json().catch(() => ({}));
    if (!response.ok) {
        const detail = data.error || data.detail || `${response.status} ${response.statusText}`;
        throw new ApiError(response.status, detail);
    }
    return data;
}

// Usernames go in the URL path, so encode them in case they contain spaces or "/".
const user = (username) => encodeURIComponent(username);

const server = {
    ApiError,

    register(credentials) {
        return authRequest("POST", "/api/auth/register", credentials);
    },

    login(credentials) {
        return authRequest("POST", "/api/auth/login", credentials);
    },

    verifyToken(token) {
        return authRequest("GET", `/api/auth/verify/${encodeURIComponent(token)}`);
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
    // ---------- TODO 1: fetch() by hand, with a path parameter ----------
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

    // ---------- TODO 2: a POST with a JSON body, using request() ----------
    // POST /api/map/move/{username} (FR-RTE-FAST-05)
    // Body: {"destinationNode": "<landmark id>"}. Returns the room (PRD §7.3).
    // Then try a move that isn't allowed and find the 400 in the Network tab.
    async move(username, destinationNode) {
        return request("POST", `/api/map/move/${user(username)}`, { destinationNode });
    },

    // ---------- TODO 3: on your own, using request() ----------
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
