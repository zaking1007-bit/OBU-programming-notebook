/*
 * mock-api.js — a client-side stand-in for the FastAPI game engine.
 *
 * Each function below matches one FastAPI route from PRD §5.6.2 and resolves
 * with the response shape from PRD §7. Failures reject with an ApiError that
 * carries the HTTP status and FastAPI's {"detail": "..."} message.
 *
 * Students: you don't need to read or edit this file. It is used when
 * USE_SERVER is false in api.js.
 *
 * The data below is a copy of backend/fastapi/instructor/{landmarks,items,enemies}.json.
 */
const MockApi = (() => {
    "use strict";

    const LANDMARKS = [
        { id: "bison_hill", name: "Bison Hill (The Hub)", description: "The green center of campus, surrounded by OBU's historic columns. This is your safe zone and starting point.", imageUrl: "/assets/bison_hill.jpg", adjacentNodes: ["raley_chapel", "geiger_center", "mabee_library"], spawns: { items: [], enemy: null } },
        { id: "raley_chapel", name: "Raley Chapel", description: "The tall spire of Raley Chapel dominates the skyline. Inside, students assemble for chapel services.", imageUrl: "/assets/raley_chapel.jpg", adjacentNodes: ["bison_hill"], spawns: { items: ["chapel_voucher", "chapel_voucher"], enemy: { enemyId: "procrastination_monster", name: "Procrastination Monster", hp: 40, attack: 8 } } },
        { id: "geiger_center", name: "Geiger Center", description: "The bustling student center. The cafeteria and coffee shop are here, offering sustenance for tired students.", imageUrl: "/assets/geiger_center.jpg", adjacentNodes: ["bison_hill", "woodward_hall"], spawns: { items: ["mug_of_coffee", "gc_burger", "chapel_voucher"], enemy: { enemyId: "procrastination_monster", name: "Procrastination Monster", hp: 40, attack: 8 } } },
        { id: "mabee_library", name: "Mabee Learning Center", description: "A quiet study zone filled with books and research materials. The deep archives require a Library Card to access.", imageUrl: "/assets/mabee_library.jpg", adjacentNodes: ["bison_hill", "thurmond_hall"], spawns: { items: ["study_guide", "library_card", "chapel_voucher"], enemy: null } },
        { id: "woodward_hall", name: "Woodward Hall", description: "Academic classrooms where lectures and pop quizzes happen. Study hard or suffer the consequences!", imageUrl: "/assets/woodward_hall.jpg", adjacentNodes: ["geiger_center", "parking_lot"], spawns: { items: ["chapel_voucher", "chapel_voucher", "graduation_gown"], enemy: { enemyId: "pop_quiz", name: "Pop Quiz", hp: 30, attack: 12 } } },
        { id: "parking_lot", name: "Campus Parking Lot", description: "A dangerous expanse of asphalt where the Parking Ticket Enforcer roams. Watch your parking meter!", imageUrl: "/assets/parking_lot.jpg", adjacentNodes: ["woodward_hall", "thurmond_hall"], spawns: { items: ["chapel_voucher", "chapel_voucher"], enemy: { enemyId: "parking_ticket_enforcer", name: "Parking Ticket Enforcer", hp: 45, attack: 10 } } },
        { id: "thurmond_hall", name: "Thurmond Hall (Registrar's Office)", description: "The final destination. Present 8 Chapel Credits and your Diploma Application here to graduate!", imageUrl: "/assets/thurmond_hall.jpg", adjacentNodes: ["mabee_library", "parking_lot"], spawns: { items: ["diploma_application", "bison_pass"], enemy: null } },
    ];

    const ITEMS = [
        { itemId: "chapel_voucher", name: "Chapel Credit Voucher", type: "quest", description: "Proof of chapel attendance. Collect 8 to graduate.", effectValue: 1 },
        { itemId: "mug_of_coffee", name: "Mug of Coffee", type: "consumable", description: "A hot mug of coffee from the Geiger Center. Restores 20 HP.", effectValue: 20 },
        { itemId: "gc_burger", name: "GC Burger", type: "consumable", description: "A hearty burger from the Geiger Center cafeteria. Restores 35 HP.", effectValue: 35 },
        { itemId: "study_guide", name: "Study Guide", type: "gear", description: "A comprehensive study guide. Boosts attack power against Pop Quizzes by 10.", effectValue: 10 },
        { itemId: "library_card", name: "Library Card", type: "key", description: "Required to access the deep archives in Mabee Library.", effectValue: 0 },
        { itemId: "bison_pass", name: "Bison Pass", type: "gear", description: "Protects against the Parking Ticket Enforcer. Reduces incoming damage by 5.", effectValue: 5 },
        { itemId: "graduation_gown", name: "Graduation Gown", type: "gear", description: "Legendary armor. Reduces damage from all campus enemies by 8.", effectValue: 8 },
        { itemId: "diploma_application", name: "Diploma Application", type: "quest", description: "The final form needed to graduate. Present this at Thurmond Hall with 8 Chapel Credits.", effectValue: 0 },
    ];

    const ENEMIES = [
        { enemyId: "procrastination_monster", name: "Procrastination Monster", hp: 40, attack: 8, description: "A blob of social media notifications and unfinished to-do lists. It drains your motivation.", weakness: null, fleeCost: 10 },
        { enemyId: "pop_quiz", name: "Pop Quiz", hp: 30, attack: 12, description: "An unannounced exam that deals psychic damage. Weak against Study Guides.", weakness: "study_guide", fleeCost: 10 },
        { enemyId: "parking_ticket_enforcer", name: "Parking Ticket Enforcer", hp: 45, attack: 10, description: "A stern figure with a clipboard. Drains your wallet and HP. Weak against the Bison Pass.", weakness: "bison_pass", fleeCost: 10 },
    ];

    const MAX_HP = 100;
    const CREDITS_TO_GRADUATE = 8;
    const START_LOCATION = "bison_hill";
    const FAKE_LATENCY_MS = 120; // stays under the PRD §8 150 ms budget

    const landmarksById = Object.fromEntries(LANDMARKS.map((l) => [l.id, l]));
    const itemsById = Object.fromEntries(ITEMS.map((i) => [i.itemId, i]));
    const enemiesById = Object.fromEntries(ENEMIES.map((e) => [e.enemyId, e]));

    // In-memory session store keyed by username, like the FastAPI service.
    const sessions = {};

    class ApiError extends Error {
        constructor(status, detail) {
            super(detail);
            this.status = status;
            this.detail = detail;
        }
    }

    // ---------- helpers ----------

    function respond(body) {
        // Copy the body so the UI can never change server state by accident.
        const copy = JSON.parse(JSON.stringify(body));
        return new Promise((resolve) => setTimeout(() => resolve(copy), FAKE_LATENCY_MS));
    }

    function fail(status, detail) {
        return new Promise((_, reject) => setTimeout(() => reject(new ApiError(status, detail)), FAKE_LATENCY_MS));
    }

    // FR-PROG-04: every player gets a fresh copy of the rooms.
    function freshRooms() {
        const rooms = {};
        for (const l of LANDMARKS) {
            rooms[l.id] = { items: [...l.spawns.items], enemyId: l.spawns.enemy ? l.spawns.enemy.enemyId : null };
        }
        return rooms;
    }

    function newSession(username) {
        return {
            username,
            hp: MAX_HP,
            maxHp: MAX_HP,
            chapelCredits: 0,
            inventory: [],
            location: START_LOCATION,
            previousLocation: START_LOCATION,
            rooms: freshRooms(),
            combat: null,
        };
    }

    function getOrCreate(username) {
        if (!sessions[username]) sessions[username] = newSession(username);
        return sessions[username];
    }

    function activeEnemyFor(session, landmarkId) {
        const enemyId = session.rooms[landmarkId].enemyId;
        if (!enemyId) return null;
        const e = enemiesById[enemyId];
        return { enemyId: e.enemyId, name: e.name, hp: e.hp, attack: e.attack, description: e.description, weakness: e.weakness };
    }

    // §7.3 room shape, using the player's own copy of the room.
    function roomView(session, landmarkId) {
        const l = landmarksById[landmarkId];
        return {
            roomName: l.name,
            description: l.description,
            imageUrl: l.imageUrl,
            adjacentRooms: [...l.adjacentNodes],
            items: [...session.rooms[landmarkId].items],
            activeEnemy: activeEnemyFor(session, landmarkId),
        };
    }

    // FR-PROG-03: vouchers become credits; other items go into the inventory once.
    function takeItem(session, itemId) {
        if (itemId === "chapel_voucher") {
            session.chapelCredits = Math.min(CREDITS_TO_GRADUATE, session.chapelCredits + 1);
        } else if (!session.inventory.includes(itemId)) {
            session.inventory.push(itemId);
        } else {
            return false; // already held, so it stays in the room
        }
        return true;
    }

    // FR-CMB-05: Bison Pass only counts against the Enforcer; the gown counts against everyone.
    function defenseAgainst(session, enemyId) {
        let defense = 0;
        if (session.inventory.includes("graduation_gown")) defense += itemsById.graduation_gown.effectValue;
        if (enemyId === "parking_ticket_enforcer" && session.inventory.includes("bison_pass")) defense += itemsById.bison_pass.effectValue;
        return defense;
    }

    function randomPlayerDamage() {
        // PRD open question: player damage is undefined; the reference backend uses 10-20.
        return 10 + Math.floor(Math.random() * 11);
    }

    function turnResponse(session, fields) {
        return {
            combatActive: fields.outcome === "ongoing",
            playerDamageDealt: fields.playerDamageDealt || 0,
            enemyDamageDealt: fields.enemyDamageDealt || 0,
            playerHp: fields.playerHp ?? session.hp,
            enemyHp: fields.enemyHp,
            outcome: fields.outcome,
            log: fields.log,
        };
    }

    // ---------- catalog routes ----------

    // GET /api/map/landmarks  (FR-RTE-FAST-02)
    function getLandmarks() {
        return respond(LANDMARKS);
    }

    // GET /api/items  (FR-RTE-FAST-11)
    function getItems() {
        return respond(ITEMS);
    }

    // GET /api/enemies  (FR-RTE-FAST-12)
    function getEnemies() {
        return respond(ENEMIES);
    }

    // ---------- session routes ----------

    // POST /api/game/start/{username}  (FR-RTE-FAST-09)
    function startGame(username) {
        sessions[username] = newSession(username);
        const landmark = landmarksById[START_LOCATION];
        return respond({
            message: `Welcome to OBU Campus Adventure, ${username}!`,
            location: { landmark, items: [...landmark.spawns.items], activeEnemy: null },
        });
    }

    // GET /api/game/session/{username}  (FR-RTE-FAST-04)
    function getSession(username) {
        const s = getOrCreate(username);
        return respond({
            inventory: s.inventory.map((id) => itemsById[id]),
            hp: s.hp,
            maxHp: s.maxHp,
            chapelCredits: s.chapelCredits,
            currentLocation: s.location,
        });
    }

    // ---------- map ----------

    // POST /api/map/move/{username}  body: {"destinationNode": "..."}  (FR-RTE-FAST-05)
    function move(username, destinationNode) {
        const s = getOrCreate(username);
        if (!landmarksById[destinationNode]) return fail(404, `Landmark ${destinationNode} not found`);
        if (s.combat) return fail(400, "You can't leave during combat"); // FR-CMB-03
        if (!landmarksById[s.location].adjacentNodes.includes(destinationNode)) {
            return fail(400, `Cannot move directly from ${s.location} to ${destinationNode}`);
        }
        s.previousLocation = s.location;
        s.location = destinationNode;
        return respond(roomView(s, destinationNode));
    }

    // ---------- items ----------

    // POST /api/items/collect/{username}  body: {"itemIds": [...]}  (FR-RTE-FAST-10)
    function collect(username, itemIds) {
        const s = getOrCreate(username);
        const room = s.rooms[s.location];
        if (room.enemyId) return fail(400, `${enemiesById[room.enemyId].name} is guarding this room`); // FR-INV-04
        let collected = 0;
        for (const id of itemIds) {
            const index = room.items.indexOf(id);
            if (index === -1) return fail(400, `${id} is not in this room`);
            if (takeItem(s, id)) {
                room.items.splice(index, 1);
                collected += 1;
            }
        }
        return respond({
            message: `Collected ${collected} item${collected === 1 ? "" : "s"}`,
            inventoryCount: s.inventory.length,
            chapelCredits: s.chapelCredits,
        });
    }

    // POST /api/items/use/{username}  body: {"itemId": "..."}  (FR-RTE-FAST-14)
    function useItem(username, itemId) {
        const s = getOrCreate(username);
        if (!s.inventory.includes(itemId)) return fail(400, `You don't have ${itemId}`);
        const item = itemsById[itemId];
        if (item.type !== "consumable") return fail(400, `${item.name} can't be used`);
        const before = s.hp;
        s.hp = Math.min(s.maxHp, s.hp + item.effectValue);
        s.inventory.splice(s.inventory.indexOf(itemId), 1);
        return respond({ message: `You used ${item.name}. HP +${s.hp - before}.`, hp: s.hp, inventoryCount: s.inventory.length });
    }

    // POST /api/items/drop/{username}  body: {"itemId": "..."}  (FR-RTE-FAST-13)
    function dropItem(username, itemId) {
        const s = getOrCreate(username);
        if (s.combat) return fail(400, "You can't drop items during combat");
        if (!s.inventory.includes(itemId)) return fail(400, `You don't have ${itemId}`);
        s.inventory.splice(s.inventory.indexOf(itemId), 1);
        s.rooms[s.location].items.push(itemId);
        return respond({ message: `You dropped ${itemsById[itemId].name}.`, inventoryCount: s.inventory.length, roomItems: [...s.rooms[s.location].items] });
    }

    // ---------- combat ----------

    // POST /api/combat/start/{username}  (FR-RTE-FAST-06)
    function combatStart(username) {
        const s = getOrCreate(username);
        if (s.combat) return fail(400, "Already in combat");
        const enemyId = s.rooms[s.location].enemyId;
        if (!enemyId) return fail(400, "No enemy at current location");
        const enemy = enemiesById[enemyId]; // FR-NAV-01: enemies.json is authoritative
        s.combat = { enemyId, enemyHp: enemy.hp };
        return respond(turnResponse(s, { enemyHp: enemy.hp, outcome: "ongoing", log: `Combat started with ${enemy.name}!` }));
    }

    // POST /api/combat/turn/{username}  body: {"action": "...", "itemId": "..."}  (FR-RTE-FAST-07)
    function combatTurn(username, action, itemId) {
        const s = getOrCreate(username);
        if (!s.combat) return fail(400, "No active combat");
        if (!["attack", "use_item", "flee"].includes(action)) {
            return fail(400, `Invalid action: ${action}. Must be 'attack', 'use_item', or 'flee'`);
        }
        const enemy = enemiesById[s.combat.enemyId];

        if (action === "flee") {
            s.hp = Math.max(0, s.hp - enemy.fleeCost);
            s.combat = null;
            if (s.hp === 0) return defeat(s, enemy, `You tried to flee from ${enemy.name}, but it cost the last of your HP.`);
            s.location = s.previousLocation;
            return respond(turnResponse(s, { enemyHp: enemy.hp, outcome: "fled", log: `You fled to ${landmarksById[s.location].name}, losing ${enemy.fleeCost} HP.` }));
        }

        let damage = 0;
        let log;
        if (action === "use_item") {
            if (!itemId || !s.inventory.includes(itemId)) return fail(400, `You don't have ${itemId}`);
            const item = itemsById[itemId];
            if (item.type === "consumable") {
                const before = s.hp;
                s.hp = Math.min(s.maxHp, s.hp + item.effectValue);
                s.inventory.splice(s.inventory.indexOf(itemId), 1);
                log = `You used ${item.name} and recovered ${s.hp - before} HP.`;
            } else if (enemy.weakness === itemId) {
                damage = randomPlayerDamage() + item.effectValue;
                log = `You used ${item.name}. It's super effective! You dealt ${damage} damage.`;
            } else {
                return fail(400, `${item.name} has no effect in this fight`);
            }
        } else {
            damage = randomPlayerDamage();
            log = `You studied hard and dealt ${damage} damage to ${enemy.name}.`;
        }

        s.combat.enemyHp = Math.max(0, s.combat.enemyHp - damage);

        if (s.combat.enemyHp === 0) {
            // Victory: the enemy leaves this player's room and its items are collected (FR-INV-04).
            const room = s.rooms[s.location];
            room.enemyId = null;
            room.items = room.items.filter((id) => !takeItem(s, id));
            s.combat = null;
            return respond(turnResponse(s, { playerDamageDealt: damage, enemyHp: 0, outcome: "victory", log: `${log} ${enemy.name} is defeated! You collect what it was guarding.` }));
        }

        // FR-CMB-05: counterattack.
        const counter = Math.max(1, enemy.attack - defenseAgainst(s, enemy.enemyId));
        s.hp = Math.max(0, s.hp - counter);
        log = `${log} ${enemy.name} hits back for ${counter} damage.`;
        if (s.hp === 0) return defeat(s, enemy, log, damage, counter);
        return respond(turnResponse(s, { playerDamageDealt: damage, enemyDamageDealt: counter, enemyHp: s.combat.enemyHp, outcome: "ongoing", log }));
    }

    // FR-CMB-04: game over starts a completely new game.
    function defeat(session, enemy, log, playerDamageDealt = 0, enemyDamageDealt = 0) {
        const enemyHp = session.combat ? session.combat.enemyHp : enemy.hp;
        sessions[session.username] = newSession(session.username);
        return respond({
            combatActive: false,
            playerDamageDealt,
            enemyDamageDealt,
            playerHp: 0,
            enemyHp,
            outcome: "defeat",
            log: `${log} You're out of motivation. Game over!`,
        });
    }

    // POST /api/combat/end/{username}  (FR-RTE-FAST-08)
    function combatEnd(username) {
        const s = getOrCreate(username);
        if (!s.combat) return fail(400, "No active combat");
        s.combat = null;
        return respond({ message: "Combat ended." });
    }

    // ---------- progression ----------

    // POST /api/game/graduate/{username}  (FR-RTE-FAST-15)
    function graduate(username) {
        const s = getOrCreate(username);
        if (s.location !== "thurmond_hall") return fail(400, "You must be at Thurmond Hall (Registrar's Office) to graduate");
        if (s.chapelCredits < CREDITS_TO_GRADUATE) return fail(400, `You need ${CREDITS_TO_GRADUATE} Chapel Credits; you have ${s.chapelCredits}`);
        if (!s.inventory.includes("diploma_application")) return fail(400, "You need the Diploma Application");
        return respond({ message: `Congratulations, ${username}! You graduated from OBU!`, graduated: true });
    }

    return {
        ApiError,
        getLandmarks, getItems, getEnemies,
        startGame, getSession,
        move, collect, useItem, dropItem,
        combatStart, combatTurn, combatEnd,
        graduate,
    };
})();
