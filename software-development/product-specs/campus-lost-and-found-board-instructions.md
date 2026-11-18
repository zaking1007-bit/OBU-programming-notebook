# Campus Lost & Found Board: Change Requests

Your team has built the first version of the Campus Lost & Found Board from the PRD your instructor handed out, `campus-lost-and-found-board-prd.md`. All the edits below go in **your team's copy** of that file. Now the stakeholders have asked for **three changes**. This sheet tells you exactly what to change in your PRD, how to get the AI to update the app, and how to check its work.

## Before you start

- [ ] Your first version runs: `python app.py`, then open http://localhost:8000.
- [ ] Every acceptance test in §9 of the PRD passes. Fix anything that fails **before** you go on, so you'll know that any new problem came from the changes.
- [ ] Save a copy of the working version: commit it to Git, or copy the whole folder to one named `version-1`.

## Rules for these changes

- Change **only §1, §2, §3, and §7** of the PRD. Do not change §4, §5, §6, or §9. None of these changes needs a new field, a new API route, or a new rule on the server. They all happen in the browser.
- Copy the text in each step **exactly**, including the punctuation and the `\<` and `\>` marks. The AI builds what the spec says, word for word.
- **Add** means put the new text where the step says. **Find … Replace** means find the old text in the PRD (use your editor's Find, Ctrl+F or Cmd+F) and put the new text in its place.
- Make all three changes before you go to the AI.

## Change 1: Make the board readable when zoomed in

*Sections: §2, §7*

> **From campus facilities:** "Our front-desk worker, Mr. Okafor, has low vision and zooms his browser to 200%. At that size the board runs off the screen."

**Step 1** (§2). Add this row at the end of the personas table:

```markdown
| Mr. Okafor, 64 | Facilities front-desk worker with low vision | Check the board for items people hand in at his desk | Wide tables run off the screen when he zooms in | Desktop browser zoomed to 200%; low |
```

**Step 2** (§7, right after the paragraph that starts with **Every page:**). Add this:

```markdown
**Readability (every page):** text is at least 16 pixels tall. At 200% browser zoom in a 1280-pixel-wide window, no page scrolls sideways. When the Browse posts table doesn't fit, each post is shown as a card instead, with one labeled field per line (for example "Location: Smith Hall lounge"). The post type is written as **LOST** or **FOUND** in bold capital letters, so it never depends on color alone.
```

**Check it** (after the AI updates the app):

- [ ] Zoom the browser to 200% (Ctrl and + on Windows, Cmd and + on a Mac). No page has a sideways scroll bar.
- [ ] At 200%, Browse posts shows cards with labeled fields, such as "Location: Smith Hall lounge."
- [ ] At normal zoom (Ctrl/Cmd and 0), Browse posts is a table again.
- [ ] The type of every post shows as **LOST** or **FOUND** in bold capitals.

## Change 2: Add a summary line

*Sections: §3, §7*

> **From Priya (RA):** "When I open the board, I want to know at a glance how much is out there."

**Step 1** (§3). Under **US-2**, add these lines after its last *Given/when/then* line:

```markdown
- *Given* 2 open Lost posts and 1 open Found post, *when* I open "Browse posts," *then* the line "3 open posts: 2 Lost, 1 Found" appears above the table.
- *Given* only 1 open post, and it is Lost, *when* I open "Browse posts," *then* the line reads "1 open post: 1 Lost, 0 Found."
- *Given* I choose "Found" in the Type box, *then* the summary line still counts every open post.
```

**Step 2** (§7, under **Browse posts**). Add this:

```markdown
- A summary line at the top: "\<n\> open posts: \<x\> Lost, \<y\> Found" ("post" when n is 1). It always counts every open post, whatever the Type drop-down is set to. It is not shown when there are no open posts.
```

**Check it** (after the AI updates the app):

- [ ] With 2 Lost and 1 Found post open, the line "3 open posts: 2 Lost, 1 Found" is above the table.
- [ ] Choose "Found" in the Type drop-down: the line still says 3 open posts.
- [ ] Resolve posts until one Lost post is left: the line reads "1 open post: 1 Lost, 0 Found."
- [ ] Resolve the last post: the summary line is gone and "No posts yet." shows.

## Change 3: Ask before resolving a post

*Sections: §1, §3, §7*

> **From Jordan (student):** "I resolved the wrong post by accident, and there's no way to get it back."

**Step 1** (§1). Add this line at the end of the **Out of scope** list:

```markdown
- Undo a post that was marked resolved
```

**Step 2** (§3, under **US-4**). Find this text:

```markdown
- *Given* an open post "Black North Face jacket," *when* I pick it on the "Mark resolved" page and click "Mark resolved," *then* "Marked resolved." appears and the post no longer appears on "Browse posts."
```

Replace it with:

```markdown
- *Given* an open post "Black North Face jacket," *when* I pick it on the "Mark resolved" page and click "Mark resolved," *then* the question "Resolve "Black North Face jacket"? It will disappear from the board for everyone." appears with a "Yes, resolve it" button and a "No, keep it" button, and nothing is saved yet.
- *Given* the question is showing, *when* I click "Yes, resolve it," *then* "Marked resolved." appears and the post no longer appears on "Browse posts."
- *Given* the question is showing, *when* I click "No, keep it," *then* the question closes and the post is still open.
```

**Step 3** (§7, under **Mark resolved**). Find this text:

```markdown
- A "Mark resolved" button that resolves the chosen post and shows "Marked resolved."
```

Replace it with:

```markdown
- A "Mark resolved" button. Clicking it does not save anything yet. It shows the question "Resolve "\<title\>"? It will disappear from the board for everyone." with a "Yes, resolve it" button (resolves the post and shows "Marked resolved.") and a "No, keep it" button (closes the question; nothing changes). The question appears on the page itself, not in a browser pop-up.
```

**Check it** (after the AI updates the app):

- [ ] Click "Mark resolved": the question appears and the post is still on Browse posts.
- [ ] Click "No, keep it": the question closes and the post is still open.
- [ ] Click "Mark resolved" again, then "Yes, resolve it": "Marked resolved." appears and the post is gone from Browse posts.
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
