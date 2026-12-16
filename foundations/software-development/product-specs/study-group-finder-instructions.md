# Study Group Finder: Change Requests

Your team has built the first version of the Study Group Finder from the PRD your instructor handed out, `study-group-finder-prd.md`. All the edits below go in **your team's copy** of that file. Now the stakeholders have asked for **three changes**. This sheet tells you exactly what to change in your PRD, how to get the AI to update the app, and how to check its work.

## Before you start

- [ ] Your first version runs: `python app.py`, then open http://localhost:8000.
- [ ] Every acceptance test in §9 of the PRD passes. Fix anything that fails **before** you go on, so you'll know that any new problem came from the changes.
- [ ] Save a copy of the working version: commit it to Git, or copy the whole folder to one named `version-1`.

## Rules for these changes

- Change **only §1, §2, §3, and §7** of the PRD. Do not change §4, §5, §6, or §9. None of these changes needs a new field, a new API route, or a new rule on the server. They all happen in the browser.
- Copy the text in each step **exactly**, including the punctuation and the `\<` and `\>` marks. The AI builds what the spec says, word for word.
- **Add** means put the new text where the step says. **Find … Replace** means find the old text in the PRD (use your editor's Find, Ctrl+F or Cmd+F) and put the new text in its place.
- Make all three changes before you go to the AI.

## Change 1: Make sessions readable on a phone

*Sections: §2, §7*

> **From the Calculus I instructor:** "Half my students are commuters who only check things on their phones. The eight-column table is unreadable on a phone."

**Step 1** (§2). Add this row at the end of the personas table:

```markdown
| Ana, 18 | Commuter student who only has a phone | Find a session she can make between bus rides | The eight-column table is too wide to read on her phone | Phone browser only; high |
```

**Step 2** (§7, under **Upcoming sessions**, right after the bullet that starts with "A table with the columns"). Add this:

```markdown
- On screens narrower than 600 pixels, the table is replaced by one card per session, in the same order. Each card shows the date and time in bold on the first line, then Topic, Unit, Location, Organizer, Spots, and Members, each on its own line with its label (for example "Location: Library room 204").
```

**Check it** (after the AI updates the app):

- [ ] Make the browser window narrow (or open the browser's developer tools and pick a phone view). Upcoming sessions shows cards, not a table.
- [ ] Each card shows the date and time in bold, then each field on its own labeled line.
- [ ] Make the window wide again: the table comes back.

## Change 2: Show friendly dates and times

*Sections: §3, §7*

> **From Marcus (student):** "I have to do math to figure out what 19:00 is, and I never know what day 2026-11-19 is."

**Step 1** (§3). Under **US-2**, add these lines after its last *Given/when/then* line:

```markdown
- *Given* a session tomorrow at 19:00, *when* I open "Upcoming sessions," *then* its date is shown in the short form, like "Thu, Nov 19" (short weekday, short month, day), and its time as "7:00 PM."
```

**Step 2** (§7, under **Upcoming sessions**, right after the bullet that starts with "A table with the columns"). Add this:

```markdown
- Dates are shown like "Thu, Nov 19" (short weekday, short month, day) and times like "7:00 PM" (12-hour with AM or PM) everywhere on the page: in the table, the cards, the "Join a session" drop-down, and messages.
```

**Check it** (after the AI updates the app):

- [ ] Create a session for tomorrow at 19:00. It shows as "7:00 PM," with tomorrow's date written like "Thu, Nov 19."
- [ ] Create a session for tomorrow at 09:30. It shows as "9:30 AM."
- [ ] The "Join a session" drop-down uses the same date and time formats.
- [ ] The date and time pickers on "Create session" still work, and the session is saved with the right date and time.

## Change 3: Make the join message specific

*Sections: §3, §7*

> **From Elena (organizer):** "People join and then forget where we're meeting. Tell them when they join."

**Step 1** (§3, under **US-3**). Find this text:

```markdown
- *Given* a session with 2 of 4 spots filled, *when* I choose it on "Join a session," type "Marcus," and click "Join," *then* "You joined." appears and the session shows 3 of 4.
```

Replace it with:

```markdown
- *Given* the session "Chain rule practice" in Library room 204 tomorrow at 7:00 PM, with 2 of 4 spots filled, *when* I choose it on "Join a session," type "Marcus," and click "Join," *then* "You joined Chain rule practice on \<tomorrow's date\> at 7:00 PM in Library room 204." appears, with tomorrow's date in the short form (like "Thu, Nov 19"), the "Your name" box clears, and the session shows 3 of 4.
```

**Step 2** (§7, under **Join a session**). Find this text:

```markdown
Otherwise add the name and show "You joined."
```

Replace it with:

```markdown
Otherwise add the name, clear the "Your name" box, and show "You joined \<topic\> on \<date\> at \<time\> in \<location\>." using the date and time formats from this section.
```

**Check it** (after the AI updates the app):

- [ ] Join a session: the message names the topic, date, time, and location.
- [ ] After joining, the "Your name" box is empty.
- [ ] Joining with a name that's already in the session still shows "You're already in this session."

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
