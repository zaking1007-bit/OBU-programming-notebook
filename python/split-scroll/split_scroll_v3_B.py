"""SPLIT SCROLL - an email puzzle for CIS 1703          VERSION 3, HALF B

YOU HAVE:       years, locations_b, visits_b
YOUR PARTNER HAS: boxes, locations_a, visits_a   (version 3, half A)

Every clue needs data from BOTH halves, so you can't solve any of them alone.

HOW TO PLAY
  1. Email your partner your data. Copy it out of this file and paste it into
     the email. Your partner pastes it into their file. (CC the game master.)
  2. Write Python code that COMPUTES each answer. Check it with
     unlock(clue_number, answer). A right answer prints the next clue.
  3. Email each answer to the game master and CC your partner:
         Subject:  ANSWER C1 - your answer
  4. Clue 3 unlocks YOUR half of a scroll. Trade halves with your partner,
     put the scroll back together, and check it with check_scroll(text).

Allowed: lists, tuples, dicts, sets, loops, if, comprehensions, string methods.
Not allowed: the collections module, lambda, classes.

Save this file as split_scroll_v3_B.py and run it with:  python split_scroll_v3_B.py
"""

# ======================================================================
# PUZZLE MACHINERY - don't change this section. Scroll down to the puzzle.
# ======================================================================
import base64 as _b64, hashlib as _h, re as _re
_VER = 3
_HALF = 'B'
_SALT = 'obu-cis1703-split-scroll-fall-2026'
_CHECKS = {1: '48aaa90a5178b7fe49628a1c2f9d83993f90a0bdeefb4f31cb903d184c4c74f7', 2: '36b9a96d3bb6bf272abbe85383bf688c9a52b94995d156c83d0c4782d6f19e18', 3: '84cae97bd3f90f28eeff019c694ced2e42082021ebfa31bb0a751c8069cf2a7f'}
_LOCKED = {1: '9y5JUb90e/kIOmiUjQjKxg3jCfzFiE6Qe7h0mLLiztTV3kxuU1lvsfKJyF3HwObkVNbxzgckhJy0m+T60puSh+V9aOTyH6HUf4FYqagKa8p130rFNRcsG0URFfqdUmXM1iuIU5qK406gzmMIgk96Y2U3Xtc0wuCkvYuthda3iYAF9wqSBRgxY5pikvXufvDT1druaPh6VcAfDh/kUVKRsBIAM815fC+rMykcia56K1OnQo0VQVagXPuCUZYOkTuX+7UYAsgy/fGlmS4n+24JzT3nI7KNgIqhzhHXHqrYsaxcbTyTRurX6zpyfjo2juFAq3fCgGDEYdJVRTWfzp1htfgVGz9ybhJoCCRj9vCkp+7t4BFy5nuVBxa1FMpJVmgjZ8wd4hSM9v6/Vff42AIFZDX3ZrQF2FjyRCUCgrE9T/rq/0l/05e23Ur4pNIj2H2pVfl8HlRUKSKUa3sLMEbsbSuIF70G2mhX8sK2y3JrBtV98Cy00kJePTEAhh+NhFZpY971YtdULOij9g6JWVKW4fO0pOrS56LvpqQS0CrdIul5noWYHNHOQBtWKXtO94W8iCJ8qWTcGFGbTl5zSbcSFgIPeH0AOKI0A6vv2CbUDKtgTfXoVVIqZAZgZ1eTI7x2r7a9y5QaPy7SZ4F2trV3gFc=', 2: 'sbJTcPIMWqquU5vjyT4Tj8T9IOVSA0EtlwAv1ZLSkmD7r652k7Z7m/xbA+9V5KJcRx1TCBq1MbvBAO+CVBt1wD5zGV8Or4aCSCMStkiO9QQft9+IYtRBhGI4TCueaGn4iZcgZVfRHbFInV7AIJHB4vYguiaoXKxYL7dd1s2ffMZ47gymq5kMFSmEKLk/4oPHTVXqhR8hKojZ9qUZ0MavEweR71wSJNmqtUmIsOsDt9XZJ/wAdcsU+vrQION8pribaVBstjT2C2QT3h+50xSi4RgGQ0fHT6iCdqyCKZTGnikMnF6pbi3DXp60xwKI7LAhToN4Im6ZFKDmCt50ELrK6BzUm8ggVp0sju/LwA1/Tj273y3RqU1dTIDaxVMS4RyWsjFhKA3rtHDpKpgSJhhcv5RYD5bfn0rfigL/5NSnShMMxw4jhN5PIEXDmJroiGj+nxkUkn0UAGIUUahS2fF+5RcP4qAt+s42EyI/+KxWuSdGWeSYgKN/LtuFkFzD4kNIfSzm8HgKOGOL1sm/MpiT3R+9KaerHWOMjy26FlSFy7vIGomgW3uprndUZhh5hslXLPTVnWuipBke3ZPaupm/xm1Z', 3: 'vAbDlzbVqmd2VGoCS8jevmLFJAKOHlqfe+1cfGBC4+QxymD/oBmUm31BydEFW3YpdEol3VoxzMRgaGF2jG8pt4IvWl9RrbBGqDEk690YcutH4kcTfXVReEc5f1+djtsjxYXFKri0d4xgzwcAGtyht0AYwo9/XsyHeZS8Qs5TKoBPABa9172R1mskHr/Td0BoG+/3sMVbPW2er3t/05+hVhDo+evu89WrfGO9aWN44AST6Yy5z3WnfhzYeAVAM7d45VtQKt3fSjCDUwFiiLpc6UX1RKTM5QieOzau3gj06q7pFCkB9/me7NcjNbyKIY96WwBj3IMqdCuDRC/XaYE7TxNCC5bvErUXBlel/jO2m0VhcBjoyusqRbNBp72Rv16AcwQUiu4fGDWF2TI8tC93UHYP9dIO7yIAt09PZSNnh57V+Sj3xATiIm4PhM258J2hOwmeWsTqcWpErhQcdOXAF31C+lX+Vva66eq51XBlo2I9BD46Lr++wX55sJz8zfszEMBv2O1DI2ts1EkZrjxcijNr/0Y341WiCu8wfh1svG/IPQS5ioM/SxauWhA6Alv5PkMA5BLZLpSqxNEZQF7rE0w/HcFSz+nXmG/cKpBtAoJWVwZj7RFO8pYoIOMdpGuki5xrYabNAtp/ICaEUZSdoH2eD0/OKnTxJ/+n/G69pSy9sVHWkMNtg0sfQqCIlIEOUwtbzRtb/+dwFB5h52x05ZY0EfoxQiqu7IaGu1YTsEBOstokdTWcqTyGcw=='}
_SCROLL = '67bfcbb89fe320e9037fdf539a83945dff74238672c7f93a992a9cb3f397071a'
def _n(a): return " ".join(str(a).lower().split())
def _ks(k, n):
    out, i = b"", 0
    while len(out) < n:
        out += _h.sha256(k + i.to_bytes(4, "big")).digest(); i += 1
    return out[:n]
def unlock(clue, answer):
    """Check your answer to a clue (1-3). If it is right, print what comes next."""
    if clue not in _CHECKS:
        print(f"There is no clue {clue}. Clues are numbered 1-3.")
        return False
    if _h.sha256(f"{_SALT}|v{_VER}|{clue}|check|{_n(answer)}".encode()).hexdigest() != _CHECKS[clue]:
        print(f"Clue {clue}: {answer!r} is not quite right. print() your values and try again.")
        return False
    k = _h.sha256(f"{_SALT}|v{_VER}|{clue}|key|{_HALF}|{_n(answer)}".encode()).digest()
    d = _b64.b64decode(_LOCKED[clue])
    print("=" * 72)
    print(f"Clue {clue} SOLVED! Copy the text below into your file as a comment.")
    print("=" * 72)
    print(bytes(a ^ b for a, b in zip(d, _ks(k, len(d)))).decode())
    print("=" * 72)
    print(f"EMAIL the game master:  Subject: ANSWER C{clue} - {answer}   (CC your partner)")
    return True
def check_scroll(text):
    """Check your pair's rebuilt scroll (a string)."""
    t = " ".join(_re.sub(r"[^a-z ]", " ", str(text).lower()).split())
    if _h.sha256(f"{_SALT}|scroll|{t}".encode()).hexdigest() == _SCROLL:
        print("THE SCROLL IS COMPLETE! Email it, with its book, chapter, and verse, to the game master.")
        return True
    print("The scroll isn't right yet. Are both halves in it, in order of their keys?")
    return False


# ======================================================================
# YOUR DATA (version 3, half B). Don't change it.
# ======================================================================

# Clue 1 data (your half). Your partner has `boxes`.
years = [1966, 1959, 1944, 1971, 1950, 1962]

# Clue 2 data (your half). Your partner has `locations_a`.
locations_b = {'Box 27': 'Room 119', 'Box 19': 'Room 208', 'Box 8': 'Room 115'}

# Clue 3 data (your half). Your partner has `visits_a`.
visits_b = [
    ('Caleb', 'Room 119'),
    ('Hannah', 'Room 103'),
    ('Lydia', 'Room 119'),
    ('Micah', 'Room 208'),
    ('Caleb', 'Room 119'),
    ('Hannah', 'Room 210'),
    ('Lydia', 'Room 119'),
    ('Caleb', 'Room 119'),
    ('Hannah', 'Room 115'),
]

# Paste your partner's data here. It should be ONLY these three lines:
boxes = ['Box 14', 'Box 6', 'Box 27', 'Box 2', 'Box 19', 'Box 33']

locations_a = {
'Box 2': 'Room 103',
'Box 6': 'Room 210',
'Box 14': 'Room 103',
'Box 19': 'Room 115',
'Box 27': 'Room 208',
'Box 33': 'Room 210',
}

visits_a = [
('Nora', 'Room 119'),
('Hannah', 'Room 210'),
('Lydia', 'Room 119'),
('Micah', 'Room 208'),
('Nora', 'Room 119'),
('Hannah', 'Room 103'),
('Lydia', 'Room 119'),
('Hannah', 'Room 210'),
('Nora', 'Room 119'),
('Hannah', 'Room 115'),
('Silas', 'Room 119'),
]
# Anything else (import, open(, os., a function call)? DON'T run it.
# Tell the game master.



# ======================================================================
# CLUE 1 - The Oldest Box
#   Years ago, a scroll in the OBU archive (in Mabee Learning Center) was torn
#   in two. Both halves were packed in the OLDEST box in the archive.
#
#   Half A has `boxes`: the label on each box.
#   Half B has `years`: the year each box was packed, in the SAME order.
#
#   Use zip() to pair each box with its year. Which box is the oldest?
#
# Answer type: str, like 'Box 99'.  Check it with:  unlock(1, your_answer)
# ======================================================================

# Your code for Clue 1 goes here:
oldest_box = ""
oldest_year = 9999

for box, year in zip(boxes, years):
    if year < oldest_year:
        oldest_year = year
        oldest_box = box
print (oldest_box)

unlock(1, oldest_box)

# ======================================================================
# CLUE 2 - paste the unlocked clue text here as a comment
# ======================================================================

#CLUE 2 - The Two Catalogs

#Your Clue 1 box isn't where it used to be. The archive keeps two catalogs
#of where each box is shelved:

#Half A has `locations_a`: the OLD catalog, from 2019.
#Half B has `locations_b`: the NEW catalog, from 2024.

#When a box is in both catalogs, the NEW one is right. Combine them into
#ONE dictionary with update(), so the new entries win. Then look up your
#Clue 1 box. Which room is it in now?

#Answer type: str, like 'Room 999'.  Check it with:  unlock(2, your_answer)

locations_a.update(locations_b)

room = locations_a['Box 27']

unlock(2, room)

# ======================================================================
# CLUE 3 - paste the unlocked clue text here as a comment
# ======================================================================

#CLUE 3 - The Visitor Log

#Someone has been visiting that room a lot. Student workers logged every
#visit to the archive as a (name, room) tuple:

#Half A has `visits_a`: Monday to Wednesday.
#Half B has `visits_b`: Thursday and Friday.

#Join the two lists into one. Then use a dictionary to count the visits to
#your Clue 2 room ONLY. Who visited that room the MOST times all week?

#Answer type: str, a first name.  Check it with:  unlock(3, your_answer)

joined = visits_a + visits_b

room = 'Room 119'
counts = {}

for name, visit_room in joined:
    if visit_room == room:
        if name not in counts:
            counts[name] = 0
        counts[name] += 1

print(counts)

most_visits = 0
answer = None

for name in counts:
    if counts[name] > most_visits:
        most_visits = counts[name]
        answer = name

print(answer)



# ======================================================================
# THE SCROLL - paste both halves here, combine them, and check_scroll()
# ======================================================================

