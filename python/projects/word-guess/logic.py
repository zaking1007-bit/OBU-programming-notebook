"""Word Guess: the rules of the game.

Everything in this file works on strings, lists and dictionaries. Nothing here prints, asks for
input or picks a random word; main.py does that and calls these functions. That is what makes
every function here testable with test_logic.py.

Words are always lowercase, five letters long. main.py lowercases whatever the player types
before it calls these functions.

A score is a list of five colors, one for each letter of the guess, in order. For example,
guessing "crane" when the answer is "trace" gives:

    ["yellow", "green", "green", "gray", "green"]
      c         r        a       n       e

The game statistics are a dict like this one:

    {"played": 7, "wins": 5, "current_streak": 2, "max_streak": 3,
     "guess_counts": [0, 1, 2, 1, 1, 0]}

guess_counts[0] is how many games were won on the 1st guess, guess_counts[1] on the 2nd guess,
and so on up to guess_counts[5] for the 6th guess.
"""
import json
import datetime

START_DATE = datetime.date(2021, 6, 19) # This is the date that Wordle used 
WORD_LENGTH = 5
MAX_GUESSES = 6
GREEN = "green"
YELLOW = "yellow"
GRAY = "gray"


def new_stats():
    """Return the statistics for a player who hasn't played yet (provided)."""
    return {"played": 0, "wins": 0, "current_streak": 0, "max_streak": 0,
            "guess_counts": [0] * MAX_GUESSES}


# ---------------------------------------------------------------------------
# Your functions: replace each TODO with working code
# ---------------------------------------------------------------------------

def load_words(filename):
    """Read a word list file and return its words as a list of lowercase strings.

    The file has one word per line. For each line:
      * remove the spaces and newline around it (strip)
      * skip the line if it's empty
      * lowercase it
    Keep the words in the order they appear in the file.

    Example: a file containing the three lines "Crane", "" and "  slate " gives
        ["crane", "slate"]
    """
    words = []
    with open(filename, "r", encoding="utf-8") as f: #open the file
        for line in f: 
            cleaned = line.strip() # strip the line
            if not cleaned: # shorthand, basically saying that if cleaned is empty, skip
                continue
            words.append(cleaned.lower()) # append cleaned.lower() to words to build the list
    return words
                

def is_valid_guess(guess, words):
    """Return True if guess is allowed, otherwise False.

    A guess is allowed if it is exactly WORD_LENGTH letters long, is made only of letters, and is
    in `words` (a list or set of allowed words).

    Examples (if words contains "crane" and "slate"):
        is_valid_guess("crane", words)   returns True
        is_valid_guess("cran", words)    returns False (too short)
        is_valid_guess("cr4ne", words)   returns False (not all letters)
        is_valid_guess("zzzzz", words)   returns False (not a word)
    """
    # if the length of the guess is the same length as the WORD_LENGTH, and the guess is alphabetic
    # and the guess is in the possible words:
    if len(guess) == WORD_LENGTH and guess.isalpha() and guess in words: 
        return True 
    else: 
        return False


def score_guess(guess, answer):
    """Return the colors for a guess as a list of WORD_LENGTH strings: GREEN, YELLOW or GRAY.

      * GREEN:  the letter is in the answer, in this exact position
      * YELLOW: the letter is in the answer, but in a different position
      * GRAY:   the letter isn't in the answer (or there are no copies of it left; see below)

    Repeated letters: each letter in the answer can only "pay for" one colored letter in the
    guess. If the answer has one "e" and the guess has two, at most one of them is colored, and
    a GREEN match always gets priority over a YELLOW one. So hand out the colors in two passes:
      1. First mark every GREEN, and count how many of each answer letter are left over (not
         used by a green). A dict of letter -> count works well.
      2. Then go through the other positions from left to right. If the letter still has a
         copy left over, it's YELLOW and uses up that copy; otherwise it's GRAY.

    Examples:
        score_guess("crane", "trace") returns ["yellow", "green", "green", "gray", "green"]
        score_guess("geese", "those") returns ["gray", "gray", "gray", "green", "green"]
            (the answer's only "e" is used by the green "e" at the end, and the "s" is green
             too, so the first two "e"s have no copies left)
        score_guess("speed", "abide") returns ["gray", "gray", "yellow", "gray", "yellow"]
            (one "e" in the answer, so only the first "e" in the guess is yellow)
    """
    result = [GRAY] * WORD_LENGTH # makes 5 (WORD_LENGTH) gray squares as the base line. [GRAY] is a list so it is ["gray", "gray" etc.]
    leftover = {} # looking for letters, not positions, like in the loops

    for index in range(WORD_LENGTH): # using range because looping over positions 
        if guess[index] == answer[index]: # if the position of the letter in guess is the same as in answer 
            result[index] = GREEN
        else:
            #It keeps a count of how many times each letter from the answer appears in positions that are not green.
            #leftover.get(answer[index], 0) gets the current count for that letter, or 0 if it hasn’t been seen yet.
            #Then it adds 1, so the dictionary stores how many unmatched copies of that letter are still available to be marked yellow later.
            # this was very hard
            leftover[answer[index]] = leftover.get(answer[index], 0) + 1 

    for index in range(WORD_LENGTH):
        if result[index] == GREEN:
            continue
        letter = guess[index]
        if leftover.get(letter, 0) > 0: # if the letter never appears in the answer, you get 0 rather than a KeyError, and 0 > 0 is False → stays gray.
            result[index] = YELLOW # makes it yellow and not gray 
            leftover[letter] -= 1

    return result


def update_keyboard(keyboard, guess, score):
    """Return a new keyboard dict that includes what this guess revealed.

    keyboard maps each letter guessed so far to the best color it has had, for example
    {"c": "yellow", "r": "green"}. Letters that haven't been guessed aren't in the dict.

    For each letter of the guess, with its color from score:
      * if the letter isn't in the keyboard yet, add it with this color
      * if it is, keep whichever color is better: GREEN beats YELLOW, and YELLOW beats GRAY.
        A letter never gets worse: once it's GREEN, it stays GREEN.

    Return a NEW dict. Don't change the one passed in.

    Example:
        update_keyboard({"e": "green"}, "speed", ["gray", "gray", "yellow", "gray", "yellow"])
        returns {"e": "green", "s": "gray", "p": "gray", "d": "yellow"}
    """
    new_keyboard = {}

    # Looks at the value of the letter, and then stores that value into the new keyboard
    for letter in keyboard: 
        new_keyboard[letter] = keyboard[letter]

    # getting the item at the position
    for index in range(len(guess)):
        letter = guess[index] 
        color = score[index] 

        #f this letter has never been guessed before, there's nothing to compare against, so we just record whatever color it got.
        # If gray is what we had and the new color is yellow or green, that's an improvement. Overwrite it
        if letter not in new_keyboard:
            new_keyboard[letter] = color
        elif new_keyboard[letter] == "gray" and color != "gray":
            new_keyboard[letter] = color
        elif new_keyboard[letter] == "yellow" and color == "green":
            new_keyboard[letter] = color
    
    return new_keyboard


def record_game(stats, won, guesses):
    """Return NEW statistics with one more game added. Don't change the dict passed in.

    won is True or False. guesses is how many guesses the player used, from 1 to MAX_GUESSES
    (after a loss it's always MAX_GUESSES).
      * "played" goes up by 1.
      * If the player won: "wins" goes up by 1, "current_streak" goes up by 1,
        guess_counts[guesses - 1] goes up by 1, and "max_streak" becomes the current streak if
        that's bigger.
      * If the player lost: "current_streak" goes back to 0. Nothing else changes.

    Careful: "guess_counts" is a list inside the dict. Copying the dict with dict(stats) still
    shares that same list, so make a new list for it too.

    Example:
        record_game(new_stats(), True, 3) returns
        {"played": 1, "wins": 1, "current_streak": 1, "max_streak": 1,
         "guess_counts": [0, 0, 1, 0, 0, 0]}
    """
    # getting the information from lines 33-36 

    updated_stats = dict(stats)
    updated_stats["guess_counts"] = list(stats["guess_counts"])

    updated_stats["played"] += 1 # increases the number of games played 

    if won is True:
        updated_stats["wins"] += 1
        updated_stats["current_streak"] += 1
        # [guesses -1] removes one number from the guesses count because the player guessed right on this quess 
        # gets guesses inside of guess_counts
        updated_stats["guess_counts"][guesses - 1] += 1 
        if updated_stats["current_streak"] > updated_stats["max_streak"]:
            updated_stats["max_streak"] = updated_stats["current_streak"]
    else:
        updated_stats["current_streak"] = 0

    return updated_stats


# this was probably the easiest
def win_percentage(stats):
    """Return the percentage of games won, rounded to a whole number (an int).

    Use Python's round(). (It rounds an exact half to the nearest even number, so 12.5 becomes 12
    and 37.5 becomes 38.) If no games have been played, return 0.

    Examples:
        win_percentage({"played": 3, "wins": 2, ...})  returns 67
        win_percentage(new_stats())                    returns 0
    """
    if stats["played"] == 0: # if there are no games played previously, then the win percentage is 0 
        return 0
    else:
        return round(stats["wins"] / stats["played"] * 100) # rounding wins/played

# this was also very easy
def save_stats(filename, stats):
    """Save the statistics dict to a file as JSON. Return nothing.

    Use json.dump. Overwrite the file if it already exists.
    """
    # opening in "w" mode opens the files and writes things on the emptied file. 
    # No other code is needed to empty the file 
    with open(filename, "w", encoding="utf-8") as f: 
        json.dump(stats, f)  # It converts the stats dictionary into JSON text and writes it to the file.



def load_stats(filename):
    """Read statistics saved by save_stats and return them as a dict.

    If the file doesn't exist yet (the first time anyone plays), return new_stats() instead.

    Example: after save_stats("stats.json", stats), load_stats("stats.json") returns a dict
    equal to stats.
    """
    try:
        with open(filename, "r", encoding="utf-8") as f:
            stats = json.load(f) # we load f, not save stats because we are reading the saved stats from the json
            return dict(stats)
    except FileNotFoundError:
        return new_stats()

def word_of_the_day(answers, date):
    """Return the answer word for a given date."""
    offset = (date - START_DATE).days
    return answers[offset % len(answers)]
