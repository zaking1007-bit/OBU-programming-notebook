/*
 * app.js — the scoreboard page for the integration tutorial.
 *
 * You write the three functions under "Talking to the server", one step at
 * a time, following README.md. Everything else (finding the page elements,
 * showing messages, the button handlers) is already done.
 */

const API_BASE = "http://localhost:8001"; // address of the server

// ---------- Page helpers (provided) ----------

const playerList = document.querySelector("#player-list"); // grabbing variable that stores "player-list"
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

// ---------- Talking to the server (you write these) ----------

// One helper that does every step of a request.
//   method: "GET" or "POST"
//   path:   the route, for example "/api/players"
//   body:   (optional) a JavaScript object to send as JSON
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
        throw new Error(`Can't reach the server at ${API_BASE}. Is uvicorn running?`);
    }

    const data = await response.json();
    if (!response.ok) {
        const message = typeof data.detail === "string" ? data.detail : `${response.status} ${response.statusText}`;
        throw new Error(message);
    }
    return data;
}

// STEP 2: GET /api/players returns every player.
function getPlayers() {
    return request("GET", "/api/players");
}

// STEP 3: GET /api/players/{username} returns one player.
function getPlayer(username) {
    return request("GET", `/api/players/${encodeURIComponent(username)}`);
}

// STEP 4: POST /api/points/{username} with the body {"points": 5}.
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
