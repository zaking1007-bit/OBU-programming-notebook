# Flashcard Quiz Maker: Change Requests

Your team has built the first version of the Flashcard Quiz Maker from the PRD your instructor handed out, `flashcard-quiz-maker-prd.md`. All the edits below go in **your team's copy** of that file. Now the stakeholders have asked for **three changes**. This sheet tells you exactly what to change in your PRD, how to get the AI to update the app, and how to check its work.

## Before you start

- [ ] Your first version runs: `python app.py`, then open http://localhost:8000.
- [ ] Every acceptance test in §9 of the PRD passes. Fix anything that fails **before** you go on, so you'll know that any new problem came from the changes.
- [ ] Save a copy of the working version: commit it to Git, or copy the whole folder to one named `version-1`.

## Rules for these changes

- Change **only §1, §2, §3, and §7** of the PRD. Do not change §4, §5, §6, or §9. None of these changes needs a new field, a new API route, or a new rule on the server. They all happen in the browser.
- Copy the text in each step **exactly**, including the punctuation and the `\<` and `\>` marks. The AI builds what the spec says, word for word.
- **Add** means put the new text where the step says. **Find … Replace** means find the old text in the PRD (use your editor's Find, Ctrl+F or Cmd+F) and put the new text in its place.
- Make all three changes before you go to the AI.

## Change 1: Add keyboard shortcuts to the quiz

*Sections: §2, §3, §7*

> **From Priya (student):** "I study over 100 cards a night. Clicking three buttons per card with the trackpad is slow."

**Step 1** (§2). Add this row at the end of the personas table:

```markdown
| Priya, 20 | Junior who studies over 100 cards a night | Go through cards fast without reaching for the mouse | Moving the pointer to a button for every card slows her down | Laptop keyboard; high |
```

**Step 2** (§3). Under **US-3**, add these lines after its last *Given/when/then* line:

```markdown
- *Given* a card's front is showing, *when* I press the Space bar, *then* the back is shown, just like clicking "Show answer."
- *Given* the back is showing, *when* I press 1, *then* it counts as "Got it"; *when* I press 2, *then* it counts as "Missed it."
```

**Step 3** (§7, under **Quiz**, right after the bullet that starts with "During the quiz:"). Add this:

```markdown
- Keyboard shortcuts during a quiz: Space = Show answer, 1 = Got it, 2 = Missed it. A small line under the buttons lists them: "Keys: Space = show answer · 1 = got it · 2 = missed it." Each key press counts once, even if a button also has focus. The keys do nothing when no quiz is running or while typing in a box.
```

**Check it** (after the AI updates the app):

- [ ] Start a quiz and use only the keyboard: Space shows the answer, 1 counts Got it, 2 counts Missed it.
- [ ] Press Space once: the card does not skip ahead two steps.
- [ ] On "Add cards," typing 1, 2, or a space in the Front box types normally and does nothing else.
- [ ] The line listing the keys is visible during the quiz.

## Change 2: Show a running score

*Sections: §3, §7*

> **From Mia (student):** "I want to know how I'm doing while I'm still going."

**Step 1** (§3). Under **US-3**, add these lines after its last *Given/when/then* line:

```markdown
- *Given* I've answered 3 cards, 2 Got it and 1 Missed it, *when* the 4th card's front is shown, *then* the line "Got it: 2 · Missed: 1" appears under "Card 4 of 5."
```

**Step 2** (§7, under **Quiz**, right after the bullet that starts with "During the quiz:"). Add this:

```markdown
- Under "Card \<n\> of \<total\>," a running score: "Got it: \<x\> · Missed: \<y\>." Both start at 0 when a quiz starts.
```

**Check it** (after the AI updates the app):

- [ ] At the start of a quiz: "Got it: 0 · Missed: 0."
- [ ] After 2 Got it and 1 Missed it: "Got it: 2 · Missed: 1."
- [ ] "Quiz again" resets both to 0.

## Change 3: Encourage based on the score

*Sections: §3, §7*

> **From Jamal (student):** "Getting 60% just shows a number. Tell me what to do next."

**Step 1** (§3). Under **US-4**, add these lines after its last *Given/when/then* line:

```markdown
- *Given* I got 5 of 5 (100%), *then* the score screen also says "Perfect score!"
- *Given* I got 4 of 5 (80%), *then* it also says "Great job!"
- *Given* I got 3 of 5 (60%), *then* it also says "Keep practicing. Try the missed cards again."
```

**Step 2** (§7, under **Quiz**). Find this text:

```markdown
A list of missed cards (front – back), or "Perfect score!" if none.
```

Replace it with:

```markdown
Under it, a message based on the percent: 100% → "Perfect score!", 80–99% → "Great job!", below 80% → "Keep practicing. Try the missed cards again." Then a list of the missed cards (front – back), if there are any.
```

**Check it** (after the AI updates the app):

- [ ] Get every card right: "Perfect score!" and no missed-card list.
- [ ] On a 5-card deck, miss 1: "Great job!" and the missed card is listed.
- [ ] On a 5-card deck, miss 2: "Keep practicing. Try the missed cards again."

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
