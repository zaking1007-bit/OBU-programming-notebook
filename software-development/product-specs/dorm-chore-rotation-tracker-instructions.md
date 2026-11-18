# Dorm Chore Rotation Tracker: Change Requests

Your team has built the first version of the Dorm Chore Rotation Tracker from the PRD your instructor handed out, `dorm-chore-rotation-tracker-prd.md`. All the edits below go in **your team's copy** of that file. Now the stakeholders have asked for **three changes**. This sheet tells you exactly what to change in your PRD, how to get the AI to update the app, and how to check its work.

## Before you start

- [ ] Your first version runs: `python app.py`, then open http://localhost:8000.
- [ ] Every acceptance test in §9 of the PRD passes. Fix anything that fails **before** you go on, so you'll know that any new problem came from the changes.
- [ ] Save a copy of the working version: commit it to Git, or copy the whole folder to one named `version-1`.

## Rules for these changes

- Change **only §1, §2, §3, and §7** of the PRD. Do not change §4, §5, §6, or §9. None of these changes needs a new field, a new API route, or a new rule on the server. They all happen in the browser.
- Copy the text in each step **exactly**, including the punctuation and the `\<` and `\>` marks. The AI builds what the spec says, word for word.
- **Add** means put the new text where the step says. **Find … Replace** means find the old text in the PRD (use your editor's Find, Ctrl+F or Cmd+F) and put the new text in its place.
- Make all three changes before you go to the AI.

## Change 1: Make it work with a screen reader

*Sections: §2, §7*

> **From Ben (suitemate):** "I use a screen reader. Every button just says 'Mark done,' so I can't tell which chore I'm checking off."

**Step 1** (§2). Add this row at the end of the personas table:

```markdown
| Ben, 19 | Suitemate who is blind and uses a screen reader | Find and check off his own chore without help | Every button says "Mark done," so he can't tell which chore it's for | Laptop with the VoiceOver screen reader; high |
```

**Step 2** (§7, under **This week**). Find this text:

```markdown
- One row per chore, in chore order: chore name, assigned resident, status ("Done ✓" or "Not done"), and a "Mark done" button only if not done.
```

Replace it with:

```markdown
- A table with a header row (Chore, Resident, Status) and one row per chore, in chore order: chore name, assigned resident, status ("Done ✓" or "Not done"), and a button only if not done. The button names its chore, for example "Mark Trash done," so a screen reader user knows which chore each button is for.
```

**Step 3** (§7, right after the paragraph that starts with **Every page:**). Add this:

```markdown
**Labels (every page):** every text box has a visible label that is connected to it in the HTML (a `<label>` element), so a screen reader reads the label when the box is selected.
```

**Check it** (after the AI updates the app):

- [ ] Each chore's button names the chore, like "Mark Trash done."
- [ ] "This week" has a header row: Chore, Resident, Status.
- [ ] On Setup, clicking the word "Resident" puts the cursor in the Resident box (that shows the label is connected). Same for "Chore."
- [ ] Optional: on a Mac, turn on VoiceOver (Cmd+F5), press Tab to reach a button, and listen for "Mark Trash done."

## Change 2: Show how many chores are done

*Sections: §3, §7*

> **From Grace (suitemate):** "I want to see in one second whether the suite is caught up this week."

**Step 1** (§3). Under **US-3**, add these lines after its last *Given/when/then* line:

```markdown
- *Given* 3 chores and 2 of them are done this week, *when* I open "This week," *then* the line "2 of 3 chores done" appears under the heading.
- *Given* all 3 chores are done this week, *when* I open "This week," *then* the line reads "All 3 chores done this week!"
```

**Step 2** (§7, under **This week**, right after the bullet that starts with `A heading "Week of`). Add this:

```markdown
- Under the heading, a progress line: "\<done\> of \<total\> chores done," or "All \<total\> chores done this week!" when every chore is done. It updates as soon as a chore is marked done.
```

**Check it** (after the AI updates the app):

- [ ] With 3 chores and none done, the line says "0 of 3 chores done."
- [ ] Mark one chore done: the line changes to "1 of 3 chores done" without reloading the page.
- [ ] Mark all three done: the line says "All 3 chores done this week!"

## Change 3: Ask before marking a chore done

*Sections: §1, §3, §7*

> **From Sam (suitemate):** "I tapped the wrong chore on my phone, and now it says Leo's chore is done when it isn't."

**Step 1** (§1). Add this line at the end of the **Out of scope** list:

```markdown
- Undo a chore that was marked done
```

**Step 2** (§3, under **US-4**). Find this text:

```markdown
- *Given* "Trash" is not done this week, *when* I click its "Mark done" button, *then* its status shows "Done ✓" and the button is gone.
```

Replace it with:

```markdown
- *Given* "Trash" is not done this week, *when* I click "Mark Trash done," *then* the question "Mark Trash done for the week of \<Monday's date\>? This can't be undone." appears with a "Yes, it's done" button and a "Not yet" button, and nothing is saved yet.
- *Given* the question is showing, *when* I click "Yes, it's done," *then* its status shows "Done ✓" and the button is gone.
- *Given* the question is showing, *when* I click "Not yet," *then* the question closes and the status is still "Not done."
```

**Step 3** (§7, under **This week**). Find this text:

```markdown
- Clicking "Mark done" saves a completion and refreshes the row.
```

Replace it with:

```markdown
- Clicking a chore's button does not save anything yet. It shows the question "Mark \<chore\> done for the week of \<Monday's date\>? This can't be undone." with a "Yes, it's done" button (saves a completion and refreshes the row) and a "Not yet" button (closes the question; nothing changes). The question appears on the page itself, not in a browser pop-up.
```

**Check it** (after the AI updates the app):

- [ ] Click "Mark Trash done": the question appears and Trash still says "Not done."
- [ ] Click "Not yet": the question closes and nothing changes.
- [ ] Click it again, then "Yes, it's done": Trash shows "Done ✓" and its button is gone.
- [ ] No browser pop-up window appears at any point.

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
