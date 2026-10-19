# UI Scaffold Prompt

- **Date:** 2026-10-01
- **Model:** Claude Opus 5.5 (Claude Code)
- **PRD version:** 2.5.0 (Milestone 4: FR-UI-01, FR-UI-02, FR-UI-03)
- **Files produced:** `index.html`, `app.css`, `app.js`, `mock-api.js`
- **Revised 2026-10-01:** added `api.js`, the only file students edit. It holds a `request()` helper, a worked example and three TODOs (GET session, POST move, POST combat turn), plus a `USE_SERVER` switch between the FastAPI server and `mock-api.js`.

## Prompt

> Generate dynamic (client-side only) HTML/CSS scaffold that implements the full page layout (`<header>`, `<main>`, `<nav>`, `<aside>`, `<footer>`), defined in the PRD using CSS Grid for the page structure and Flexbox for component groups (inventory grid, navigation list), populated entirely with representative mock data from client-side JavaScript. The static scaffold must use CSS variables for its color palette and support a dark-mode theme, satisfying the accessibility non-functionals (keyboard focus order, visible focus rings, WCAG AA 4.5:1 contrast) before any dynamic behavior is added. The scaffold must include static templates for the combat console, the win/"Graduate" screen, and the game-over screen, to be driven by live FastAPI state in a later milestone. For this iteration, we will use the client-side JavaScript to illustrate population of controls and UI logic and we will replace each client-side dynamic HTML with calls to the backend in future iterations. When done, save this prompt in a markdown file.
