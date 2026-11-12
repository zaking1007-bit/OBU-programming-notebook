# Split Scroll

*A torn scroll, two halves, one pair.*

You and your partner each hold **half of the data** for three chained clues. No clue can be solved with only one half. Solve all three in Python, and Clue 3 gives each of you **half of a scroll**. Put the halves back together and the scroll becomes a Bible verse.

Your partner is listed in `PAIRS.md` and in your email.

## The one big rule: email only

You know who your partner is, but **every message still goes by email**. No talking, texting, group chats, or notes. This is practice for the next three weeks, when you won't know who your partners are.

1. **CC the game master (timothy.darr@okbu.edu) on every email you send.**
2. **Your code must compute every answer.** Don't work it out by hand.
3. **Don't change the data** in your file.

| Email | To | CC |
|---|---|---|
| Trading data or scroll halves | your partner | the game master |
| An answer (`ANSWER C1`...) or the scroll (`SCROLL`) | the game master | your partner |

## How to play

1. Save the attachment, rename it from `.txt` to `.py`, and open it in VS Code. **Read the top of the file.**
2. **Trade data.** Copy your data out of your file and paste it into the body of an email to your partner. Paste theirs into your file, under `# Paste your partner's data here:`.
3. **Solve Clue 1.** Write code that computes the answer, then run `unlock(1, answer)`. A right answer prints Clue 2. Copy it into your file as a comment.
4. **Score it.** Email the answer to the game master and CC your partner:
   **Subject:** `ANSWER C1 - your answer`
5. Do the same for **Clue 2** and **Clue 3**. Both of you have to run `unlock(3, ...)` in your own file, because each file unlocks a different half of the scroll.
6. **Rebuild the scroll.** Email your half (a dictionary) to your partner. Combine the two dictionaries into one, then join the words in order of their keys. Check it with `check_scroll(text)`.
7. **Email the verse** to the game master, CC your partner, and give its **book, chapter, and verse**:
   **Subject:** `SCROLL - the whole verse`

## Sending Python data by email

Python is picky about quote marks, and email programs like to "fix" them.

| Do | Don't |
|---|---|
| Copy the whole line from VS Code, from the variable name to the last `]` or `}` | Retype the data by hand |
| Paste into the **body** of the email | Attach your `.py` file |
| Paste it into VS Code exactly as it arrived | Edit the data inside Outlook |

**Look before you run.** What you paste should be exactly your partner's three variable names, each followed by `=` and a list or dict. If it has anything else in it (`import`, `open(`, `os.`, a function call), **don't run it.** Tell the game master. Never run code that someone emails you until you've read it.

If Python says **`SyntaxError: invalid character '’'`**, a straight quote `'` turned curly `’` or `‘`. In VS Code, press **Ctrl+H** (**Cmd+Option+F** on a Mac), find the curly quote, and replace all of them with a straight `'`. Do the same for `“` and `”` if you see them.

## Points

| | |
|---|---|
| Each clue answer emailed in, with you on the email | **+5** |
| The rebuilt scroll, with its book, chapter, and verse, and you on the email | **+5** |

That's 20 points each. There's no speed bonus this week, so take your time and get the email routine right.

## Allowed in your code

Lists, tuples, dictionaries, sets, loops, `if`, comprehensions, and string methods. **Not allowed:** the `collections` module, `lambda`, or classes.
