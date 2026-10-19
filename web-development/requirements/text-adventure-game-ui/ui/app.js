/*
 * app.js — UI logic for OBU Campus Odyssey (Milestone 4 scaffold).
 *
 * Students: you don't need to edit or read this file. All game data comes
 * from GameApi in api.js, which is either the FastAPI server or the
 * in-browser mock (see USE_SERVER in api.js).
 */
(() => {
    "use strict";

    const api = GameApi;
    const USERNAME = "freshman"; // Milestone 8 replaces this with the logged-in user.
    const LOG_LIMIT = 40;

    const ITEM_GLYPHS = {
        chapel_voucher: "⛪",
        mug_of_coffee: "☕",
        gc_burger: "🍔",
        study_guide: "📘",
        library_card: "🪪",
        bison_pass: "🎫",
        graduation_gown: "🎓",
        diploma_application: "📄",
    };

    const state = {
        landmarks: {}, // id -> landmark (starting map, for names)
        items: {},     // itemId -> item
        enemies: {},   // enemyId -> enemy
        session: null, // GET /api/game/session/{username}
        room: null,    // §7.3 room view plus landmarkId
        previousRoom: null, // where a flee sends the player back to
        combat: null,  // { enemy, enemyHp, lastLog } while a fight is active
        busy: false,
    };

    const $ = (id) => document.getElementById(id);
    const els = {
        main: $("main-content"),
        playerName: $("player-name"),
        hpValue: $("hp-value"),
        hpMax: $("hp-max"),
        hpBar: $("hp-bar"),
        creditsValue: $("credits-value"),
        creditPips: $("credit-pips"),
        themeToggle: $("theme-toggle"),
        newGame: $("new-game"),
        navList: $("nav-list"),
        navNote: $("nav-note"),
        mapList: $("map-list"),
        roomName: $("room-name"),
        roomInitials: $("room-initials"),
        roomDescription: $("room-description"),
        roomItems: $("room-items"),
        collectAll: $("collect-all"),
        guardedNote: $("guarded-note"),
        enemySection: $("enemy-section"),
        enemyName: $("enemy-name"),
        enemyDescription: $("enemy-description"),
        enemyHp: $("enemy-hp"),
        enemyAttack: $("enemy-attack"),
        enemyWeakness: $("enemy-weakness"),
        startCombat: $("start-combat"),
        graduateSection: $("graduate-section"),
        graduate: $("graduate"),
        combatSlot: $("combat-slot"),
        logList: $("log-list"),
        inventoryGrid: $("inventory-grid"),
        inventoryCount: $("inventory-count"),
        inventoryEmpty: $("inventory-empty"),
        endDialog: $("end-dialog"),
        dataMode: $("data-mode"),
    };

    const cloneTemplate = (id) => $(id).content.firstElementChild.cloneNode(true);

    // ================= Theme (dark mode) =================

    function storedTheme() {
        try { return localStorage.getItem("odyssey-theme"); } catch { return null; }
    }

    function applyTheme(theme) {
        document.documentElement.dataset.theme = theme;
        els.themeToggle.setAttribute("aria-pressed", String(theme === "dark"));
        try { localStorage.setItem("odyssey-theme", theme); } catch { /* storage unavailable */ }
    }

    function initTheme() {
        const saved = storedTheme();
        if (saved === "light" || saved === "dark") {
            document.documentElement.dataset.theme = saved;
        }
        const systemDark = window.matchMedia("(prefers-color-scheme: dark)");
        const syncToggle = () => {
            const effective = document.documentElement.dataset.theme || (systemDark.matches ? "dark" : "light");
            els.themeToggle.setAttribute("aria-pressed", String(effective === "dark"));
        };
        syncToggle();
        // Follow the system setting until the player picks a theme.
        systemDark.addEventListener("change", syncToggle);
        els.themeToggle.addEventListener("click", () => {
            applyTheme(els.themeToggle.getAttribute("aria-pressed") === "true" ? "light" : "dark");
        });
    }

    // ================= Request wrapper =================

    // Runs one API action, blocks double-clicks, and reports 400/404 errors in the log.
    async function run(action) {
        if (state.busy) return;
        state.busy = true;
        els.main.setAttribute("aria-busy", "true");
        try {
            await action();
        } catch (error) {
            if (error && error.detail) {
                log(error.detail, "error");
            } else {
                log("Something went wrong. Check the browser console.", "error");
                console.error(error);
            }
        } finally {
            state.busy = false;
            els.main.removeAttribute("aria-busy");
        }
    }

    async function refreshSession() {
        state.session = await api.getSession(USERNAME);
        renderStatus();
        renderInventory();
    }

    // No PRD route returns "the room I'm in", so the UI keeps its own copy of
    // the current room and updates it from each response.
    function setRoom(room) {
        state.room = room;
        renderRoom();
        renderNav();
    }

    // A room as it is at the start of a game (fresh copy, FR-PROG-04).
    function startingRoom(landmarkId) {
        const landmark = state.landmarks[landmarkId];
        const spawn = landmark.spawns.enemy;
        const enemy = spawn ? state.enemies[spawn.enemyId] : null;
        return {
            landmarkId,
            roomName: landmark.name,
            description: landmark.description,
            imageUrl: landmark.imageUrl,
            adjacentRooms: [...landmark.adjacentNodes],
            items: [...landmark.spawns.items],
            activeEnemy: enemy && {
                enemyId: enemy.enemyId, name: enemy.name, hp: enemy.hp, attack: enemy.attack,
                description: enemy.description, weakness: enemy.weakness,
            },
        };
    }

    // Items left in the room after collecting `taken`: vouchers always go,
    // other items stay if the player already had one (FR-RTE-FAST-10).
    function itemsLeftAfterCollect(roomItems, taken, heldBefore) {
        const left = [...roomItems];
        for (const id of taken) {
            if (id !== "chapel_voucher" && heldBefore.includes(id)) continue;
            const index = left.indexOf(id);
            if (index !== -1) left.splice(index, 1);
        }
        return left;
    }

    const heldItemIds = () => (state.session ? state.session.inventory.map((item) => item.itemId) : []);

    // ================= Rendering =================

    function renderStatus() {
        if (!state.session) return;
        const { hp, maxHp, chapelCredits } = state.session;
        els.playerName.textContent = USERNAME;
        els.hpValue.textContent = hp;
        els.hpMax.textContent = maxHp;
        const percent = Math.round((hp / maxHp) * 100);
        els.hpBar.style.width = `${percent}%`;
        els.hpBar.classList.toggle("is-low", percent <= 30);

        els.creditsValue.textContent = chapelCredits;
        els.creditPips.replaceChildren(...Array.from({ length: 8 }, (_, i) => {
            const pip = document.createElement("li");
            pip.className = i < chapelCredits ? "pip is-filled" : "pip";
            return pip;
        }));
    }

    function renderNav() {
        const inCombat = Boolean(state.combat);
        els.navNote.hidden = !inCombat;
        els.navList.replaceChildren(...state.room.adjacentRooms.map((id) => {
            const li = cloneTemplate("tpl-nav-item");
            const button = li.querySelector("button");
            li.querySelector(".nav-label").textContent = state.landmarks[id].name;
            button.disabled = inCombat;
            button.addEventListener("click", () => onMove(id));
            return li;
        }));

        els.mapList.replaceChildren(...Object.values(state.landmarks).map((landmark) => {
            const li = document.createElement("li");
            li.textContent = landmark.name;
            if (landmark.id === state.room.landmarkId) {
                li.className = "is-current";
                li.setAttribute("aria-current", "location");
                const here = document.createElement("span");
                here.className = "visually-hidden";
                here.textContent = " (you are here)";
                li.append(here);
            } else if (state.room.adjacentRooms.includes(landmark.id)) {
                li.className = "is-adjacent";
            }
            return li;
        }));
    }

    function initials(name) {
        return name.replace(/\(.*\)/, "").trim().split(/\s+/).map((w) => w[0]).join("").slice(0, 2).toUpperCase();
    }

    function renderRoom() {
        const room = state.room;
        const enemy = room.activeEnemy;
        const inCombat = Boolean(state.combat);

        els.roomName.textContent = room.roomName;
        els.roomInitials.textContent = initials(room.roomName);
        els.roomDescription.textContent = room.description;

        // Items (FR-INV-01, FR-INV-04)
        const guarded = Boolean(enemy);
        els.guardedNote.hidden = !(guarded && room.items.length);
        els.guardedNote.textContent = guarded ? `${enemy.name} is guarding these items. Defeat it to collect them.` : "";
        els.collectAll.hidden = room.items.length === 0;
        els.collectAll.disabled = guarded;

        if (room.items.length === 0) {
            const empty = document.createElement("li");
            empty.className = "panel-note";
            empty.textContent = "Nothing left to pick up here.";
            els.roomItems.replaceChildren(empty);
        } else {
            els.roomItems.replaceChildren(...room.items.map((itemId) => {
                const item = state.items[itemId];
                const li = cloneTemplate("tpl-room-item");
                li.querySelector(".item-glyph").textContent = ITEM_GLYPHS[itemId] || "•";
                li.querySelector(".room-item-name").textContent = item.name;
                const button = li.querySelector("button");
                button.disabled = guarded;
                button.setAttribute("aria-label", `Pick up ${item.name}`);
                button.addEventListener("click", () => onCollect([itemId]));
                return li;
            }));
        }

        // Enemy
        els.enemySection.hidden = !enemy;
        if (enemy) {
            els.enemyName.textContent = enemy.name;
            els.enemyDescription.textContent = enemy.description;
            els.enemyHp.textContent = enemy.hp;
            els.enemyAttack.textContent = enemy.attack;
            els.enemyWeakness.textContent = enemy.weakness ? state.items[enemy.weakness].name : "Nothing";
            els.startCombat.disabled = inCombat;
        }

        // Graduation (FR-PROG-02)
        els.graduateSection.hidden = room.landmarkId !== "thurmond_hall";
    }

    function renderInventory() {
        if (!state.session) return;
        const inventory = state.session.inventory;
        els.inventoryCount.textContent = inventory.length;
        els.inventoryEmpty.hidden = inventory.length > 0;
        els.inventoryGrid.replaceChildren(...inventory.map((item) => {
            const li = cloneTemplate("tpl-inventory-item");
            li.querySelector(".item-glyph").textContent = ITEM_GLYPHS[item.itemId] || "•";
            const badge = li.querySelector(".type-badge");
            badge.textContent = item.type;
            badge.dataset.type = item.type;
            li.querySelector(".inventory-item-name").textContent = item.name;
            li.querySelector(".inventory-item-description").textContent = item.description;

            const useButton = li.querySelector('[data-action="use"]');
            const dropButton = li.querySelector('[data-action="drop"]');
            useButton.hidden = item.type !== "consumable";
            useButton.setAttribute("aria-label", `Use ${item.name}`);
            dropButton.setAttribute("aria-label", `Drop ${item.name}`);
            dropButton.disabled = Boolean(state.combat);
            useButton.addEventListener("click", () => onUse(item.itemId));
            dropButton.addEventListener("click", () => onDrop(item.itemId));
            return li;
        }));
    }

    function renderCombat() {
        if (!state.combat) {
            els.combatSlot.replaceChildren();
            return;
        }
        let panel = els.combatSlot.firstElementChild;
        if (!panel) {
            panel = cloneTemplate("tpl-combat");
            panel.querySelectorAll("[data-combat]").forEach((button) => {
                button.addEventListener("click", () => onCombatAction(button.dataset.combat));
            });
            els.combatSlot.replaceChildren(panel);
        }

        const { enemy, enemyHp, lastLog } = state.combat;
        // The session is missing until getSession works (TODO 1). Draw the fight anyway.
        const session = state.session || { hp: "—", maxHp: 0, inventory: [] };
        const { hp, maxHp } = session;
        panel.querySelector(".combat-enemy-name").textContent = enemy.name;
        panel.querySelector(".combat-enemy-label").textContent = enemy.name;
        panel.querySelector(".combat-player-hp").textContent = hp;
        panel.querySelector(".combat-enemy-hp").textContent = enemyHp;
        panel.querySelector(".combat-player-bar").style.width = maxHp ? `${Math.round((hp / maxHp) * 100)}%` : "0%";
        panel.querySelector(".combat-enemy-bar").style.width = `${Math.round((enemyHp / enemy.hp) * 100)}%`;
        panel.querySelector(".flee-cost").textContent = `(−${state.enemies[enemy.enemyId].fleeCost} HP)`;
        panel.querySelector(".combat-last").textContent = lastLog;

        // Only consumables and the enemy's weakness do anything in a fight.
        const usable = session.inventory.filter((item) => item.type === "consumable" || item.itemId === enemy.weakness);
        const select = panel.querySelector("#combat-item");
        const useButton = panel.querySelector('[data-combat="use_item"]');
        select.replaceChildren(...(usable.length ? usable : [{ itemId: "", name: "No usable items" }]).map((item) => {
            const option = document.createElement("option");
            option.value = item.itemId;
            option.textContent = item.name;
            return option;
        }));
        select.disabled = usable.length === 0;
        useButton.disabled = usable.length === 0;
    }

    function renderAll() {
        renderStatus();
        renderNav();
        renderRoom();
        renderInventory();
        renderCombat();
    }

    function log(message, kind = "info") {
        const li = document.createElement("li");
        li.className = `log-entry log-${kind}`;
        const time = document.createElement("time");
        const now = new Date();
        time.dateTime = now.toISOString();
        time.textContent = now.toLocaleTimeString([], { hour: "numeric", minute: "2-digit" });
        const text = document.createElement("span");
        text.textContent = message;
        li.append(time, text);
        els.logList.prepend(li);
        while (els.logList.children.length > LOG_LIMIT) els.logList.lastElementChild.remove();
    }

    function focusRoom() {
        els.roomName.focus();
    }

    // ================= Actions =================

    function onMove(destinationNode) {
        run(async () => {
            const room = await api.move(USERNAME, destinationNode);
            state.previousRoom = state.room;
            setRoom({ landmarkId: destinationNode, ...room });
            log(`You walk to ${room.roomName}.`);
            if (room.activeEnemy) log(`${room.activeEnemy.name} blocks your way!`, "warning");
            focusRoom();
        });
    }

    function onCollect(itemIds) {
        run(async () => {
            const heldBefore = heldItemIds();
            const result = await api.collect(USERNAME, itemIds);
            log(`${result.message}. Chapel Credits: ${result.chapelCredits} / 8.`, "success");
            setRoom({ ...state.room, items: itemsLeftAfterCollect(state.room.items, itemIds, heldBefore) });
            await refreshSession();
        });
    }

    function onUse(itemId) {
        run(async () => {
            const result = await api.useItem(USERNAME, itemId);
            log(result.message, "success");
            await refreshSession();
        });
    }

    function onDrop(itemId) {
        run(async () => {
            const result = await api.dropItem(USERNAME, itemId);
            log(result.message);
            setRoom({ ...state.room, items: result.roomItems });
            await refreshSession();
        });
    }

    function onStartCombat() {
        run(async () => {
            const result = await api.combatStart(USERNAME);
            state.combat = { enemy: state.room.activeEnemy, enemyHp: result.enemyHp, lastLog: result.log };
            log(result.log, "warning");
            renderAll();
            els.combatSlot.querySelector('[data-combat="attack"]').focus();
        });
    }

    function onCombatAction(action) {
        run(async () => {
            const itemId = action === "use_item" ? els.combatSlot.querySelector("#combat-item").value : undefined;
            const result = await api.combatTurn(USERNAME, action, itemId);
            log(result.log, { victory: "success", defeat: "error", fled: "warning" }[result.outcome] || "info");

            if (result.outcome === "ongoing") {
                state.combat.enemyHp = result.enemyHp;
                state.combat.lastLog = result.log;
                await refreshSession();
                renderCombat();
                return;
            }

            const heldBefore = heldItemIds();
            state.combat = null;
            if (result.outcome === "victory") {
                // The enemy is gone and its items were collected (FR-INV-04).
                const items = itemsLeftAfterCollect(state.room.items, state.room.items, heldBefore);
                setRoom({ ...state.room, items, activeEnemy: null });
            } else if (result.outcome === "fled") {
                setRoom(state.previousRoom); // FR-CMB-02: back to the previous room
            } else if (result.outcome === "defeat") {
                state.previousRoom = null;
                setRoom(startingRoom("bison_hill")); // FR-CMB-04: a new game has started
            }
            await refreshSession();
            renderCombat();
            if (result.outcome === "defeat") {
                showEndScreen("tpl-gameover", { message: result.log });
            } else {
                focusRoom();
            }
        });
    }

    function onGraduate() {
        run(async () => {
            const result = await api.graduate(USERNAME);
            log(result.message, "success");
            showEndScreen("tpl-win", {
                message: result.message,
                credits: `${state.session.chapelCredits} / 8`,
                hp: `${state.session.hp} / ${state.session.maxHp}`,
            });
        });
    }

    function startNewGame() {
        return run(async () => {
            const result = await api.startGame(USERNAME);
            const { landmark, items, activeEnemy } = result.location;
            state.combat = null;
            state.previousRoom = null;
            els.logList.replaceChildren();
            log(result.message);
            setRoom({
                landmarkId: landmark.id,
                roomName: landmark.name,
                description: landmark.description,
                imageUrl: landmark.imageUrl,
                adjacentRooms: [...landmark.adjacentNodes],
                items,
                activeEnemy,
            });
            renderCombat();
            focusRoom();
            await refreshSession();
        });
    }

    // ================= End screens (win / game over) =================

    function showEndScreen(templateId, data) {
        const screen = cloneTemplate(templateId);
        screen.querySelector(".end-message").textContent = data.message;
        if (data.credits) screen.querySelector(".end-credits").textContent = data.credits;
        if (data.hp) screen.querySelector(".end-hp").textContent = data.hp;

        const dialog = els.endDialog;
        dialog.replaceChildren(screen);
        dialog.className = `end-dialog ${templateId === "tpl-win" ? "is-win" : "is-lose"}`;
        dialog.querySelector("[data-end]").addEventListener("click", () => dialog.close());
        // Game over has already reset the session (FR-CMB-04); a win starts a new game.
        dialog.addEventListener("close", () => {
            if (templateId === "tpl-win") startNewGame();
            else focusRoom();
        }, { once: true });
        dialog.showModal();
    }

    // ================= Start-up =================

    async function init() {
        initTheme();
        els.newGame.addEventListener("click", startNewGame);
        els.collectAll.addEventListener("click", () => onCollect([...state.room.items]));
        els.startCombat.addEventListener("click", onStartCombat);
        els.graduate.addEventListener("click", onGraduate);

        els.dataMode.textContent = USE_SERVER ? `Live: requests go to ${API_BASE}.` : "Mock data: responses come from mock-api.js, not the FastAPI server.";

        await run(async () => {
            // getLandmarks() goes first: it reports "can't reach the server" clearly.
            const landmarks = await api.getLandmarks();
            const [items, enemies] = await Promise.all([api.getItems(), api.getEnemies()]);
            state.landmarks = Object.fromEntries(landmarks.map((l) => [l.id, l]));
            state.items = Object.fromEntries(items.map((i) => [i.itemId, i]));
            state.enemies = Object.fromEntries(enemies.map((e) => [e.enemyId, e]));
        });
        if (Object.keys(state.landmarks).length) await startNewGame();
    }

    init();
})();
