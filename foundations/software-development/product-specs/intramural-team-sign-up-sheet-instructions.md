# Intramural Team Sign-Up Sheet: Change Requests

Your team has built the first version of the Intramural Team Sign-Up Sheet from the PRD your instructor handed out, `intramural-team-sign-up-sheet-prd.md`. All the edits below go in **your team's copy** of that file. Now the stakeholders have asked for **three changes**. This sheet tells you exactly what to change in your PRD, how to get the AI to update the app, and how to check its work.

## Before you start

- [ ] Your first version runs: `python app.py`, then open http://localhost:8000.
- [ ] Every acceptance test in §9 of the PRD passes. Fix anything that fails **before** you go on, so you'll know that any new problem came from the changes.
- [ ] Save a copy of the working version: commit it to Git, or copy the whole folder to one named `version-1`.

## Rules for these changes

- Change **only §1, §2, §3, and §7** of the PRD. Do not change §4, §5, §6, or §9. None of these changes needs a new field, a new API route, or a new rule on the server. They all happen in the browser.
- Copy the text in each step **exactly**, including the punctuation and the `\<` and `\>` marks. The AI builds what the spec says, word for word.
- **Add** means put the new text where the step says. **Find … Replace** means find the old text in the PRD (use your editor's Find, Ctrl+F or Cmd+F) and put the new text in its place.
- Make all three changes before you go to the AI.

## Change 1: Make it usable with only a keyboard

*Sections: §2, §7*

> **From the rec center office:** "A student with a wrist injury couldn't sign up because he can't use a mouse this semester."

**Step 1** (§2). Add this row at the end of the personas table:

```markdown
| Marcus, 20 | Sophomore with a wrist injury who can't use a mouse or trackpad this semester | Sign up for a basketball team using only the keyboard | Can't tell where he is on the page when he presses Tab | Laptop, keyboard only; high |
```

**Step 2** (§7, right after the paragraph that starts with **Every page:**). Add this:

```markdown
**Keyboard use (every page):** everything can be done with the keyboard alone. Tab moves through the navigation bar, boxes, drop-downs, and buttons in the order they appear on the screen, and Enter presses the selected button or link. Whatever is selected has a clearly visible outline at least 2 pixels thick, in a color that stands out from the background.
```

**Check it** (after the AI updates the app):

- [ ] Without touching the mouse or trackpad, create a team: Tab to each box, type, and press Enter on "Create team."
- [ ] Without the mouse, switch to "Sign up" and sign up for a team.
- [ ] Every time you press Tab, you can clearly see which item is selected.
- [ ] Tab order goes top to bottom, left to right; it never jumps around the page.

## Change 2: Show spots left instead of spots taken

*Sections: §3, §7*

> **From Aisha (player):** "I don't care that a team has 6 of 10. I want to know how many spots are left."

**Step 1** (§3, under **US-2**). Find this text:

```markdown
each showing "\<players\> of \<max\>" or "Full."
```

Replace it with:

```markdown
each showing how many spots are left: "4 spots left," "1 spot left," or "Full."
```

**Step 2** (§3, under **US-3**). Find this text:

```markdown
*then* "You're on the team!" appears and it shows 7 of 10.
```

Replace it with:

```markdown
*then* "You're on the team!" appears and it shows "3 spots left."
```

**Step 3** (§7, under **Browse teams**). Find this text:

```markdown
Spots ("6 of 10" or "Full")
```

Replace it with:

```markdown
Spots ("4 spots left," "1 spot left," or "Full")
```

**Step 4** (§7, under **Sign up**). Find this text:

```markdown
each shown as "Sport – Team (6 of 10),"
```

Replace it with:

```markdown
each shown as "Sport – Team (4 spots left),"
```

**Check it** (after the AI updates the app):

- [ ] A new team with a max roster of 10 shows "9 spots left" (the captain takes one).
- [ ] Sign players up until one spot is left: it shows "1 spot left" (not "1 spots left").
- [ ] Fill the team: it shows "Full."
- [ ] The "Sign up" drop-down shows spots left, like "Flag Football – Thunder (4 spots left)."

## Change 3: Sort by most spots left

*Sections: §3, §7*

> **From Tyler (captain):** "New players should be able to find the teams that need people most."

**Step 1** (§3). Under **US-2**, add these lines after its last *Given/when/then* line:

```markdown
- *Given* Basketball "Zoom" with 2 spots left, Volleyball "Aces" with 5 spots left, and Basketball "Ballers" full, *when* I choose "Most spots left" in the Sort box, *then* they are listed Aces, Zoom, Ballers.
- *Given* I chose "Most spots left," *when* I choose "Sport (A to Z)," *then* the list goes back to the order by sport, then team name.
```

**Step 2** (§7, under **Browse teams**, right after the bullet that starts with `A "Sport" drop-down`). Add this:

```markdown
- A "Sort" drop-down: "Sport (A to Z)" (the default, the order from §5) or "Most spots left" (most open spots first and full teams last; teams with the same number of spots left keep the Sport (A to Z) order). Sorting happens in the browser and works together with the Sport drop-down.
```

**Check it** (after the AI updates the app):

- [ ] Set up the three teams from the new US-2 criterion. Choose "Most spots left": they list Aces, Zoom, Ballers.
- [ ] Choose "Sport (A to Z)": the list goes back to Ballers, Zoom, Aces.
- [ ] Choose Basketball in the Sport drop-down with "Most spots left" chosen: only Basketball teams show, sorted by spots left.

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
