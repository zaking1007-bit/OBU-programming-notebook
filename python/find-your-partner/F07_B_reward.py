"""FIND YOUR PARTNER - an email puzzle for CIS 1703

PUZZLE F07: A Good Reward          YOUR HALF: B

YOU HAVE:       rates: each worker's reward rate, in points per hour. And
                the question.
YOU'RE MISSING: every shift each worker worked (who, and how many hours).

Someone else in this class holds F07 half A. You don't know who. Find them -
by EMAIL only. Your partner does NOT have the question. Copy THE QUESTION
(below) into your email along with your data.

HOW TO PLAY
  1. Find your partner by email. CC the game master on every email:
     timothy.darr@okbu.edu
     You get at most 3 emails to the whole class, so make them count.
  2. Trade data. Copy your data line out of this file into the email. Paste
     your partner's line into partner.txt, NOT into this file.
  3. Write Python code that COMPUTES the answer. Check it with unlock(answer).
  4. A right answer gives your pair a PIECE of a scroll. Email your answer to
     the game master and CC your partner:   Subject:  ANSWER F07 - your answer
  5. Every pair has a different piece. Share yours, collect the others, and
     rebuild the whole verse. Check it with check_scroll(text).

Allowed: lists, tuples, dicts, sets, loops, if, comprehensions, string methods.
Not allowed: the collections module, lambda, classes.

Save this file as F07_B_reward.py and run it with:  python F07_B_reward.py
"""

# ======================================================================
# PUZZLE MACHINERY - don't change this section. Scroll down to the puzzle.
# ======================================================================
import ast as _ast, base64 as _b64, hashlib as _h, os as _os, re as _re
_ID = 'F07'
_SALT = 'obu-cis1703-find-your-partner-fall-2026'
_CHECK = '4aa6d4214b7eaad0e72c92b68eaa3531e77dcab7b5e4f3b08f94dde3c7056d16'
_PIECE = 'ahXRfA51Z6aA4q8aDGBjyc3woZHIgnfImQ=='
_SCROLL = '0c4b4bcd36bbf4516384f827e2c910145ea0704c82a179551cdaab3d5a32688b'
_N_PIECES = 9
def _n(a): return " ".join(str(a).lower().split())
def _ks(k, n):
    out, i = b"", 0
    while len(out) < n:
        out += _h.sha256(k + i.to_bytes(4, "big")).digest(); i += 1
    return out[:n]
def unlock(answer):
    """Check your answer. If it is right, print your piece of the scroll."""
    if _h.sha256(f"{_SALT}|{_ID}|check|{_n(answer)}".encode()).hexdigest() != _CHECK:
        print(f"{_ID}: {answer!r} is not quite right. print() your values and try again.")
        return False
    k = _h.sha256(f"{_SALT}|{_ID}|key|{_n(answer)}".encode()).digest()
    d = _b64.b64decode(_PIECE)
    print("=" * 72)
    print(f"{_ID} SOLVED! Here is your pair's piece of the scroll:")
    print()
    print("    " + bytes(a ^ b for a, b in zip(d, _ks(k, len(d)))).decode())
    print()
    print(f"1. EMAIL the game master:  Subject: ANSWER {_ID} - {answer}   (CC your partner)")
    print(f"2. SHARE this piece with the class. Every pair's piece is needed.")
    print("=" * 72)
    return True
def check_scroll(text):
    """Check the class's rebuilt scroll (a string)."""
    t = " ".join(_re.sub(r"[^a-z ]", " ", str(text).lower()).split())
    if _h.sha256(f"{_SALT}|scroll|{t}".encode()).hexdigest() == _SCROLL:
        print("THE SCROLL IS COMPLETE! Email it to the game master with its book,")
        print("chapter, and verse, and the code you used to combine the pieces.")
        return True
    print(f"The scroll isn't right yet. Are all {_N_PIECES} pieces in it, in order of their keys?")
    return False
def _lines(name):
    path = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), name)
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read(20000)
    except FileNotFoundError:
        print(f"Can't find {name}. It belongs in the same folder as this file.")
        return []
    for curly, plain in (("\u2018", "'"), ("\u2019", "'"), ("\u201c", '"'), ("\u201d", '"')):
        text = text.replace(curly, plain)
    return [ln for ln in text.splitlines() if ln.strip() and not ln.strip().startswith("#")]
def _data(text, where):
    m = _re.match(r"\s*[A-Za-z_]\w*\s*=(?!=)", text)
    if m:
        text = text[m.end():]
    try:
        return _ast.literal_eval(text.strip())
    except (ValueError, SyntaxError, TypeError, MemoryError, RecursionError):
        print(f"{where} isn't plain data (a list or a dictionary). Nothing in it was run.")
        print("Check what you pasted. If it has anything else in it, tell the game master.")
        return None
def read_partner():
    """Your partner's data, read from partner.txt. It is read as DATA: nothing in it runs."""
    lines = _lines("partner.txt")
    if not lines:
        print("partner.txt has no data yet. Paste your partner's line into it and save it.")
        return None
    return _data("\n".join(lines), "partner.txt")
def read_pieces():
    """Every scroll piece in pieces.txt (one per line), as a list. Nothing in it runs."""
    pieces = []
    for i, line in enumerate(_lines("pieces.txt"), 1):
        piece = _data(line, f"Line {i} of pieces.txt")
        if piece is not None:
            pieces.append(piece)
    return pieces


# ======================================================================
# PUZZLE F07: A Good Reward  -  YOUR DATA (half B). Don't change it.
# ======================================================================

rates = {
    'Phoebe': 6,
    'Jonah': 7,
    'Tabitha': 5,
    'Seth': 4,
    'Leah': 6,
    'Amos': 9,
}

# ======================================================================
# THE QUESTION  (answer type: str, a first name)
#   "Two are better than one, because they have a good reward for their toil."
#   At OBU's Service Day, every worker earns reward points for each hour worked.
#
#   shifts lists every shift (some workers worked several). rates gives each
#   worker's points per hour.
#
#   Use a dictionary to add up each worker's TOTAL hours. A worker's reward is
#   their total hours times their rate. Which worker earned the BIGGEST reward?
#
# Write code that COMPUTES the answer, then check it with:
#     unlock(your_answer)
# ======================================================================

# YOUR PARTNER'S DATA: paste the line from their email into partner.txt
# (it's in this folder) and save it. Never paste it into this .py file.
# read_partner() reads it as DATA only, so nothing in it can run.
shifts = read_partner()


# Your code goes here:
total_hours = {}

for name, hours in shifts:
    if name in total_hours:
        total_hours[name] = total_hours[name] + hours
    else:
        total_hours[name] = hours

biggest_name = ""
biggest_reward = 0

for name in total_hours:
    reward = total_hours[name] * rates[name]
    if reward > biggest_reward:
        biggest_reward = reward
        biggest_name = name 

unlock(biggest_name)

# ======================================================================
# THE SCROLL - paste every pair's piece into pieces.txt, one per line.
# read_pieces() gives you them as a list. Combine them in a loop into ONE
# dictionary, and join the words in order of their keys.
# Check it with:  check_scroll(text)
# ======================================================================

pieces = read_pieces()

