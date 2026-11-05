"""CIS 1703 - The join() Method Tutorial.

Complete the numbered TODOs in order, following README.md. Each part
gives you a working LOOP version of a task; you write the same task
with join() (and, once, the other way around). Run this file to compare
the two versions side by side:

    python tutorial.py

and run the self-check tests:

    pytest
"""


# ---------------------------------------------------------------------------
# Part 1: Why join()? The trailing-separator problem
# ---------------------------------------------------------------------------

def sentence_loop(words):
    """Return the words joined into one string with a space between each pair.

    LOOP VERSION (provided). Notice the extra work needed so that no space
    ends up before the first word or after the last one: a variable that
    remembers whether this is the first word.
    """
    result = ""
    first = True
    for word in words:
        if first:
            result = word
            first = False
        else:
            result = result + " " + word
    return result


def sentence(words):
    """TODO 1.1: Same task as sentence_loop, using join().

    Example: sentence(["Python", "is", "fun"]) returns "Python is fun".
    """
    # Hint: The separator goes in front of the dot: separator.join(list_of_strings).
    raise NotImplementedError("TODO 1.1")


# ---------------------------------------------------------------------------
# Part 2: Any separator you like
# ---------------------------------------------------------------------------

def comma_list_loop(items):
    """Return the items separated by a comma and a space. LOOP VERSION (provided)."""
    result = ""
    for index in range(len(items)):
        if index > 0:
            result += ", "
        result += items[index]
    return result


def comma_list(items):
    """TODO 2.1: Same task as comma_list_loop, using join().

    Example: comma_list(["red", "green", "blue"]) returns "red, green, blue".
    """
    # Hint: Same idea as TODO 1.1, with a different separator string.
    raise NotImplementedError("TODO 2.1")


def spell_out_loop(word):
    """Return the letters of word with a dash between each pair. LOOP VERSION (provided)."""
    result = ""
    for letter in word:
        if result != "":
            result += "-"
        result += letter
    return result


def spell_out(word):
    """TODO 2.2: Same task as spell_out_loop, using join().

    Example: spell_out("cat") returns "c-a-t".
    """
    # Hint: join() works on any sequence of strings, and a string is a sequence of
    #       one-letter strings. What do you get from "-".join("dog")?
    raise NotImplementedError("TODO 2.2")


def glue_loop(pieces):
    """Return the pieces stuck together with nothing between them. LOOP VERSION (provided)."""
    result = ""
    for piece in pieces:
        result += piece
    return result


def glue(pieces):
    """TODO 2.3: Same task as glue_loop, using join().

    Example: glue(["sun", "flower"]) returns "sunflower".
    """
    # Hint: What separator puts NOTHING between the pieces?
    raise NotImplementedError("TODO 2.3")


# ---------------------------------------------------------------------------
# Part 3: Lines of text (and translating join back into a loop)
# ---------------------------------------------------------------------------

def as_lines(items):
    """Return the items on separate lines, with no newline after the last one.

    JOIN VERSION (provided). Read it, then write the loop version below.
    """
    return "\n".join(items)


def as_lines_loop(items):
    """TODO 3.1: Same task as as_lines, using a for loop and NO join().

    Example: as_lines_loop(["eggs", "milk"]) returns "eggs\\nmilk".
    """
    # Hint: Look back at sentence_loop in Part 1: it solves the same
    #       "no separator before the first item" problem. Use "\n" instead of " ".
    raise NotImplementedError("TODO 3.1")


# ---------------------------------------------------------------------------
# Part 4: Joining numbers
# ---------------------------------------------------------------------------

def join_numbers_loop(numbers, separator):
    """Return the numbers as text, with separator between each pair. LOOP VERSION (provided)."""
    result = ""
    for index in range(len(numbers)):
        if index > 0:
            result += separator
        result += str(numbers[index])
    return result


def join_numbers(numbers, separator):
    """TODO 4.1: Same task as join_numbers_loop, using join().

    join() only accepts strings, so first build a list of the numbers
    converted with str(), then join that list.

    Example: join_numbers([3, 14, 15], " + ") returns "3 + 14 + 15".
    """
    # Hint: Step 1: make an empty list and append str(number) for each number.
    #       Step 2: return separator.join(...) of that list.
    raise NotImplementedError("TODO 4.1")


# ---------------------------------------------------------------------------
# Part 5: split() and join() together
# ---------------------------------------------------------------------------

def clean_spaces_loop(text):
    """Return text with leading/trailing whitespace removed and each run of
    whitespace (spaces, tabs, newlines) between words squeezed to one
    space. LOOP VERSION (provided)."""
    result = ""
    previous_was_space = True
    for character in text:
        if character.isspace():
            previous_was_space = True
        else:
            if previous_was_space and result != "":
                result += " "
            result += character
            previous_was_space = False
    return result


def clean_spaces(text):
    """TODO 5.1: Same task as clean_spaces_loop, using split() and join().

    Example: clean_spaces("  too   many    spaces ") returns "too many spaces",
    and clean_spaces("tabs\tand\nnewlines") returns "tabs and newlines".
    """
    # Hint: text.split() with no argument splits on ANY run of whitespace and drops
    #       the empty pieces. Try "  a   b ".split() in the Python shell.
    raise NotImplementedError("TODO 5.1")


def reverse_words_loop(sentence_text):
    """Return the words of sentence_text in reverse order. LOOP VERSION (provided)."""
    result = ""
    for word in sentence_text.split():
        if result == "":
            result = word
        else:
            result = word + " " + result
    return result


def reverse_words(sentence_text):
    """TODO 5.2: Same task as reverse_words_loop, using split(), slicing, and join().

    Example: reverse_words("one two three") returns "three two one".
    """
    # Hint: Split into a list of words, reverse the list with a slice, then join it.
    raise NotImplementedError("TODO 5.2")


def and_list_loop(items):
    """Return the items as an English list: "a", "a and b", "a, b and c".

    LOOP VERSION (provided). No comma before "and".
    """
    result = ""
    for index in range(len(items)):
        if index == 0:
            result = items[index]
        elif index == len(items) - 1:
            result += " and " + items[index]
        else:
            result += ", " + items[index]
    return result


def and_list(items):
    """TODO 5.3: Same task as and_list_loop, using join() and slicing.

    Handle three cases: no items, one item, and two or more items.

    Example: and_list(["ham", "eggs", "toast"]) returns "ham, eggs and toast".
    """
    # Hint: Handle len(items) == 0 and len(items) == 1 first.
    #       Otherwise: join everything except the last item with ", "
    #       (slicing gives you items[:-1]), then add " and " and the last item.
    raise NotImplementedError("TODO 5.3")


# ---------------------------------------------------------------------------
# Demo: compare each loop version with its join() version (no need to edit)
# ---------------------------------------------------------------------------

def compare(label, loop_func, join_func, *args):
    """Call both versions with args and print the results side by side."""
    results = []
    for func in (loop_func, join_func):
        try:
            results.append(repr(func(*args)))
        except NotImplementedError as error:
            results.append(f"({error} not finished yet)")
        except Exception as error:
            results.append(f"raised {type(error).__name__}: {error}")
    print(f"{label}")
    print(f"    loop: {results[0]}")
    print(f"    join: {results[1]}")
    if any("not finished yet" in result for result in results):
        return
    if results[0] == results[1]:
        print("    same result")
    else:
        print("    DIFFERENT: the two versions disagree")


def main():
    print("=== Part 1: Why join()? ===")
    compare("sentence", sentence_loop, sentence, ["Python", "is", "fun"])

    print("\n=== Part 2: Any separator ===")
    compare("comma_list", comma_list_loop, comma_list, ["red", "green", "blue"])
    compare("spell_out", spell_out_loop, spell_out, "cat")
    compare("glue", glue_loop, glue, ["sun", "flower"])

    print("\n=== Part 3: Lines of text ===")
    compare("as_lines", as_lines_loop, as_lines, ["eggs", "milk", "bread"])

    print("\n=== Part 4: Joining numbers ===")
    compare("join_numbers", join_numbers_loop, join_numbers, [3, 14, 15], " + ")

    print("\n=== Part 5: split() and join() together ===")
    compare("clean_spaces", clean_spaces_loop, clean_spaces, "  too   many    spaces ")
    compare("reverse_words", reverse_words_loop, reverse_words, "one two three")
    compare("and_list", and_list_loop, and_list, ["ham", "eggs", "toast"])


if __name__ == "__main__":
    main()
