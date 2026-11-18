# Pick-Up Game Scheduler: Change Requests

Your team has built the first version of the Pick-Up Game Scheduler from the PRD your instructor handed out, `pick-up-game-scheduler-prd.md`. All the edits below go in **your team's copy** of that file. Now the stakeholders have asked for **three changes**. This sheet tells you exactly what to change in your PRD, how to get the AI to update the app, and how to check its work.

## Before you start

- [ ] Your first version runs: `python app.py`, then open http://localhost:8000.
- [ ] Every acceptance test in §9 of the PRD passes. Fix anything that fails **before** you go on, so you'll know that any new problem came from the changes.
- [ ] Save a copy of the working version: commit it to Git, or copy the whole folder to one named `version-1`.

## Rules for these changes

- Change **only §1, §2, §3, and §7** of the PRD. Do not change §4, §5, §6, or §9. None of these changes needs a new field, a new API route, or a new rule on the server. They all happen in the browser.
- Copy the text in each step **exactly**, including the punctuation and the `\<` and `\>` marks. The AI builds what the spec says, word for word.
- **Add** means put the new text where the step says. **Find … Replace** means find the old text in the PRD (use your editor's Find, Ctrl+F or Cmd+F) and put the new text in its place.
- Make all three changes before you go to the AI.

## Change 1: Don't rely on color for game status

*Sections: §2, §3, §7*

> **From Andre (player):** "I'm red-green color-blind. 'Game on' and 'Full' look the same to me."

**Step 1** (§2). Add this row at the end of the personas table:

```markdown
| Andre, 21 | Senior with red-green color blindness | See at a glance which games are on | Red and green status colors look the same to him | Phone browser; high |
```

**Step 2** (§3, under **US-4**). Find this text:

```markdown
its Status shows "Needs 1 more."
```

Replace it with:

```markdown
its Status shows "⏳ Needs 1 more."
```

**Step 3** (§3, under **US-4**). Find this text:

```markdown
its Status shows "Game on!"
```

Replace it with:

```markdown
its Status shows "✅ Game on!"
```

**Step 4** (§3, under **US-4**). Find this text:

```markdown
its Status shows "Full."
```

Replace it with:

```markdown
its Status shows "⛔ Full."
```

**Step 5** (§7, under **Upcoming games**). Find this text:

```markdown
Players ("7 of 10"), Status, in the ordering from §5.
```

Replace it with:

```markdown
Players ("7 of 10"), Status ("✅ Game on!", "⏳ Needs \<n\> more", or "⛔ Full"; every status starts with its symbol, so it never depends on color alone), in the ordering from §5.
```

**Check it** (after the AI updates the app):

- [ ] A game below its minimum shows "⏳ Needs \<n\> more."
- [ ] A game at or above its minimum shows "✅ Game on!"
- [ ] A full game shows "⛔ Full."
- [ ] Optional: take a screenshot and make it grayscale (or use a color-blindness simulator). You can still tell every status apart.

## Change 2: Celebrate when a game is on

*Sections: §3, §7*

> **From Kevin (organizer):** "When the last player we need joins, they should know they made it happen."

**Step 1** (§3). Under **US-3**, add these lines after its last *Given/when/then* line:

```markdown
- *Given* a game with minimum 8 and 7 players, *when* I join it, *then* the message reads "You're in! That makes 8. The game is on!"
```

**Step 2** (§7, under **Join a game**). Find this text:

```markdown
Otherwise add the name and show "You're in!"
```

Replace it with:

```markdown
Otherwise add the name and show "You're in!" If this player brings the game up to its minimum, show "You're in! That makes \<n\>. The game is on!" instead.
```

**Check it** (after the AI updates the app):

- [ ] Join a game that still needs 2 more: the message is just "You're in!"
- [ ] Join a game that needs 1 more: "You're in! That makes \<n\>. The game is on!"
- [ ] Join a game that is already on: the message is just "You're in!"

## Change 3: Show who organized the game

*Sections: §3, §7*

> **From Sofia (player):** "When I open the player list, I want to know who to look for when I get there."

**Step 1** (§3). Under **US-2**, add these lines after its last *Given/when/then* line:

```markdown
- *Given* Kevin posted a game and Sofia and Ben joined it, *when* I click "Show players" on it, *then* the line "3 players: Kevin (organizer), Sofia, Ben" appears below the row and the button changes to "Hide players."
```

**Step 2** (§7, under **Upcoming games**). Find this text:

```markdown
Each row has a "Show players" button that opens a list of that game's player names below the row (click again to close it).
```

Replace it with:

```markdown
Each row has a "Show players" button that opens a line below the row: "\<n\> players: \<names in the order they joined, separated by commas\>," with the organizer marked "(organizer)." The button then says "Hide players"; clicking it closes the line.
```

**Check it** (after the AI updates the app):

- [ ] Post a game as Kevin, and join as Sofia and then Ben. "Show players" shows "3 players: Kevin (organizer), Sofia, Ben."
- [ ] The button now says "Hide players"; clicking it closes the line and the button says "Show players" again.

## Hand the changes to the AI

1. Save the PRD with all three changes made.
2. Open a **new** chat with the AI and paste the prompt below. Fill in the PRD and all four code files where it says to.

```text
Here is the updated product spec for our app, followed by our current code.
We changed only §1, §2, §3, and §7 of the spec. Update the code so the app
meets the updated spec, following the spec's "Instructions for the AI."
Change only what the new or changed parts of the spec need. Do not change
the server's API or the data file. When you're done, list every file you
changed and what you changed in it.

=== SPEC ===
(paste the whole updated PRD here)

=== app.py ===
(paste the file here)

=== static/index.html ===
(paste the file here)

=== static/app.js ===
(paste the file here)

=== static/style.css ===
(paste the file here)
```

3. Replace your code files with the AI's updated versions. Only replace the files it says it changed.

## Test the new version

1. Stop the server (Ctrl+C) and start it again with `python app.py`.
2. In the browser, do a hard refresh so it loads the new JavaScript and CSS: Ctrl+Shift+R (Windows) or Cmd+Shift+R (Mac).
3. Go through every **Check it** list above.
4. Run **every acceptance test in §9 again.** A change can break something that used to work. Testers call this *regression testing*.
5. If a test fails, tell the AI exactly which test failed, what you expected, and what happened instead. Paste the error message from the browser if there is one. Then test again.

## Turn in

- Your updated PRD.
- Your updated code (`app.py` and the `static/` folder).
- A short note covering each change: Did it pass every check the first time? If not, what did you tell the AI, and how many tries did it take?
