# Textbook Swap Board: Change Requests

Your team has built the first version of the Textbook Swap Board from the PRD your instructor handed out, `textbook-swap-board-prd.md`. All the edits below go in **your team's copy** of that file. Now the stakeholders have asked for **three changes**. This sheet tells you exactly what to change in your PRD, how to get the AI to update the app, and how to check its work.

## Before you start

- [ ] Your first version runs: `python app.py`, then open http://localhost:8000.
- [ ] Every acceptance test in §9 of the PRD passes. Fix anything that fails **before** you go on, so you'll know that any new problem came from the changes.
- [ ] Save a copy of the working version: commit it to Git, or copy the whole folder to one named `version-1`.

## Rules for these changes

- Change **only §1, §2, §3, and §7** of the PRD. Do not change §4, §5, §6, or §9. None of these changes needs a new field, a new API route, or a new rule on the server. They all happen in the browser.
- Copy the text in each step **exactly**, including the punctuation and the `\<` and `\>` marks. The AI builds what the spec says, word for word.
- **Add** means put the new text where the step says. **Find … Replace** means find the old text in the PRD (use your editor's Find, Ctrl+F or Cmd+F) and put the new text in its place.
- Make all three changes before you go to the AI.

## Change 1: Help new students search

*Sections: §2, §3, §7*

> **From the transfer student office:** "New transfer students don't know our course codes. They search, get nothing, and give up."

**Step 1** (§2). Add this row at the end of the personas table:

```markdown
| Lucas, 20 | Transfer student in his first semester here | Find a used copy of his chemistry book | Doesn't know this school's course codes, and a search that finds nothing gives him no hint why | Laptop browser; medium |
```

**Step 2** (§3, under **US-3**). Find this text:

```markdown
- *Given* nothing matches, *then* the page shows "No books for \<search\>."
```

Replace it with:

```markdown
- *Given* nothing matches, *then* the page shows "No books for \<search\>. Try just the subject letters, like CHEM, or check the course code in the class schedule."
```

**Step 3** (§7, under **Browse books**). Find this text:

```markdown
A "Course code" search box (empty shows everything)
```

Replace it with:

```markdown
A "Course code" search box (empty shows everything) with the gray placeholder text "Example: CHEM 1114" and the note "Use the subject letters and number from the class schedule" under it,
```

**Step 4** (§7, under **Browse books**). Find this text:

```markdown
No matches: "No books for \<search\>."
```

Replace it with:

```markdown
No matches: "No books for \<search\>. Try just the subject letters, like CHEM, or check the course code in the class schedule."
```

**Check it** (after the AI updates the app):

- [ ] The empty search box shows gray "Example: CHEM 1114" text, with the note under it.
- [ ] Search for "BIO" with no BIO books: the message includes the hint about subject letters.
- [ ] Search for "chem" with CHEM books listed: they still show.

## Change 2: Say FREE and Swap in the price column

*Sections: §3, §7*

> **From Noah (student):** "A dash in the price column made me think the seller forgot to add a price. I almost skipped a free book."

**Step 1** (§3, under **US-1**). Find this text:

```markdown
the price is saved as 0 and shown as "—".
```

Replace it with:

```markdown
the price is saved as 0 and shown as "FREE" for Free listings or "Swap" for Swap listings.
```

**Step 2** (§7, under **Browse books**). Find this text:

```markdown
Price ("$45" or "—")
```

Replace it with:

```markdown
Price ("$45," "FREE," or "Swap")
```

**Check it** (after the AI updates the app):

- [ ] A Free listing shows "FREE" in the Price column.
- [ ] A Swap listing shows "Swap" in the Price column.
- [ ] A Sell listing still shows the price, like "$45."

## Change 3: Ask before marking a listing gone

*Sections: §1, §3, §7*

> **From Rachel (seller):** "I marked the wrong book as gone, and now no one can see the one I still have."

**Step 1** (§1). Add this line at the end of the **Out of scope** list:

```markdown
- Relist a book that was marked gone
```

**Step 2** (§3, under **US-4**). Find this text:

```markdown
- *Given* an available listing, *when* I pick it on "Mark as gone" and click "Mark as gone," *then* "Listing removed." appears and it no longer appears on "Browse books."
```

Replace it with:

```markdown
- *Given* an available listing, *when* I pick it on "Mark as gone" and click "Mark as gone," *then* the question "Mark "\<title\>" as gone? It will be removed from the board for everyone." appears with a "Yes, it's gone" button and a "No, keep it" button, and nothing is saved yet.
- *Given* the question is showing, *when* I click "Yes, it's gone," *then* "Listing removed." appears and it no longer appears on "Browse books."
- *Given* the question is showing, *when* I click "No, keep it," *then* the question closes and the listing is still available.
```

**Step 3** (§7, under **Mark as gone**). Find this text:

```markdown
- A "Mark as gone" button that shows "Listing removed."
```

Replace it with:

```markdown
- A "Mark as gone" button. Clicking it does not save anything yet. It shows the question "Mark "\<title\>" as gone? It will be removed from the board for everyone." with a "Yes, it's gone" button (marks the listing gone and shows "Listing removed.") and a "No, keep it" button (closes the question; nothing changes). The question appears on the page itself, not in a browser pop-up.
```

**Check it** (after the AI updates the app):

- [ ] Click "Mark as gone": the question names the book, and the listing is still on Browse books.
- [ ] Click "No, keep it": nothing changes.
- [ ] Click "Mark as gone" again, then "Yes, it's gone": "Listing removed." appears and the listing is gone from Browse books.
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
