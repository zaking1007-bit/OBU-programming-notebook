# Personal Reading Log with Goals: Change Requests

Your team has built the first version of the Personal Reading Log with Goals from the PRD your instructor handed out, `personal-reading-log-with-goals-prd.md`. All the edits below go in **your team's copy** of that file. Now the stakeholders have asked for **three changes**. This sheet tells you exactly what to change in your PRD, how to get the AI to update the app, and how to check its work.

## Before you start

- [ ] Your first version runs: `python app.py`, then open http://localhost:8000.
- [ ] Every acceptance test in §9 of the PRD passes. Fix anything that fails **before** you go on, so you'll know that any new problem came from the changes.
- [ ] Save a copy of the working version: commit it to Git, or copy the whole folder to one named `version-1`.

## Rules for these changes

- Change **only §1, §2, §3, and §7** of the PRD. Do not change §4, §5, §6, or §9. None of these changes needs a new field, a new API route, or a new rule on the server. They all happen in the browser.
- Copy the text in each step **exactly**, including the punctuation and the `\<` and `\>` marks. The AI builds what the spec says, word for word.
- **Add** means put the new text where the step says. **Find … Replace** means find the old text in the PRD (use your editor's Find, Ctrl+F or Cmd+F) and put the new text in its place.
- Make all three changes before you go to the AI.

## Change 1: Make the progress bar readable by a screen reader

*Sections: §2, §7*

> **From Dana (reader):** "My screen reader skips right over the progress bar. I have no idea how close I am."

**Step 1** (§2). Add this row at the end of the personas table:

```markdown
| Dana, 23 | Graduate student who is blind and uses a screen reader | Hear how close she is to her reading goal | The progress bar is just a picture to her screen reader | Laptop with the NVDA screen reader; high |
```

**Step 2** (§7, under **Progress**). Find this text:

```markdown
a progress bar, and the pace message from §5.
```

Replace it with:

```markdown
a progress bar, and the pace message from §5. The progress bar is an HTML `<progress>` element with a label that screen readers announce, such as "10 of 24 books, 42 percent" (for example with `aria-label`). The percent is also written as text right next to the bar.
```

**Check it** (after the AI updates the app):

- [ ] With 10 of 24 books finished, "42%" is written next to the bar.
- [ ] Right-click the progress bar, choose Inspect, and confirm it is a `<progress>` element with an `aria-label` like "10 of 24 books, 42 percent."
- [ ] Optional: turn on a screen reader (VoiceOver on Mac: Cmd+F5; Narrator on Windows: Ctrl+Win+Enter) and confirm it reads the label.

## Change 2: Show how many books are left

*Sections: §3, §7*

> **From Hannah (reader):** "Percent doesn't motivate me. Tell me how many more books I need."

**Step 1** (§3). Under **US-4**, add these lines after its last *Given/when/then* line:

```markdown
- *Given* a goal of 24 and 10 books finished this year, *when* I open "Progress," *then* the line "14 more books to reach your goal." appears under the progress bar.
- *Given* a goal of 24 and 23 books finished, *then* the line reads "1 more book to reach your goal."
- *Given* the goal is reached, *then* that line is not shown.
```

**Step 2** (§7, under **Progress**, right after the bullet that starts with "A heading with the current year"). Add this:

```markdown
- Under the progress bar: "\<n\> more books to reach your goal." ("book" when n is 1). It is not shown once the goal is reached.
```

**Check it** (after the AI updates the app):

- [ ] Goal 24, 10 finished: "14 more books to reach your goal."
- [ ] Set the goal to 11: "1 more book to reach your goal."
- [ ] Set the goal to 10: the line disappears and "Goal reached! 🎉" shows.

## Change 3: Show a count of books by status

*Sections: §3, §7*

> **From Chris (reader):** "I want to see how long my want-to-read pile is getting."

**Step 1** (§3). Under **US-1**, add these lines after its last *Given/when/then* line:

```markdown
- *Given* 2 books are Reading, 1 is Want to read, and 2 are Finished, *when* I open "My books," *then* the line "5 books: 2 Reading, 1 Want to read, 2 Finished" appears above the table.
```

**Step 2** (§7, under **My books**). Add this:

```markdown
- Above the table, the line "\<total\> books: \<a\> Reading, \<b\> Want to read, \<c\> Finished" ("book" when the total is 1). It always counts every book in the log. It is not shown when the log is empty.
```

**Check it** (after the AI updates the app):

- [ ] Add 2 Reading, 1 Want to read, and 2 Finished books: the line says "5 books: 2 Reading, 1 Want to read, 2 Finished."
- [ ] Change a book from Reading to Finished: the counts update.
- [ ] With an empty log, the line is not shown.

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
