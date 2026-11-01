"""Word Guess: the game loop, the board, the keyboard and the statistics screen.

Run it with:
    python3 main.py            (Mac)
    py main.py                 (Windows)
    python3 main.py --plain    (no colors: [A] = green, (A) = yellow, a = gray)

You don't need to change this file to finish the project. Read it to see how the functions you
write in logic.py are used. All the RULES of the game live in logic.py; this file picks the
secret word, asks for guesses, and shows the results.
"""
import os
import random
import sys

import logic

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
ANSWERS_FILE = os.path.join(DATA, "answers.txt")
ALLOWED_FILE = os.path.join(DATA, "allowed.txt")
STATS_FILE = os.path.join(DATA, "stats.json")

KEYBOARD_ROWS = ["qwertyuiop", "asdfghjkl", "zxcvbnm"]

# Terminal color codes: black text on a green / yellow / gray background.
ANSI = {logic.GREEN: "\033[1;30;42m", logic.YELLOW: "\033[1;30;43m", logic.GRAY: "\033[1;37;100m"}
RESET = "\033[0m"


# ---------------------------------------------------------------------------
# Calling logic.py
# ---------------------------------------------------------------------------

def call_logic(missing, func, fallback, *args):
    """Call one of your logic.py functions and return its result.

    If that function, or one it uses, isn't written yet (it raises NotImplementedError), say so
    once, remember its name in the `missing` set, and return `fallback` instead, so the game can
    keep going without that feature.
    """
    try:
        return func(*args)
    except NotImplementedError as err:
        name = str(err) or func.__name__     # each unwritten function raises NotImplementedError("its_name")
        if name not in missing:
            missing.add(name)
            print(f"\n  (Note: {name}() isn't written yet in logic.py, so part of the game is skipped.)")
        return fallback


# ---------------------------------------------------------------------------
# Drawing letters, the board and the keyboard
# ---------------------------------------------------------------------------

def tile(letter, color, plain):
    """Return one letter drawn in its color."""
    if plain:
        if color == logic.GREEN:
            return f"[{letter.upper()}]"
        if color == logic.YELLOW:
            return f"({letter.upper()})"
        if color == logic.GRAY:
            return f" {letter.lower()} "
        return f" {letter.upper()} "
    if color is None:
        return f" {letter.upper()} "
    return f"{ANSI[color]} {letter.upper()} {RESET}"


def show_board(rows, plain):
    """Print every guess so far with its colors, then blank rows for the guesses left."""
    print()
    for guess, score in rows:
        print("    " + " ".join(tile(letter, color, plain) for letter, color in zip(guess, score)))
    for _ in range(logic.MAX_GUESSES - len(rows)):
        print("    " + " ".join([" _ "] * logic.WORD_LENGTH))
    print()


def show_keyboard(keyboard, plain):
    """Print the keyboard, coloring each letter with the best color it has had."""
    for indent, row in zip(["", " ", "  "], KEYBOARD_ROWS):
        print("    " + indent + "".join(tile(letter, keyboard.get(letter), plain) for letter in row))
    print()


def show_stats(stats, missing, plain):
    """Print the statistics screen."""
    percent = call_logic(missing, logic.win_percentage, None, stats)
    print("  Played  Win %  Current streak  Max streak")
    win_text = f"{percent:>5}" if percent is not None else "    ?"
    print(f"  {stats['played']:>6}  {win_text}  {stats['current_streak']:>14}  {stats['max_streak']:>10}")
    print("\n  Guess distribution:")
    counts = stats["guess_counts"]
    biggest = max(counts) if max(counts) > 0 else 1
    for number, count in enumerate(counts, start=1):
        bar = "#" * max(1, round(30 * count / biggest)) if count else ""
        print(f"    {number} | {bar} {count}")
    print()


# ---------------------------------------------------------------------------
# One game
# ---------------------------------------------------------------------------

def play_round(answer, allowed, missing, plain):
    """Play one game. Return the number of guesses used if the player won, 0 if they lost,
    or None if they typed "quit"."""
    rows = []
    keyboard = {}
    while len(rows) < logic.MAX_GUESSES:
        text = input(f"  Guess {len(rows) + 1} of {logic.MAX_GUESSES} (or 'quit'): ").strip().lower()
        if text == "quit":
            return None
        valid = call_logic(missing, logic.is_valid_guess, None, text, allowed)
        if valid is None:
            # Stand-in until is_valid_guess is written: any 5 letters will do.
            valid = len(text) == logic.WORD_LENGTH and text.isalpha()
        if not valid:
            print(f"  '{text}' isn't an allowed guess. Type a real {logic.WORD_LENGTH}-letter word.")
            continue

        score = call_logic(missing, logic.score_guess, None, text, answer)
        if score is None:
            print("  The game can't color your guesses until score_guess() is written.")
            return None
        rows.append((text, score))
        keyboard = call_logic(missing, logic.update_keyboard, keyboard, keyboard, text, score)

        show_board(rows, plain)
        if text == answer:
            print(f"  You got it in {len(rows)}!\n")
            return len(rows)
        show_keyboard(keyboard, plain)

    print(f"  Out of guesses. The word was: {answer.upper()}\n")
    return 0


# ---------------------------------------------------------------------------
# Main program
# ---------------------------------------------------------------------------

def main():
    plain = "--plain" in sys.argv or "NO_COLOR" in os.environ or not sys.stdout.isatty()
    if os.name == "nt":
        os.system("")       # turns on color codes in the older Windows console

    missing = set()
    answers = call_logic(missing, logic.load_words, None, ANSWERS_FILE)
    allowed = call_logic(missing, logic.load_words, None, ALLOWED_FILE)
    if answers is None or allowed is None:
        print("  The game needs load_words() to read its word lists. Write that first!")
        return
    allowed = set(allowed) | set(answers)

    try:
        stats = call_logic(missing, logic.load_stats, None, STATS_FILE)
    except ValueError:      # json.JSONDecodeError is a kind of ValueError
        print("\n  (Note: data/stats.json is damaged, so the statistics start over.")
        print("   Delete that file if this keeps happening.)")
        stats = logic.new_stats()

    print("\n=== Word Guess ===")
    print(f"  Guess the secret {logic.WORD_LENGTH}-letter word in {logic.MAX_GUESSES} tries.")
    if plain:
        print("  After each guess:  [A] right spot   (A) in the word, wrong spot   a  not in the word")
        print("  On the keyboard, plain capitals are letters you haven't tried yet.")
    else:
        print("  After each guess:  " + tile("a", logic.GREEN, False) + " right spot   "
              + tile("b", logic.YELLOW, False) + " in the word, wrong spot   "
              + tile("c", logic.GRAY, False) + " not in the word")
    show_board([], plain)

    try:
        while True:
            answer = random.choice(answers)
            result = play_round(answer, allowed, missing, plain)
            if result is None:
                break
            if stats is not None:
                won = result > 0
                guesses = result if won else logic.MAX_GUESSES     # a loss used every guess
                updated = call_logic(missing, logic.record_game, None, stats, won, guesses)
                if updated is not None:
                    stats = updated
                    call_logic(missing, logic.save_stats, None, STATS_FILE, stats)
                    show_stats(stats, missing, plain)
            again = input("  Play again? (y/n) [y]: ").strip().lower()
            if again.startswith("n"):
                break
            show_board([], plain)
    except EOFError:            # Ctrl-D (Mac) or Ctrl-Z, Enter (Windows)
        print()
    print("  Thanks for playing!")


if __name__ == "__main__":
    main()
