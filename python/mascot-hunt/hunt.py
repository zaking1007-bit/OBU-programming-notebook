"""The Missing Mascot - an OBU scavenger hunt in code (Version A)

HOW IT WORKS
  * There are 6 clues. Only Clue 1 is printed below.
  * Solve a clue by writing Python code that uses the data in this file.
  * Check your answer with  unlock(clue_number, answer).  If it is right,
    the NEXT clue is printed. Copy it into this file as a comment.
  * Do not type an answer you found by hand - your CODE should compute it.
    (Your instructor may ask to see your code.)
  * Allowed: lists, tuples, dicts, sets, loops, if-statements, comprehensions.
    Not allowed: the collections module, lambda, classes.

Run this file with:   python hunt.py
"""

from hunt_helper import unlock, finish

# ======================================================================
# CASE DATA - do not change anything in this section
# ======================================================================

buildings = [
    'Raley Chapel',
    'Geiger Center',
    'Mabee Learning Center',
    'Shawnee Hall',
    'Noble Complex',
    'Thurmond Hall',
    'Bailey Business Center',
    'Kerr Residence Center',
]

rooms = [
    ('Shawnee Hall', 110, 'Lecture'),
    ('Thurmond Hall', 104, 'Office'),
    ('Bailey Business Center', 212, 'Storage'),
    ('Thurmond Hall', 215, 'Storage'),
    ('Mabee Learning Center', 215, 'Lecture'),
    ('Thurmond Hall', 301, 'Lecture'),
    ('Noble Complex', 118, 'Storage'),
]

lockers = {
    104: {'owner': 'Prof. Pointer', 'items': ['gold scarf', 'whistle'], 'next': None},
    215: {'owner': 'Coach Loop', 'items': ['clipboard', 'towel'], 'next': 330},
    330: {'owner': 'Dr. Syntax', 'items': ['stapler'], 'next': 412},
    412: {'owner': 'Ms. Tuple', 'items': ['mug', 'gold scarf', 'pen'], 'next': 118},
    118: {'owner': 'Mr. Index', 'items': ['gold scarf'], 'next': None},
}

hoofprints = {
    'Prof. Pointer': 'N E E N W',
    'Coach Loop': 'S S E N',
    'Dr. Syntax': 'E E E W',
    'Ms. Tuple': 'N E N S N E E W N E E',
    'Mr. Index': 'W N N',
}

keypad_log = {
    '34': ['Jordan', 'Riley', 'Casey', 'Jordan', 'Morgan'],
    '43': ['Riley', 'Quinn', 'Taylor'],
    '25': ['Avery', 'Casey', 'Drew'],
}

seen_a = {'Avery', 'Drew', 'Jordan', 'Morgan', 'Quinn'}   # seen at Geiger Center
seen_b = {'Avery', 'Casey', 'Morgan', 'Riley', 'Taylor'}   # seen at Noble Complex

sightings = [
    ('Morgan', 'Mon', 'Geiger Center'),
    ('Avery', 'Mon', 'Geiger Center'),
    ('Morgan', 'Tue', 'Mabee Learning Center'),
    ('Morgan', 'Wed', 'Raley Chapel'),
    ('Avery', 'Wed', 'Geiger Center'),
    ('Avery', 'Wed', 'Geiger Center'),
    ('Morgan', 'Thu', 'Raley Chapel'),
    ('Morgan', 'Thu', 'Geiger Center'),
    ('Morgan', 'Fri', 'Raley Chapel'),
    ('Jordan', 'Fri', 'Geiger Center'),
]


# ======================================================================
# CLUE 1 - Last Seen  (lists: slicing and indexing)
# It's homecoming week on Bison Hill, and Shaz - the OBU Bison mascot costume -
# has vanished from its storage bin! Campus security says Shaz was last seen
# in the building at index 2 of the slice  buildings[3:7].
#
# Use the `buildings` list. Store your answer in a variable, print it, then:
#     unlock(1, your_answer)          # answer is a str (a building name)
# ======================================================================

# Your code for Clue 1 goes here.



# ======================================================================
# CLUE 2 - paste the unlocked clue text here as a comment
# ======================================================================



# ======================================================================
# CLUE 3
# ======================================================================



# ======================================================================
# CLUE 4
# ======================================================================



# ======================================================================
# CLUE 5
# ======================================================================



# ======================================================================
# CLUE 6
# ======================================================================


