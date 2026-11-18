/*
 * app.js — OBU Campus Odyssey UI (Milestone 5).
 *
 * The page's look still comes from styles.css: the hidden state inputs
 * (#loc-*, #screen-*) and matching body classes (is-at-*, is-in-battle, ...)
 * decide which scene, map marker, open routes and overlay are showing.
 * This file sets those from the game's real state.
 *
 * All game data and every game rule come from GameApi (api.js). GameApi is
 * either the in-browser mock (mock-api.js) or your FastAPI server, depending
 * on USE_SERVER in api.js. This file never calls fetch() and keeps no copy of
 * the map, items or enemies.
 *
 * Your Milestone 5 work happens in api.js (see README.md §4).
 */
(() => {
  "use strict";

  const api = GameApi;
  const AUTH_TOKEN_KEY = "token";
  const AUTH_USERNAME_KEY = "username";
  const LEGACY_AUTH_TOKEN_KEY = "obu-campus-token";
  const authApi = AuthApi;
  const SATCHEL_SLOTS = 6;

  // Landmark id -> the short name styles.css uses (#loc-raley, body.is-at-raley, .scene-raley).
  const STATE_NAMES = {
    bison_hill: "bison", raley_chapel: "raley", geiger_center: "geiger", mabee_library: "mabee",
    woodward_hall: "woodward", parking_lot: "parking", thurmond_hall: "thurmond"
  };
  const SCREENS = { overworld: "is-overworld", battle: "is-in-battle", graduate: "is-graduated", gameover: "is-defeated" };
  const ITEM_ICONS = {
    chapel_voucher: "VOUCH", mug_of_coffee: "MUG", gc_burger: "FOOD", study_guide: "BOOK",
    library_card: "CARD", bison_pass: "PASS", graduation_gown: "GOWN", diploma_application: "FORM"
  };
  const ENEMY_AVATARS = { procrastination_monster: "enemy-monster", pop_quiz: "enemy-quiz", parking_ticket_enforcer: "enemy-enforcer" };

  const state = {
    landmarks: {},      // landmark id -> landmark (starting map, for names)
    items: {},          // itemId -> item
    enemies: {},        // enemyId -> enemy
    session: null,      // GET /api/game/session/{username}
    username: null,
    room: null,         // the room the player is in (PRD §7.3) plus landmarkId
    previousRoom: null, // where a flee sends the player back to
    combat: null,       // { enemy, enemyHp, lastLog } while a fight is active
    screen: "overworld",
    busy: false,
    worldReady: false
  };

  const $ = (id) => document.getElementById(id);

  function say(message, isError = false) {
    $("dialogue").textContent = message;
    $("dialogue").classList.toggle("is-error", isError);
  }

  // ---------- Requests ----------

  // Runs one GameApi action: ignores clicks while a request is pending and
  // shows the server's error message (error.detail) in the dialogue box.
  async function run(action) {
    if (state.busy) return;
    state.busy = true;
    $("game").setAttribute("aria-busy", "true");
    try {
      await action();
    } catch (error) {
      if (error && error.status === 401) {
        returnToLogin();
      } else if (error && error.detail) {
        say(error.detail, true);
      } else {
        say("Something went wrong. Check the browser console.", true);
        console.error(error);
      }
      render();
    } finally {
      state.busy = false;
      $("game").removeAttribute("aria-busy");
    }
  }

  async function refreshSession() {
    state.session = await api.getSession(state.username);
  }

  async function saveProgress() {
    if (!USE_SERVER) return true;

    try {
      const session = await api.getSession(state.username);
      const gameState = {
        currentRoom: session.currentLocation,
        hp: session.hp,
        chapelCredits: session.chapelCredits,
        inventory: session.inventory.map((item) => item.itemId)
      };
      await api.saveSession(state.username, gameState);
      return true;
    } catch (error) {
      if (error && error.status === 401) throw error;
      console.error("Couldn't save your game.", error);
      return false;
    }
  }

  function setAuthStatus(message, isError = false) {
    $("auth-status").textContent = message;
    $("auth-status").classList.toggle("is-error", isError);
  }

  function getAuthToken() {
    const token = sessionStorage.getItem(AUTH_TOKEN_KEY);
    if (token) return token;

    const legacyToken = sessionStorage.getItem(LEGACY_AUTH_TOKEN_KEY);
    if (legacyToken) sessionStorage.setItem(AUTH_TOKEN_KEY, legacyToken);
    return legacyToken;
  }

  function clearAuthentication() {
    sessionStorage.removeItem(AUTH_TOKEN_KEY);
    sessionStorage.removeItem(AUTH_USERNAME_KEY);
    sessionStorage.removeItem(LEGACY_AUTH_TOKEN_KEY);
  }

  function returnToLogin(message = "Please log in again.") {
    showLoginScreen(message, true);
  }

  function showLoginScreen(message, isError = false) {
    clearAuthentication();
    state.username = null;
    state.session = null;
    state.room = null;
    state.previousRoom = null;
    state.combat = null;
    state.screen = "overworld";
    $("login-password").value = "";
    $("auth-screen").hidden = false;
    $("game-app").hidden = true;
    showAuthPanel("login");
    if (message) setAuthStatus(message, isError);
  }

  function logout() {
    if (USE_SERVER) showLoginScreen("You have logged out.");
  }

  function showGame() {
    $("auth-screen").hidden = true;
    $("game-app").hidden = false;
    $("skip-link").focus();
  }

  function showAuthPanel(panel) {
    const showRegister = panel === "register";
    $("login-panel").hidden = showRegister;
    $("register-panel").hidden = !showRegister;
    $(showRegister ? "register-username" : "login-username").focus();
    setAuthStatus(showRegister
      ? "Create your student account to get started."
      : "Enter your campus credentials to continue.");
  }

  async function registerAccount() {
    const username = $("register-username");
    const email = $("register-email");
    const password = $("register-password");
    if (![username.value.trim(), email.value.trim(), password.value].every(Boolean)) {
      setAuthStatus("Fill in every field.", true);
      return;
    }
    if (![username, email, password].every((field) => field.reportValidity())) return;

    $("register-submit").disabled = true;
    setAuthStatus("Creating your student account…");
    try {
      await authApi.register({
        username: username.value.trim(),
        email: email.value.trim(),
        password: password.value
      });
      $("login-username").value = username.value.trim();
      $("login-password").value = "";
      password.value = "";
      showAuthPanel("login");
      setAuthStatus("Account created. Log in to start your campus journey.");
    } catch (error) {
      const message = {
        400: "Fill in every field.",
        409: "That username is taken.",
        0: `Can't reach the login server at ${NODE_BASE}. Is npm start running?`
      }[error.status];
      setAuthStatus(message || error.detail || "Registration failed. Check the Node.js service and try again.", true);
    } finally {
      $("register-submit").disabled = false;
    }
  }

  async function loginAccount() {
    const username = $("login-username");
    const password = $("login-password");
    if (!username.value.trim() || !password.value) {
      setAuthStatus("Enter a username and a password.", true);
      return;
    }
    if (![username, password].every((field) => field.reportValidity())) return;
    if (!state.worldReady) {
      setAuthStatus("Both Node authentication and FastAPI game services must be running to log in.", true);
      return;
    }

    $("login-submit").disabled = true;
    setAuthStatus("Verifying your credentials…");
    try {
      let result;
      try {
        result = await authApi.login({
          username: username.value.trim(),
          password: password.value
        });
      } catch (error) {
        password.value = "";
        setAuthStatus(
          error && error.status === 401
            ? "Invalid username or password."
            : error.detail || `Can't reach the login server at ${NODE_BASE}. Is npm start running?`,
          true
        );
        return;
      }

      state.username = result.user.username;
      sessionStorage.setItem(AUTH_TOKEN_KEY, result.token);
      sessionStorage.setItem(AUTH_USERNAME_KEY, state.username);
      try {
        await resumeGameForUser(state.username);
        password.value = "";
      } catch (error) {
        password.value = "";
        if (error && error.status === 401) {
          returnToLogin();
        } else {
          state.username = null;
          setAuthStatus(error.detail || "Could not start your game. Check both campus services.", true);
        }
      }
    } finally {
      $("login-submit").disabled = false;
    }
  }

  // ---------- The current room ----------
  // No route returns "the room I'm in", so the page keeps its own copy and
  // updates it from each response (README §9).

  function startingRoom(landmarkId) {
    const landmark = state.landmarks[landmarkId];
    const spawn = landmark.spawns.enemy;
    const enemy = spawn ? state.enemies[spawn.enemyId] : null;
    return {
      landmarkId,
      roomName: landmark.name,
      description: landmark.description,
      adjacentRooms: [...landmark.adjacentNodes],
      items: [...landmark.spawns.items],
      activeEnemy: enemy && { enemyId: enemy.enemyId, name: enemy.name, hp: enemy.hp, attack: enemy.attack, description: enemy.description, weakness: enemy.weakness }
    };
  }

  // Items left in the room after collecting `taken`: vouchers always go,
  // other items stay if the player already had one.
  function itemsLeftAfterCollect(roomItems, taken, heldBefore) {
    const left = [...roomItems];
    taken.forEach((id) => {
      if (id !== "chapel_voucher" && heldBefore.includes(id)) return;
      const index = left.indexOf(id);
      if (index !== -1) left.splice(index, 1);
    });
    return left;
  }

  const heldItemIds = () => (state.session ? state.session.inventory.map((item) => item.itemId) : []);
  const upper = (text) => text.toUpperCase();

  // ---------- Actions ----------

  function travel(destination) {
    run(async () => {
      const changedRoom = destination !== state.room.landmarkId;
      const room = await api.move(state.username, destination);
      state.previousRoom = state.room;
      state.room = { landmarkId: destination, ...room };
      let message = room.activeEnemy
        ? `${upper(room.roomName)}! ${room.activeEnemy.name} blocks the path.`
        : `You arrive at ${room.roomName}. What will you do?`;
      if (USE_SERVER && changedRoom) {
        const saved = await saveProgress();
        message += saved ? " Game saved." : " Couldn't save your game.";
        say(message, !saved);
      } else {
        say(message);
      }
      render();
    });
  }

  function collect(itemIds) {
    run(async () => {
      const heldBefore = heldItemIds();
      const result = await api.collect(state.username, itemIds);
      state.room = { ...state.room, items: itemsLeftAfterCollect(state.room.items, itemIds, heldBefore) };
      await refreshSession();
      say(`${result.message}. Chapel Credits: ${result.chapelCredits} / 8.`);
      render();
    });
  }

  function useItem(itemId) {
    run(async () => {
      const result = await api.useItem(state.username, itemId);
      await refreshSession();
      say(result.message);
      render();
    });
  }

  function dropItem(itemId) {
    run(async () => {
      const result = await api.dropItem(state.username, itemId);
      state.room = { ...state.room, items: result.roomItems };
      await refreshSession();
      say(result.message);
      render();
    });
  }

  function startCombat() {
    run(async () => {
      const result = await api.combatStart(state.username);
      state.combat = { enemy: state.room.activeEnemy, enemyHp: result.enemyHp, lastLog: result.log };
      state.screen = "battle";
      say(result.log);
      render();
      $("battle-attack").focus();
    });
  }

  // action is "attack", "use_item" or "flee"; itemId only for "use_item".
  function combatTurn(action, itemId) {
    run(async () => {
      const result = await api.combatTurn(state.username, action, itemId);

      if (result.outcome === "ongoing") {
        say(result.log);
        state.combat.enemyHp = result.enemyHp;
        state.combat.lastLog = result.log;
        await refreshSession();
        render();
        return;
      }

      const heldBefore = heldItemIds();
      state.combat = null;
      state.screen = "overworld";
      if (result.outcome === "victory") {
        // The enemy is gone and the items it guarded were collected.
        state.room = { ...state.room, items: itemsLeftAfterCollect(state.room.items, state.room.items, heldBefore), activeEnemy: null };
      } else if (result.outcome === "fled") {
        state.room = state.previousRoom;
      } else if (result.outcome === "defeat") {
        // The server has already started a new game at Bison Hill.
        state.previousRoom = null;
        state.room = startingRoom("bison_hill");
        state.screen = "gameover";
      }
      await refreshSession();
      if (USE_SERVER) {
        const saved = await saveProgress();
        say(
          `${result.log} ${saved ? "Game saved." : "Couldn't save your game."}`,
          result.outcome === "defeat" || !saved
        );
      } else {
        say(result.log, result.outcome === "defeat");
      }
      render();
      if (state.screen === "gameover") $("defeat-close").focus();
    });
  }

  function graduate() {
    run(async () => {
      const result = await api.graduate(state.username);
      $("graduation-message").textContent = result.message;
      state.screen = "graduate";
      say(result.message);
      render();
      $("graduation-close").focus();
    });
  }

  function startNewGame() {
    return run(async () => {
      await startGameForUser(state.username);
    });
  }

  async function startGameForUser(username) {
    const result = await api.startGame(username);
    const { landmark, items, activeEnemy } = result.location;
    state.username = username;
    state.combat = null;
    state.previousRoom = null;
    state.screen = "overworld";
    state.room = {
      landmarkId: landmark.id,
      roomName: landmark.name,
      description: landmark.description,
      adjacentRooms: [...landmark.adjacentNodes],
      items,
      activeEnemy
    };
    await refreshSession();
    say(`${result.message} WHAT WILL YOU DO? The campus is waiting, Bison.`);
    render();
  }

  async function resumeGameForUser(username) {
    const playerSession = await api.getSession(username);
    const location = playerSession.currentLocation;
    if (!state.landmarks[location]) {
      throw new Error(`Unknown saved campus location: ${location}`);
    }

    state.username = username;
    state.session = playerSession;
    state.combat = null;
    state.previousRoom = null;
    state.screen = "overworld";
    state.room = startingRoom(location);
    say(`Welcome back, ${username}. Your session is active at ${state.room.roomName}.`);
    render();
    showGame();
  }

  // ---------- Rendering ----------

  function pixelButton(label, onClick, disabled = false) {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "pixel-btn";
    button.textContent = label;
    button.disabled = disabled;
    button.addEventListener("click", onClick);
    return button;
  }

  function slot(icon, name, detail) {
    const div = document.createElement("div");
    div.className = "inventory-slot";
    div.innerHTML = `<span class="item-icon" aria-hidden="true"></span><span><strong></strong><small></small></span>`;
    div.querySelector(".item-icon").textContent = icon;
    div.querySelector("strong").textContent = name;
    div.querySelector("small").textContent = detail;
    return div;
  }

  // Keeps styles.css in sync: the state inputs and the matching body classes.
  function renderState() {
    const here = STATE_NAMES[state.room.landmarkId];
    $("player-name").textContent = state.username;
    $(`loc-${here}`).checked = true;
    $(`screen-${state.screen}`).checked = true;
    Object.values(STATE_NAMES).forEach((name) => document.body.classList.toggle(`is-at-${name}`, name === here));
    Object.entries(SCREENS).forEach(([screen, cls]) => document.body.classList.toggle(cls, screen === state.screen));
    $("footer-location").textContent = `${upper(state.room.roomName)} // ${state.screen === "battle" ? "IN BATTLE" : "EXPLORING"}`;

    // Map and route labels: only connected stops can be chosen.
    document.querySelectorAll("label.map-node-label, label.travel-label").forEach((label) => {
      const id = label.dataset.destination;
      const open = state.screen === "overworld" && state.room.adjacentRooms.includes(id);
      label.setAttribute("aria-disabled", String(!open));
      label.tabIndex = open ? 0 : -1;
    });
  }

  function renderHero() {
    const room = state.room;
    const article = document.querySelector(`.location-view[data-location="${room.landmarkId}"]`);
    if (!article) return;
    article.querySelector(".location-description").textContent = room.description;
    const tags = article.querySelector(".location-tags");
    const labels = [
      room.activeEnemy ? upper(room.activeEnemy.name) : "SAFE ZONE",
      room.items.length ? `${room.items.length} ITEM${room.items.length === 1 ? "" : "S"} HERE` : "NOTHING TO PICK UP",
      `${room.adjacentRooms.length} EXIT${room.adjacentRooms.length === 1 ? "" : "S"}`
    ];
    tags.replaceChildren(...labels.map((text) => { const span = document.createElement("span"); span.textContent = text; return span; }));
  }

  function renderVitals() {
    const session = state.session;
    if (!session) return;
    const hpPercent = Math.round((session.hp / session.maxHp) * 100);
    $("hp-value").textContent = `${session.hp} / ${session.maxHp}`;
    const hpFill = $("hp-meter").querySelector(".meter-fill");
    hpFill.style.width = `${hpPercent}%`;
    hpFill.className = `meter-fill ${hpPercent <= 25 ? "danger-fill" : hpPercent <= 50 ? "yellow-fill" : "hp-fill"}`;
    $("hp-meter").setAttribute("aria-valuemax", String(session.maxHp));
    $("hp-meter").setAttribute("aria-valuenow", String(session.hp));
    $("credit-value").textContent = `${session.chapelCredits} / 8`;
    $("credit-meter").querySelector(".meter-fill").style.width = `${(session.chapelCredits / 8) * 100}%`;
    $("credit-meter").setAttribute("aria-valuenow", String(session.chapelCredits));
    const hasForm = heldItemIds().includes("diploma_application");
    $("readiness-text").textContent = session.chapelCredits >= 8 && hasForm
      ? "Ready - report to Thurmond Hall"
      : `In progress - ${session.chapelCredits} of 8 credits${hasForm ? " + application" : ""}`;
  }

  function renderSatchel() {
    const grid = $("inventory-grid");
    const inventory = state.session ? state.session.inventory : [];
    const locked = state.screen !== "overworld";
    grid.replaceChildren(...inventory.map((item) => {
      const div = slot(ITEM_ICONS[item.itemId] || "ITEM", item.name, upper(item.type));
      const actions = document.createElement("span");
      actions.className = "slot-actions";
      if (item.type === "consumable") {
        const use = pixelButton("USE", () => useItem(item.itemId), locked);
        use.setAttribute("aria-label", `Use ${item.name}`);
        actions.append(use);
      }
      const drop = pixelButton("DROP", () => dropItem(item.itemId), locked);
      drop.setAttribute("aria-label", `Drop ${item.name}`);
      actions.append(drop);
      div.append(actions);
      return div;
    }));
    for (let i = inventory.length; i < SATCHEL_SLOTS; i++) {
      const empty = document.createElement("div");
      empty.className = "inventory-slot empty-slot";
      empty.setAttribute("aria-label", "Empty satchel slot");
      empty.textContent = "+ EMPTY";
      grid.append(empty);
    }
    $("slot-count").textContent = `${inventory.length} / ${Math.max(SATCHEL_SLOTS, inventory.length)} SLOTS`;
  }

  function renderRoomItems() {
    const room = state.room;
    const guarded = Boolean(room.activeEnemy);
    const locked = state.screen !== "overworld";
    const grid = $("room-items");
    grid.replaceChildren(...room.items.map((itemId) => {
      const item = state.items[itemId];
      const div = slot(ITEM_ICONS[itemId] || "ITEM", item.name, guarded ? `GUARDED BY ${upper(room.activeEnemy.name)}` : upper(item.type));
      const pick = pixelButton("PICK UP", () => collect([itemId]), guarded || locked);
      pick.setAttribute("aria-label", `Pick up ${item.name}`);
      const actions = document.createElement("span");
      actions.className = "slot-actions";
      actions.append(pick);
      div.append(actions);
      return div;
    }));
    if (!room.items.length) {
      const note = document.createElement("p");
      note.className = "item-note";
      note.textContent = "Nothing left to pick up here.";
      grid.append(note);
    }

    const actions = $("room-actions");
    actions.replaceChildren();
    if (room.items.length > 1) actions.append(pixelButton("PICK UP ALL", () => collect([...room.items]), guarded || locked));
    if (room.landmarkId === "thurmond_hall") actions.append(pixelButton("GRADUATE", graduate, locked));
  }

  function renderEncounter() {
    const enemy = state.combat ? state.combat.enemy : state.room.activeEnemy;
    const avatar = $("field-avatar");
    avatar.className = `enemy-avatar ${enemy ? ENEMY_AVATARS[enemy.enemyId] || "enemy-monster" : "enemy-monster"}`;
    avatar.hidden = !enemy;
    $("field-enemy-name").textContent = enemy ? upper(enemy.name) : "NO ENEMY HERE";
    $("field-enemy-stats").textContent = enemy ? `HP ${state.combat ? state.combat.enemyHp : enemy.hp} / ${enemy.hp} // ATTACK ${enemy.attack}` : "This stop is a safe zone.";
    $("field-enemy-fill").style.width = enemy ? `${((state.combat ? state.combat.enemyHp : enemy.hp) / enemy.hp) * 100}%` : "0%";
    $("start-combat").disabled = !state.room.activeEnemy || state.screen !== "overworld";
    $("field-log").textContent = `LOG // ${enemy ? enemy.description : "Explore campus. Enemies guard some of the items you need."}`;

    if (!state.combat) return;
    const { enemyHp, lastLog } = state.combat;
    const session = state.session || { hp: "—", inventory: [] };
    $("combat-dialog-title").textContent = upper(enemy.name);
    $("battle-stats").textContent = `ENEMY HP ${enemyHp} / ${enemy.hp} // ATTACK ${enemy.attack} // YOUR HP ${session.hp}`;
    $("battle-enemy-fill").style.width = `${(enemyHp / enemy.hp) * 100}%`;
    $("battle-flee").textContent = `FLEE (-${state.enemies[enemy.enemyId].fleeCost} HP)`;
    $("battle-log").textContent = `LOG // ${lastLog}`;
    // Only consumables and the enemy's weakness item do anything in a fight.
    const usable = session.inventory.filter((item) => item.type === "consumable" || item.itemId === enemy.weakness);
    $("battle-item").replaceChildren(...(usable.length ? usable : [{ itemId: "", name: "No usable items" }]).map((item) => {
      const option = document.createElement("option");
      option.value = item.itemId;
      option.textContent = item.name;
      return option;
    }));
    $("battle-item").disabled = usable.length === 0;
    $("battle-use").disabled = usable.length === 0;
  }

  function render() {
    if (!state.room) return;
    renderState();
    renderHero();
    renderVitals();
    renderSatchel();
    renderRoomItems();
    renderEncounter();
  }

  // ---------- Start-up ----------

  function bindEvents() {
    $("logout").hidden = !USE_SERVER;
    $("logout").addEventListener("click", logout);
    // The location and screen inputs only show state. The server decides where
    // the player is, so they can't be changed by clicking or with the keyboard.
    document.querySelectorAll('input[name="current_location"], input[name="screen"]').forEach((input) => { input.disabled = true; });

    // Route and map labels ask the server to move instead of flipping an input.
    const labelToLandmark = Object.fromEntries(Object.entries(STATE_NAMES).map(([id, name]) => [`loc-${name}`, id]));
    document.querySelectorAll("label.map-node-label, label.travel-label").forEach((label) => {
      label.dataset.destination = labelToLandmark[label.htmlFor];
      label.setAttribute("role", "button");
      const go = (event) => {
        event.preventDefault();
        if (label.getAttribute("aria-disabled") === "false") travel(label.dataset.destination);
      };
      label.addEventListener("click", go);
      label.addEventListener("keydown", (event) => { if (event.key === "Enter" || event.key === " ") go(event); });
    });

    $("odyssey").addEventListener("submit", (event) => event.preventDefault());
    $("show-register").addEventListener("click", () => showAuthPanel("register"));
    $("show-login").addEventListener("click", () => showAuthPanel("login"));
    $("register-submit").addEventListener("click", registerAccount);
    $("login-submit").addEventListener("click", loginAccount);
    $("login-password").addEventListener("keydown", (event) => {
      if (event.key === "Enter") loginAccount();
    });
    $("register-password").addEventListener("keydown", (event) => {
      if (event.key === "Enter") registerAccount();
    });
    $("new-game").addEventListener("click", startNewGame);
    $("start-combat").addEventListener("click", startCombat);
    $("battle-attack").addEventListener("click", () => combatTurn("attack"));
    $("battle-flee").addEventListener("click", () => combatTurn("flee"));
    $("battle-use").addEventListener("click", () => combatTurn("use_item", $("battle-item").value));
    $("graduation-close").addEventListener("click", startNewGame);
    // After a defeat the server has already reset the game.
    $("defeat-close").addEventListener("click", () => { state.screen = "overworld"; render(); });
  }

  async function init() {
    bindEvents();
    $("data-mode").textContent = USE_SERVER ? `Live: requests go to ${API_BASE}.` : "Mock data: responses come from mock-api.js, not the FastAPI server.";
    if (!USE_SERVER) {
      $("auth-screen").hidden = true;
      $("game-app").hidden = false;
    }
    try {
      const landmarks = await api.getLandmarks();
      const [items, enemies] = await Promise.all([api.getItems(), api.getEnemies()]);
      landmarks.forEach((landmark) => { state.landmarks[landmark.id] = landmark; });
      items.forEach((item) => { state.items[item.itemId] = item; });
      enemies.forEach((enemy) => { state.enemies[enemy.enemyId] = enemy; });
      state.worldReady = Object.keys(state.landmarks).length > 0;
    } catch (error) {
      setAuthStatus(error.detail || "Both Node authentication and FastAPI game services must be running.", true);
      return;
    }

    if (!state.worldReady) {
      setAuthStatus("The campus map is empty. Check the FastAPI game service.", true);
      return;
    }

    if (!USE_SERVER) {
      await startGameForUser("freshman");
      showGame();
      return;
    }

    const token = getAuthToken();
    if (!token) {
      clearAuthentication();
      setAuthStatus("Campus game data is ready. Node authentication must also be running to log in.");
      return;
    }

    let verification;
    try {
      verification = await authApi.verifyToken(token);
    } catch (error) {
      if (error && error.status === 401) {
        returnToLogin();
      } else {
        setAuthStatus(error.detail || "Could not verify your saved sign-in. Check both campus services.", true);
      }
      return;
    }

    if (!verification.valid || !verification.username) {
      returnToLogin();
      return;
    }

    const username = sessionStorage.getItem(AUTH_USERNAME_KEY) || verification.username;
    sessionStorage.setItem(AUTH_USERNAME_KEY, username);
    try {
      await resumeGameForUser(username);
    } catch (error) {
      if (error && error.status === 401) {
        returnToLogin();
      } else {
        setAuthStatus(error.detail || "Could not resume your campus session. Check the FastAPI service.", true);
        if (!error.detail) console.error(error);
      }
    }
  }

  init();
})();
