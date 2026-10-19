/*
 * app.js — the scoreboard page for the integration tutorial, FINISHED.
 *
 * This is what start/app.js looks like after step 6 of README.md. Use it to
 * check your work, not as a shortcut: the point of the tutorial is typing
 * each step yourself and watching what changes in DevTools.
 */

const API_BASE = "http://localhost:8001";

// ---------- Page helpers (provided) ----------

const playerList = document.querySelector("#player-list");
const usernameInput = document.querySelector("#username");
const pointsInput = document.querySelector("#points");
const messages = document.querySelector("#messages");

// Adds a line to the Messages list, newest first. Errors are shown in red.
function show(text, isError = false) {
    const item = document.createElement("li");
    item.textContent = text;
    if (isError) item.className = "error";
    messages.prepend(item);
}

// Draws the list of players.
function showPlayers(players) {
    playerList.replaceChildren(...players.map((player) => {
        const item = document.createElement("li");
        item.textContent = `${player.username}: ${player.points} points`;
        return item;
    }));
}

// ---------- Talking to the server ----------

// STEP 6: one helper that does every step of a request.
//   method: "GET" or "POST"
//   path:   the route, for example "/api/players"
//   body:   (optional) a JavaScript object to send as JSON
async function request(method, path, body) {
    // Build the options for fetch(). Only a request with a body needs the
    // JSON header and the stringified body.
    const options = { method, headers: {} };
    if (body !== undefined) {
        options.headers["Content-Type"] = "application/json";
        options.body = JSON.stringify(body);
    }

    // 1. Send the request. fetch() only throws when there's no response at all.
    let response;
    try {
        response = await fetch(API_BASE + path, options);
    } catch {
        throw new Error(`Can't reach the server at ${API_BASE}. Is uvicorn running?`);
    }

    // 2. Read the JSON body.
    const data = await response.json();

    // 3. Check the status. FastAPI's errors look like {"detail": "..."}, but
    //    for a 422 the detail is a list, so fall back to the status text.
    if (!response.ok) {
        const message = typeof data.detail === "string" ? data.detail : `${response.status} ${response.statusText}`;
        throw new Error(message);
    }

    // 4. Hand the data back.
    return data;
}

// STEP 2, rewritten in step 6: GET /api/players
function getPlayers() {
    return request("GET", "/api/players");
}

// STEP 3, rewritten in step 6: GET /api/players/{username}
function getPlayer(username) {
    return request("GET", `/api/players/${encodeURIComponent(username)}`);
}

// STEP 4, rewritten in step 6: POST /api/points/{username} with {"points": 5}
function addPoints(username, points) {
    return request("POST", `/api/points/${encodeURIComponent(username)}`, { points });
}

// ---------- Buttons (provided) ----------
// Each button calls one of your functions. If your function throws an
// error, the catch block shows the error's message in red.

document.querySelector("#load-players").addEventListener("click", async () => {
    try {
        const players = await getPlayers();
        showPlayers(players);
        show(`Loaded ${players.length} players.`);
    } catch (error) {
        show(error.message, true);
    }
});

document.querySelector("#look-up").addEventListener("click", async () => {
    try {
        const player = await getPlayer(usernameInput.value);
        show(`${player.username} has ${player.points} points.`);
    } catch (error) {
        show(error.message, true);
    }
});

document.querySelector("#add-points").addEventListener("click", async () => {
    try {
        const player = await addPoints(usernameInput.value, Number(pointsInput.value));
        show(`${player.username} now has ${player.points} points.`);
    } catch (error) {
        show(error.message, true);
    }
});

document.querySelector("#api-base").textContent = API_BASE;
