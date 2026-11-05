"""CIS 1703 - List Comprehensions Tutorial.

Complete the numbered TODOs in order, following README.md. Each part
gives you a working LOOP version of a task; you write the same task as
a comprehension (and, once, the other way around). Run this file to
compare the two versions side by side:

    python tutorial.py

and run the self-check tests:

    pytest
"""


# ---------------------------------------------------------------------------
# Part 1: Building a new list from an old one
# ---------------------------------------------------------------------------

def squares_loop(n):
    """Return the squares of 1 through n. LOOP VERSION (provided)."""
    result = []
    for i in range(1, n + 1):
        result.append(i * i)
    return result


def squares(n):
    """TODO 1.1: Same task as squares_loop, as a list comprehension.

    Example: squares(4) returns [1, 4, 9, 16].
    """
    # Hint: Pattern: [expression for variable in iterable]
    #       The expression is what squares_loop appends.
    raise NotImplementedError("TODO 1.1")


def shout_loop(words):
    """Return each word in uppercase with "!" added. LOOP VERSION (provided)."""
    result = []
    for word in words:
        result.append(word.upper() + "!")
    return result


def shout(words):
    """TODO 1.2: Same task as shout_loop, as a list comprehension.

    Example: shout(["hi", "go"]) returns ["HI!", "GO!"].
    """
    # Hint: Same pattern as TODO 1.1. What does shout_loop append?
    raise NotImplementedError("TODO 1.2")


# ---------------------------------------------------------------------------
# Part 2: Keeping only some items (filtering)
# ---------------------------------------------------------------------------

def evens_loop(numbers):
    """Return only the even numbers, in their original order. LOOP VERSION (provided)."""
    result = []
    for number in numbers:
        if number % 2 == 0:
            result.append(number)
    return result


def evens(numbers):
    """TODO 2.1: Same task as evens_loop, as a list comprehension with an if.

    Example: evens([3, 8, 5, 12, 0]) returns [8, 12, 0].
    """
    # Hint: Pattern: [expression for variable in iterable if condition]
    #       Here the expression is just the number itself.
    raise NotImplementedError("TODO 2.1")


def long_words_loop(words, min_length):
    """Return the words that have at least min_length letters. LOOP VERSION (provided)."""
    result = []
    for word in words:
        if len(word) >= min_length:
            result.append(word)
    return result


def long_words(words, min_length):
    """TODO 2.2: Same task as long_words_loop, as a list comprehension.

    Example: long_words(["a", "tree", "is", "green"], 4) returns ["tree", "green"].
    """
    # Hint: Same pattern as TODO 2.1, with the condition from long_words_loop.
    raise NotImplementedError("TODO 2.2")


# ---------------------------------------------------------------------------
# Part 3: Transform and filter together (and translating back to a loop)
# ---------------------------------------------------------------------------

def initials_loop(names):
    """Return the uppercase first letter of each name, skipping blank names.

    LOOP VERSION (provided). Names may have spaces around them.
    """
    result = []
    for name in names:
        if name.strip() != "":
            result.append(name.strip()[0].upper())
    return result


def initials(names):
    """TODO 3.1: Same task as initials_loop, as a list comprehension.

    Example: initials(["ada", "  grace", "", "alan"]) returns ["A", "G", "A"].
    """
    # Hint: The expression comes from the append() line; the condition comes from
    #       the if line. Strip BEFORE you take [0].
    raise NotImplementedError("TODO 3.1")


def positive_doubles(numbers):
    """Return double each positive number, skipping zero and negatives.

    COMPREHENSION VERSION (provided). Read it, then write the loop below.
    """
    return [number * 2 for number in numbers if number > 0]


def positive_doubles_loop(numbers):
    """TODO 3.2: Same task as positive_doubles, as a for loop with NO comprehension.

    Example: positive_doubles_loop([4, -1, 0, 2.5]) returns [8, 5.0].
    """
    # Hint: Read the comprehension in positive_doubles from the middle out:
    #       the for part becomes your loop, the if part becomes an if
    #       inside it, and the front expression is what you append.
    raise NotImplementedError("TODO 3.2")


# ---------------------------------------------------------------------------
# Part 4: Choosing a value with if/else
# ---------------------------------------------------------------------------

def pass_fail_loop(scores):
    """Return "pass" for each score of 60 or more and "fail" otherwise. LOOP VERSION (provided)."""
    result = []
    for score in scores:
        if score >= 60:
            result.append("pass")
        else:
            result.append("fail")
    return result


def pass_fail(scores):
    """TODO 4.1: Same task as pass_fail_loop, as a list comprehension.

    Use a conditional expression (value_if_true if condition else
    value_if_false) at the FRONT of the comprehension.

    Example: pass_fail([75, 59, 60]) returns ["pass", "fail", "pass"].
    """
    # Hint: The if/else goes at the FRONT, because it chooses a value for every item:
    #       ["pass" if ... else "fail" for score in scores]
    raise NotImplementedError("TODO 4.1")


def cap_at_100_loop(scores):
    """Return the scores with anything above 100 lowered to 100. LOOP VERSION (provided)."""
    result = []
    for score in scores:
        if score > 100:
            result.append(100)
        else:
            result.append(score)
    return result


def cap_at_100(scores):
    """TODO 4.2: Same task as cap_at_100_loop, as a list comprehension.

    Example: cap_at_100([95, 104, 100, 87]) returns [95, 100, 100, 87].
    """
    # Hint: Same pattern as TODO 4.1. What is the value when the score is too big,
    #       and what is it otherwise?
    raise NotImplementedError("TODO 4.2")


# ---------------------------------------------------------------------------
# Part 5: Advanced comprehensions
# ---------------------------------------------------------------------------

def all_pairs_loop(colors, sizes):
    """Return every (color, size) tuple, colors in the outer loop. LOOP VERSION (provided)."""
    result = []
    for color in colors:
        for size in sizes:
            result.append((color, size))
    return result


def all_pairs(colors, sizes):
    """TODO 5.1: Same task as all_pairs_loop, as ONE comprehension with two for clauses.

    Example: all_pairs(["red", "blue"], ["S", "M"]) returns
    [("red", "S"), ("red", "M"), ("blue", "S"), ("blue", "M")].
    """
    # Hint: Write the two for clauses in the SAME order as the loops in all_pairs_loop:
    #       [(color, size) for color in ... for size in ...]
    raise NotImplementedError("TODO 5.1")


def flatten_loop(rows):
    """Return all the items of a list of lists in one flat list. LOOP VERSION (provided)."""
    result = []
    for row in rows:
        for item in row:
            result.append(item)
    return result


def flatten(rows):
    """TODO 5.2: Same task as flatten_loop, as one comprehension.

    Example: flatten([[1, 2], [3], [], [4, 5]]) returns [1, 2, 3, 4, 5].
    """
    # Hint: Same shape as TODO 5.1: outer loop first, inner loop second.
    #       The inner loop may use the outer loop's variable.
    raise NotImplementedError("TODO 5.2")


def times_table_loop(n):
    """Return an n x n multiplication table as a list of rows. LOOP VERSION (provided)."""
    table = []
    for row in range(1, n + 1):
        new_row = []
        for col in range(1, n + 1):
            new_row.append(row * col)
        table.append(new_row)
    return table


def times_table(n):
    """TODO 5.3: Same task as times_table_loop, as a NESTED comprehension
    (a comprehension inside a comprehension).

    Example: times_table(3) returns [[1, 2, 3], [2, 4, 6], [3, 6, 9]].
    """
    # Hint: Build ONE row first: [row * col for col in range(1, n + 1)].
    #       Then put that whole comprehension in front of 'for row in ...'.
    raise NotImplementedError("TODO 5.3")


def word_lengths_loop(words):
    """Return a dictionary mapping each word to its length. LOOP VERSION (provided)."""
    result = {}
    for word in words:
        result[word] = len(word)
    return result


def word_lengths(words):
    """TODO 5.4: Same task as word_lengths_loop, as a DICTIONARY comprehension.

    Example: word_lengths(["owl", "eagle"]) returns {"owl": 3, "eagle": 5}.
    """
    # Hint: Dictionary comprehensions use braces and key: value
    #       {key_expression: value_expression for variable in iterable}
    raise NotImplementedError("TODO 5.4")


def first_letters_loop(words):
    """Return the set of lowercase first letters of the non-empty words. LOOP VERSION (provided)."""
    result = set()
    for word in words:
        if word != "":
            result.add(word[0].lower())
    return result


def first_letters(words):
    """TODO 5.5: Same task as first_letters_loop, as a SET comprehension.

    Example: first_letters(["Apple", "avocado", "Banana", ""]) returns {"a", "b"}.
    """
    # Hint: Set comprehensions use braces with no colon:
    #       {expression for variable in iterable if condition}
    raise NotImplementedError("TODO 5.5")


def numbered_loop(items):
    """Return each item as "<number>. <item>", counting from 1. LOOP VERSION (provided)."""
    result = []
    for number, item in enumerate(items, start=1):
        result.append(f"{number}. {item}")
    return result


def numbered(items):
    """TODO 5.6: Same task as numbered_loop, as a list comprehension over enumerate().

    Example: numbered(["wake up", "code"]) returns ["1. wake up", "2. code"].
    """
    # Hint: enumerate(items, start=1) gives (number, item) pairs. Unpack both in
    #       the for clause, exactly as numbered_loop does.
    raise NotImplementedError("TODO 5.6")


# ---------------------------------------------------------------------------
# Demo: compare each loop version with its comprehension (no need to edit)
# ---------------------------------------------------------------------------

def compare(label, loop_func, comp_func, *args):
    """Call both versions with args and print the results side by side."""
    results = []
    for func in (loop_func, comp_func):
        try:
            results.append(repr(func(*args)))
        except NotImplementedError as error:
            results.append(f"({error} not finished yet)")
        except Exception as error:
            results.append(f"raised {type(error).__name__}: {error}")
    print(f"{label}")
    print(f"    loop:          {results[0]}")
    print(f"    comprehension: {results[1]}")
    if any("not finished yet" in result for result in results):
        return
    if results[0] == results[1]:
        print("    same result")
    else:
        print("    DIFFERENT: the two versions disagree")


def main():
    print("=== Part 1: Building a new list ===")
    compare("squares", squares_loop, squares, 5)
    compare("shout", shout_loop, shout, ["hi", "go", "team"])

    print("\n=== Part 2: Filtering ===")
    compare("evens", evens_loop, evens, [3, 8, 5, 12, 0])
    compare("long_words", long_words_loop, long_words, ["a", "tree", "is", "green"], 4)

    print("\n=== Part 3: Transform and filter ===")
    compare("initials", initials_loop, initials, ["ada", "  grace", "", "alan"])
    compare("positive_doubles", positive_doubles_loop, positive_doubles, [4, -1, 0, 2.5])

    print("\n=== Part 4: Choosing with if/else ===")
    compare("pass_fail", pass_fail_loop, pass_fail, [75, 59, 60])
    compare("cap_at_100", cap_at_100_loop, cap_at_100, [95, 104, 100, 87])

    print("\n=== Part 5: Advanced ===")
    compare("all_pairs", all_pairs_loop, all_pairs, ["red", "blue"], ["S", "M"])
    compare("flatten", flatten_loop, flatten, [[1, 2], [3], [], [4, 5]])
    compare("times_table", times_table_loop, times_table, 3)
    compare("word_lengths", word_lengths_loop, word_lengths, ["owl", "eagle"])
    compare("first_letters", first_letters_loop, first_letters, ["Apple", "avocado", "Banana", ""])
    compare("numbered", numbered_loop, numbered, ["wake up", "code", "sleep"])


if __name__ == "__main__":
    main()
