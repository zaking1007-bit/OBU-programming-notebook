# Find Your Partner

*"Two are better than one..." if you can find each other.*

You hold **half of a puzzle**. Someone in this class holds the other half, and **nobody is told who**. Your file is in your notebook repo, in `python/find-your-partner/`. It says only which puzzle you have (for example, `F04`), which half (`A` or `B`), what data you have, and what you're missing.

- **Half A** has data.
- **Half B** has more data **and the question**.

Find your partner, solve the puzzle together in Python, and your pair gets **one piece of a short Bible verse**. Every pair has a different piece. Put all the pieces together to rebuild the verse.

## The rules: email only

No talking, texting, group chats, notes, or hand signals. **Every message goes by email.**

1. **CC the game master (timothy.darr@okbu.edu) on every email you send.**
2. **You can send at most 3 whole-class emails.** A whole-class email is any email sent to **4 or more classmates**. **Reply-all counts!** Send everything else to one or a few people.
3. **Your code must compute the answer.** Don't work it out by hand.
4. **Don't change the data** in your file.

`CLASS_LIST.md`, in the same folder as your file, has everyone's name and email, plus a line you can paste into the To box for a whole-class email.

| Email | To | CC |
|---|---|---|
| Looking for your partner | one, a few, or (at most 3 times) the whole class | the game master |
| Trading data with your partner | your partner | the game master |
| Your answer (`ANSWER F04 - ...`) or the verse (`SCROLL - ...`) | the game master | your partner |
| Sharing your scroll piece | whoever needs it | the game master |

**Can't email someone, or would rather not contact a particular classmate?** Email the game master privately. They'll pass messages for you or arrange another way to take part. Asking never costs points, and neither do messages the game master passes for you.

## How to play

1. **Pull your notebook repo** (`git pull`). Open your file in `python/find-your-partner/` in VS Code. **Read the top of the file.** Work in that file, and commit and push it when you're done, like any other notebook work.
2. **Find your partner.** Plan before you hit Send. You only get 3 whole-class emails, and so does everyone else.
3. **Trade data.** Paste your data line into the body of an email. If you hold half B, **also paste the question** into it, because half A doesn't have it. When your partner's data arrives, paste it into **`partner.txt`** and save. Your file reads it with `read_partner()`.
4. **Solve it.** Write code that computes the answer, then run `unlock(answer)`. A right answer prints your pair's piece of the scroll, a small dictionary like `{3: 'word', 8: 'word'}`.
5. **Score it.** Email the answer to the game master and CC your partner:
   **Subject:** `ANSWER F04 - your answer` (use your own puzzle number)
6. **Share your piece and collect the others.** Every pair's piece is needed.
7. **Rebuild the verse.** Paste every piece into **`pieces.txt`**, one per line. `read_pieces()` gives you them as a list. Combine them **in a loop** into one dictionary, then join the words in order of their keys (`sorted()` and `" ".join()`). Check it with `check_scroll(text)`.
8. **Email the verse** to the game master, with your partner on the email. Include its **book, chapter, and verse**, and **paste your code** that combined the pieces:
   **Subject:** `SCROLL - the whole verse`

## Sending Python data by email

This changed since last week:

- **Sending:** copy the whole line from VS Code, from the variable name to the last `]` or `}`, and paste it into the **body** of the email. Don't retype it, and don't attach your `.py` file.
- **Receiving:** paste what your partner sent into **`partner.txt`**, never into your `.py` file. Scroll pieces go in **`pieces.txt`**, one per line. Your file reads both as **data only**, so nothing pasted can run as code. Curly quotes from email are fixed for you.
- If `read_partner()` says the paste **isn't plain data**, look at what you were sent. If it has anything besides a list or dictionary (`import`, `open(`, `os.`, a function call), tell the game master.

## Points

| | |
|---|---|
| Your puzzle's answer emailed in, with you on the email | **+10** |
| The whole verse, with its reference and your code, sent once your own puzzle is solved, with you on the email | **+5** |
| Each whole-class email over your limit of 3 | **−2** |

There's no speed bonus. The challenge this week is doing it with **few emails**.

## Allowed in your code

Lists, tuples, dictionaries, sets, loops, `if`, comprehensions, and string methods. **Not allowed:** the `collections` module, `lambda`, or classes.
