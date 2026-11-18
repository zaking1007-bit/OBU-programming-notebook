# Club Event Calendar: Change Requests

Your team has built the first version of the Club Event Calendar from the PRD your instructor handed out, `club-event-calendar-prd.md`. All the edits below go in **your team's copy** of that file. Now the stakeholders have asked for **three changes**. This sheet tells you exactly what to change in your PRD, how to get the AI to update the app, and how to check its work.

## Before you start

- [ ] Your first version runs: `python app.py`, then open http://localhost:8000.
- [ ] Every acceptance test in §9 of the PRD passes. Fix anything that fails **before** you go on, so you'll know that any new problem came from the changes.
- [ ] Save a copy of the working version: commit it to Git, or copy the whole folder to one named `version-1`.

## Rules for these changes

- Change **only §1, §2, §3, and §7** of the PRD. Do not change §4, §5, §6, or §9. None of these changes needs a new field, a new API route, or a new rule on the server. They all happen in the browser.
- Copy the text in each step **exactly**, including the punctuation and the `\<` and `\>` marks. The AI builds what the spec says, word for word.
- **Add** means put the new text where the step says. **Find … Replace** means find the old text in the PRD (use your editor's Find, Ctrl+F or Cmd+F) and put the new text in its place.
- Make all three changes before you go to the AI.

## Change 1: Make long events easy to skim on a phone

*Sections: §2, §7*

> **From Mateo (student):** "One club wrote a whole paragraph for its event, and I had to scroll forever on my phone to see anything else."

**Step 1** (§2). Add this row at the end of the personas table:

```markdown
| Mateo, 19 | Sophomore who checks events on his phone on the way to class | Skim this week's events in a few seconds | Long event descriptions push everything else off his screen | Phone browser only; high |
```

**Step 2** (§7, under **Upcoming events**, right after the bullet that starts with "For each date, a heading like"). Add this:

```markdown
- A description longer than 100 characters shows only its first 100 characters, then "…" and a "Show more" button. Clicking "Show more" shows the whole description and changes the button to "Show less." On screens narrower than 600 pixels, each event is a card with the time and title in bold on the first line and the club and location on the next line.
```

**Check it** (after the AI updates the app):

- [ ] Add an event with a 300-character description: only the first 100 characters show, then "…" and "Show more."
- [ ] Click "Show more": the full description shows and the button says "Show less." Click it again to shorten it.
- [ ] An event with a short description has no button.
- [ ] Make the window narrow (or use a phone view in the developer tools): each event is a card with the time and title in bold.

## Change 2: Count events under each date

*Sections: §3, §7*

> **From Olivia (Pre-Med Club):** "We want to pick nights that aren't already busy. Show how many events each day has."

**Step 1** (§3). Under **US-2**, add these lines after its last *Given/when/then* line:

```markdown
- *Given* 3 upcoming events tomorrow and 1 the day after, *when* I open "Upcoming events," *then* tomorrow's heading ends with "· 3 events" and the next day's heading ends with "· 1 event."
- *Given* I choose a club in the Club box, *then* each heading counts only that club's events.
```

**Step 2** (§7, under **Upcoming events**). Find this text:

```markdown
a heading like "Friday, November 20,"
```

Replace it with:

```markdown
a heading like "Friday, November 20 · 3 events" (the number of events listed under it, "1 event" for one, counting only the events the Club drop-down shows),
```

**Check it** (after the AI updates the app):

- [ ] Add 3 events tomorrow and 1 the day after: the headings end with "· 3 events" and "· 1 event."
- [ ] Choose one club: the counts change to that club's events only.
- [ ] Canceled events still count (they're still listed).

## Change 3: Ask before canceling an event

*Sections: §1, §3, §7*

> **From the student activities office:** "An officer canceled the wrong club's event, and it couldn't be undone."

**Step 1** (§1). Add this line at the end of the **Out of scope** list:

```markdown
- Undo a canceled event
```

**Step 2** (§3, under **US-4**). Find this text:

```markdown
- *Given* an upcoming event "Speaker Night," *when* I choose it on "Cancel event" and click "Cancel event," *then* "Event canceled." appears and on "Upcoming events" it shows "CANCELED" next to its title.
```

Replace it with:

```markdown
- *Given* an upcoming event "Speaker Night," *when* I choose it on "Cancel event" and click "Cancel event," *then* the question "Cancel "Speaker Night" on \<date\> at \<time\>? Everyone will see it as CANCELED." appears with a "Yes, cancel it" button and a "No, keep it" button, and nothing is saved yet.
- *Given* the question is showing, *when* I click "Yes, cancel it," *then* "Event canceled." appears and on "Upcoming events" it shows "CANCELED" next to its title.
- *Given* the question is showing, *when* I click "No, keep it," *then* the question closes and the event is not canceled.
```

**Step 3** (§7, under **Cancel event**). Find this text:

```markdown
- A "Cancel event" button that shows "Event canceled."
```

Replace it with:

```markdown
- A "Cancel event" button. Clicking it does not save anything yet. It shows the question "Cancel "\<title\>" on \<date\> at \<time\>? Everyone will see it as CANCELED." with a "Yes, cancel it" button (cancels the event and shows "Event canceled.") and a "No, keep it" button (closes the question; nothing changes). The question appears on the page itself, not in a browser pop-up.
```

**Check it** (after the AI updates the app):

- [ ] Click "Cancel event": the question names the event, date, and time; the event is not canceled yet.
- [ ] Click "No, keep it": nothing changes.
- [ ] Click "Cancel event" again, then "Yes, cancel it": "Event canceled." appears and the event shows CANCELED.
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
