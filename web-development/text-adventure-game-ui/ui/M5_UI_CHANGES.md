# Your UI and Milestone 5: What Changed

Milestone 5 connects your game page to your FastAPI server ([README §4](../../requirements/text-adventure-game-ui/ui/README.md#4-your-assignment-connecting-to-fastapi)). Those instructions need a page that plays the game, with all its data coming from one place, `GameApi`. Your Milestone 4 page was CSS-only, so your instructor added the JavaScript and the missing controls on the `m5-ui-prep` branch, keeping your design.

## How your CSS still drives the page

Your `styles.css` already had hooks for this: every `#loc-…:checked` and `#screen-…:checked` rule has a twin based on a body class (`body.is-at-raley`, `body.is-in-battle`, and so on). `app.js` sets the hidden state inputs and those body classes from the game's real state. So your scenes, map marker, open routes and overlays all work as you designed them, but they follow the server.

## What changed

- **`app.js` was written** (it was empty). It gets everything from `GameApi` and never calls `fetch()` itself.
- **`api.js` and `mock-api.js` were added.** They're the provided files from the course `ui` folder, unchanged.
- **`index.html`:**
  - **Removed:** the **SCREEN SELECT** demo control and the **PRACTICE GRADUATION / PRACTICE DEFEAT** buttons. They could show screens that didn't match the real game.
  - **Locked inputs:** the location and screen inputs are now disabled, so clicking or the keyboard can't move you without asking the server. Your route and map labels still look the same, but clicking one (or pressing Enter on it) asks the server to move you.
  - **Vitals and Satchel** show your real HP, Chapel Credits and items, with **USE** and **DROP** buttons.
  - **New panel, ITEMS ON THE GROUND:** **PICK UP**, **PICK UP ALL**, and **GRADUATE** in Thurmond Hall.
  - **Field Encounter:** shows the enemy in your current room, with **START COMBAT**.
  - **Battle overlay:** **STUDY / ATTACK**, **FLEE**, and **USE ITEM** with a list of items that work in the fight.
  - **Graduation and defeat overlays:** buttons in place of the reset inputs.
  - **Dialogue box:** shows each message, with server errors marked **!**.
  - **Also new:** a **NEW GAME** button, and a footer line showing whether the page uses mock data or your server.
- **`styles.css`:** a few new rules at the end (disabled buttons, slot buttons, the item picker, errors). `app.css` and `game.css` aren't linked by your page and weren't changed.

## What was kept

Everything about the look: the pixel art, the DAY / NIGHT / DMG palettes, CRT mode, the map with its roads and player marker, the location scenes and the enemy roster. Location descriptions and tags now come from the server, so the tags show what's really in each room.

## What to do next

1. **Merge the branch into your `main`.** On GitHub, open a pull request from `m5-ui-prep` into `main` and merge it. Or, on your computer: `git switch main`, `git fetch`, `git merge origin/m5-ui-prep`, then `git push`.
2. **Open `index.html`.** The game should play with mock data.
3. **Start your FastAPI server**, set `USE_SERVER = true` in `api.js`, and reload. The dialogue box should say **"TODO 1: connect this to GET /api/game/session/{username} in api.js."** That's expected.
4. **Follow [README §4](../../requirements/text-adventure-game-ui/ui/README.md#4-your-assignment-connecting-to-fastapi).** Your Milestone 5 work is the three TODOs in `api.js`. You shouldn't need to change `app.js` or `mock-api.js`.
