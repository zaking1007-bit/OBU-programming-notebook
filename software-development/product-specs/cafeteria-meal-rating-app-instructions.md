# Cafeteria Meal Rating App: Change Requests

Your team has built the first version of the Cafeteria Meal Rating App from the PRD your instructor handed out, `cafeteria-meal-rating-app-prd.md`. All the edits below go in **your team's copy** of that file. Now the stakeholders have asked for **three changes**. This sheet tells you exactly what to change in your PRD, how to get the AI to update the app, and how to check its work.

## Before you start

- [ ] Your first version runs: `python app.py`, then open http://localhost:8000.
- [ ] Every acceptance test in §9 of the PRD passes. Fix anything that fails **before** you go on, so you'll know that any new problem came from the changes.
- [ ] Save a copy of the working version: commit it to Git, or copy the whole folder to one named `version-1`.

## Rules for these changes

- Change **only §1, §2, §3, and §7** of the PRD. Do not change §4, §5, §6, or §9. None of these changes needs a new field, a new API route, or a new rule on the server. They all happen in the browser.
- Copy the text in each step **exactly**, including the punctuation and the `\<` and `\>` marks. The AI builds what the spec says, word for word.
- **Add** means put the new text where the step says. **Find … Replace** means find the old text in the PRD (use your editor's Find, Ctrl+F or Cmd+F) and put the new text in its place.
- Make all three changes before you go to the AI.

## Change 1: Make ratings readable by a screen reader

*Sections: §2, §3, §7*

> **From Kayla (student):** "My screen reader reads the stars as 'black star, black star, black star, white star.' I can't tell what the rating is."

**Step 1** (§2). Add this row at the end of the personas table:

```markdown
| Kayla, 20 | Junior who is blind and uses a screen reader | Find out which meal is rated best before she gets in line | Her screen reader reads "★★★★☆" as a string of "black star, white star" | Phone with the VoiceOver screen reader; high |
```

**Step 2** (§3, under **US-3**). Find this text:

```markdown
*then* it shows "4.3 ★ (3 ratings)."
```

Replace it with:

```markdown
*then* it shows "4.3 out of 5 stars (3 ratings)."
```

**Step 3** (§7, under **Today's meals**). Find this text:

```markdown
Rating ("4.3 ★ (3 ratings)" or "No ratings yet")
```

Replace it with:

```markdown
Rating ("4.3 out of 5 stars (3 ratings)," "5 out of 5 stars (1 rating)," or "No ratings yet")
```

**Step 4** (§7, under **Meal details**). Find this text:

```markdown
as "★★★★☆ – comment."
```

Replace it with:

```markdown
as "4 out of 5 stars – comment." Ratings are never shown as star symbols alone.
```

**Check it** (after the AI updates the app):

- [ ] A meal rated 5, 4, and 4 shows "4.3 out of 5 stars (3 ratings)."
- [ ] A meal with one rating of 5 shows "5 out of 5 stars (1 rating)."
- [ ] Meal details shows each comment as "4 out of 5 stars – comment," with no star symbols.

## Change 2: Show today's top pick

*Sections: §3, §7*

> **From Diego (student):** "Just tell me the best thing today. I don't want to read the whole list."

**Step 1** (§3). Under **US-3**, add these lines after its last *Given/when/then* line:

```markdown
- *Given* today's meals are "Chicken alfredo" at Pasta (average 4.7) and "Tacos" at Grill (average 3.5), *when* I open "Today's meals," *then* the line "Top pick today: Chicken alfredo – Pasta (4.7 out of 5 stars)" appears above the table.
- *Given* no meal today has a rating yet, *when* I open "Today's meals," *then* no top-pick line appears.
```

**Step 2** (§7, under **Today's meals**). Add this:

```markdown
- Above the table, the line "Top pick today: \<meal\> – \<station\> (\<average\> out of 5 stars)" for the first meal in the table that has ratings. If no meal has ratings yet, the line is not shown.
```

**Check it** (after the AI updates the app):

- [ ] With no ratings yet, there is no top-pick line.
- [ ] Rate one meal 5 and another 3: the top-pick line names the meal rated 5.
- [ ] Rate the other meal 5 several times so its average is higher: the top-pick line switches to it.

## Change 3: Show the new average after rating

*Sections: §3, §7*

> **From Linda (dining manager):** "Students like seeing that their rating counted. Show them the new average right away."

**Step 1** (§3, under **US-2**). Find this text:

```markdown
- *Given* "Chicken alfredo" is on today's menu, *when* I choose it on "Rate a meal," pick 4 stars, and click "Submit rating," *then* "Thanks for rating!" appears.
```

Replace it with:

```markdown
- *Given* "Chicken alfredo" is on today's menu with ratings 5 and 4, *when* I choose it on "Rate a meal," pick 4 stars, and click "Submit rating," *then* "Thanks for rating! Chicken alfredo now averages 4.3 out of 5 stars (3 ratings)." appears.
```

**Step 2** (§7, under **Rate a meal**). Find this text:

```markdown
Success: "Thanks for rating!" and the comment box clears.
```

Replace it with:

```markdown
Success: "Thanks for rating! \<meal\> now averages \<average\> out of 5 stars (\<count\> ratings)." using the numbers after the new rating is counted ("1 rating" for one), and the comment box clears.
```

**Check it** (after the AI updates the app):

- [ ] Rate a meal with no ratings 5: the message says it now averages 5.0 out of 5 stars (1 rating).
- [ ] Rate the same meal 4 and then 4 again: the last message says 4.3 out of 5 stars (3 ratings).
- [ ] The average on "Today's meals" matches the one in the message.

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
