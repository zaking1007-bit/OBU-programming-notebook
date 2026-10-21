"""CIS 1713 - Python Collections Lab.

Pure logic functions (below) must not call input()/print() and must be
fully testable via pytest. They must also never modify (mutate) the lists
or dictionaries passed to them; build and return a new collection instead.
Interactive menu functions handle console I/O and call the pure functions
to do the actual work.

Do not use classes, file I/O, lambda functions, or the `collections`
module in this assignment.
"""
# Collection is a group of items that are referenced by a single name (variable)
# A string is a Collection (Collection of characters)

# iterated - visited each string - "for char in name: "
# "name[0::2]" 
# "name[0:-1]"
# all of these previous examples are just collections

# List - a collection of anything. a list is formed by using "[]"
    # the elements of a list can be anything
    # "for item in mylist: "

    # mutability - changeablility
    # a string is IMMUTEABLE while a list is mutable 

    # a list is also unordered - order does not matter while a string is ordered

# Tuple - an immutable, ordered collection. A tuple is formed using "()"
    # the order of a tuple matters
    # once created, cannot modify 

# Dictionary - A dictionary is formed using "{}" with key value pairs inside of the "{}"
    # easier to read than an index 

# ---------------------------------------------------------------------------
# Level 1: List & Tuple Basics
# ---------------------------------------------------------------------------

def list_stats(numbers):
    """Return a multi-line statistical summary of a list of numbers.

    Args:
        numbers (list[int | float]): The values to summarize.

    Returns:
        str: Multi-line string reporting count, sum, min, max, and the
        average rounded to 2 decimal places, or
        "Error: The list is empty." if the list is empty.

    Example:
        >>> list_stats([4, 8, 15, 16, 23, 42])
        'Count: 6\\nSum: 108\\nMin: 4\\nMax: 42\\nAverage: 18.0'
    """
    if numbers == ([]):
        return "Error: The list is empty."

    count = len(numbers)
    total = sum(numbers)

    smallest = min(numbers)
    largest = max(numbers)
    average = round(total / count, 2)

    return f"Count: {count}\nSum: {total}\nMin: {smallest}\nMax: {largest}\nAverage: {average}"

def number_list_statistics():
    print("--- Number List Statistics ---")
    while True:
        text = input("Enter whole numbers separated by commas: ")
        numbers = []
        invalid_number = None

        for piece in text.split(","):
            cleaned_piece = piece.strip()
            if not cleaned_piece:
                continue
            try:
                numbers.append(int(cleaned_piece))
            except ValueError:
                invalid_number = cleaned_piece
                break

        if invalid_number is None:
            break
        print(f"[ERROR] '{invalid_number}' is not a valid number. Please try again.")

    print()
    print("[Statistics]")
    statistics = list_stats(numbers)
    if statistics == "Error: The list is empty.":
        print(statistics)
        return

    labels = ("Count", "Sum", "Min", "Max", "Average")
    for line, label in zip(statistics.splitlines(), labels):
        value = line.split(": ", 1)[1]
        print(f"- {label:<8}: {value}")


def format_record(record):
    """Unpack a (name, student_id, gpa) tuple into a formatted record.

    Args:
        record (tuple): A tuple in the form (name, student_id, gpa).

    Returns:
        str: Multi-line string with the name, student ID, and GPA shown
        with exactly 2 decimal places, or an error message if the tuple
        does not contain exactly 3 values.

    Example:
        >>> format_record(("Ada Lovelace", 1001, 3.9))
        'Name: Ada Lovelace\\nStudent ID: 1001\\nGPA: 3.90'
    """
    if len(record) != 3:
        return "Error: Record must contain exactly 3 values (name, student_id, gpa)."

    name, student_id, gpa = record

    return f"Name: {name}\nStudent ID: {student_id}\nGPA: {gpa:.2f}"

def student_record_unpacker():
    print("\n--- Student Record Unpacker ---")

    name = input("Enter student name: ")

    try:
        student_id = int(input("Enter student ID: "))
    except ValueError:
        print("[ERROR] Invalid integer provided. Please enter numeric digits only.")
        return

    try:
        gpa = float(input("Enter GPA: "))
    except ValueError:
        print("[ERROR] Invalid GPA provided. Please enter a numeric value.")
        return


    print("\n[Student Record]")
    print(format_record((name, student_id, gpa)))



# ---------------------------------------------------------------------------
# Level 2: List Manipulation & Slicing
# ---------------------------------------------------------------------------

def add_item(items, item):
    """Return a new list with item appended, unless it is already present.

    Args:
        items (list[str]): The current list. Must not be modified.
        item (str): The item to add.

    Returns:
        list[str]: A new list; unchanged copy if item was already present.

    Example:
        >>> add_item(["milk", "eggs"], "bread")
        ['milk', 'eggs', 'bread']
    """
    copied_items = items.copy()

    if item in copied_items:
       return copied_items
    else:
        copied_items.append(item)
        return copied_items


def remove_item(items, item):
    """Return a new list with item removed, if it is present.

    Args:
        items (list[str]): The current list. Must not be modified.
        item (str): The item to remove.

    Returns:
        list[str]: A new list; unchanged copy if item was not found.

    Example:
        >>> remove_item(["milk", "eggs", "bread"], "eggs")
        ['milk', 'bread']
    """
    copied_items = items.copy()
    
    if item not in copied_items:
        return copied_items
    else:
        copied_items.remove(item)
        return copied_items

def shopping_list_editor():
    shopping_list = []

    print("--- Shopping List Editor ---")
    print("Current list: (empty)")

    while True:
        action = input("Action - (a)dd, (r)emove, (d)one: ").strip().lower()

        if action == "d":
            break

        elif action == "a":
            item = input("Item name: ").strip().lower()

            if item in shopping_list:
                print(f"[INFO] '{item}' is already on the list.\n")
            else:
                shopping_list = add_item(shopping_list, item)
                print("\n[Updated List]")
                for number, name in enumerate(shopping_list, start=1):
                    print(f"{number}. {name}")
                print()

        elif action == "r":
            item = input("Item name: ").strip().lower()

            if item not in shopping_list:
                print(f"[INFO] '{item}' is not on the list.\n")
            else:
                shopping_list = remove_item(shopping_list, item)
                print("\n[Updated List]")
                for number, name in enumerate(shopping_list, start=1):
                    print(f"{number}. {name}")
                print()

        else:
            print("[INFO] Please enter 'a', 'r', or 'd'.\n")

    if shopping_list:
        print(f"Final shopping list: {', '.join(shopping_list)}")
    else:
        print("Final shopping list: (empty)")


def rotate_list(items, k):
    """Return a new list rotated right by k positions (left if k < 0).

    Args:
        items (list): The list to rotate. Must not be modified.
        k (int): Positions to rotate; positive is right, negative is left.

    Returns:
        list: A new, rotated list ([] if items is empty).

    Example:
        >>> rotate_list([1, 2, 3, 4, 5], 2)
        [4, 5, 1, 2, 3]
    """

    if items == []:
        return []

    k = k % len(items)

    if k != 0:
        return items[-k:] + items[:-k]
    else:
        return items.copy()


def chunk_list(items, size):
    """Split a list into consecutive chunks of the given size.

    Args:
        items (list): The list to split. Must not be modified.
        size (int): The chunk size.

    Returns:
        list[list]: The chunks, with a shorter final chunk if needed, or
        [] if size is less than or equal to 0.

    Example:
        >>> chunk_list([1, 2, 3, 4, 5, 6, 7], 3)
        [[1, 2, 3], [4, 5, 6], [7]]
    """

    results = []

    if size <= 0:
        return []

    for start in range(0, len(items), size):
        results.append(items[start:start + size])
    return results

def list_rotator_and_chunker():
    print("\n--- List Rotator & Chunker ---")

    raw_items = input("Enter items separated by commas: ")
    cleaned = [item.strip() for item in raw_items.split(",") if item.strip()]

    while True:
        try:
            k = int(input("Enter rotation amount (k): "))
            break
        except ValueError:
            print("[ERROR] Invalid integer provided. Please enter numeric digits only.")

    while True:
        try:
            size = int(input("Enter chunk size: "))
            break
        except ValueError:
            print("[ERROR] Invalid integer provided. Please enter numeric digits only.")

    rotated = rotate_list(cleaned, k)
    chunks = chunk_list(cleaned, size)

    print("\n[Results]")
    print("- Original List :", ", ".join(cleaned))
    print(f"- Rotated by {k:<2} :", ", ".join(rotated))

    for number, chunk in enumerate(chunks, start=1):
        print(f"- Chunk {number:<8}: {', '.join(chunk)}")

# ---------------------------------------------------------------------------
# Level 3: Dictionaries & Sets
# ---------------------------------------------------------------------------

def word_frequencies(text, min_count):
    """Count words in text, keeping only those that appear min_count+ times.

    Lowercase the text, remove the characters . , ! ? and split on
    whitespace. Filter the counts with a dictionary comprehension.

    Args:
        text (str): The text to analyze.
        min_count (int): The minimum count a word needs to be included.

    Returns:
        dict[str, int]: Word -> count, in order of first appearance.

    Example:
        >>> word_frequencies("The cat and the hat. The end!", 2)
        {'the': 3}
    """
    # TODO: implement per PRD Feature 3.1
    raise NotImplementedError("TODO: implement word_frequencies")


def compare_rosters(roster_a, roster_b):
    """Compare two class rosters using set operations.

    Clean names with .strip().title() inside a set comprehension, skipping
    names that are empty after stripping.

    Args:
        roster_a (list[str]): Names in Class A.
        roster_b (list[str]): Names in Class B.

    Returns:
        dict[str, list[str]]: Keys "both", "only_a", "only_b", and "all",
        each mapped to an alphabetically sorted list of names.

    Example:
        >>> compare_rosters(["ana", "Ben", "cara "], ["Ben", "Dev", "ANA"])
        {'both': ['Ana', 'Ben'], 'only_a': ['Cara'], 'only_b': ['Dev'], 'all': ['Ana', 'Ben', 'Cara', 'Dev']}
    """
    # TODO: implement per PRD Feature 3.2
    raise NotImplementedError("TODO: implement compare_rosters")


# ---------------------------------------------------------------------------
# Level 4: Nested Collections & Comprehensions
# ---------------------------------------------------------------------------

def average(scores):
    """Return the average of a list of scores rounded to 2 decimal places.

    Suggested helper for student_averages() (PRD Feature 4.1). You may
    rename it or write your own helper instead.

    Args:
        scores (list[int | float]): The scores to average.

    Returns:
        float: The rounded average, or 0.0 if scores is empty.

    Example:
        >>> average([89, 92, 78])
        86.33
    """
    # TODO: implement per PRD Feature 4.1
    raise NotImplementedError("TODO: implement average")


def student_averages(gradebook):
    """Return each student's average score using a dictionary comprehension.

    Args:
        gradebook (dict[str, list[int | float]]): Student name -> scores.

    Returns:
        dict[str, float]: Student name -> average rounded to 2 decimal
        places (0.0 for an empty score list).

    Example:
        >>> student_averages({"Ana": [89, 92, 78], "Ben": [100, 95], "Cara": []})
        {'Ana': 86.33, 'Ben': 97.5, 'Cara': 0.0}
    """
    # TODO: implement per PRD Feature 4.1
    raise NotImplementedError("TODO: implement student_averages")


def restock_list(inventory, threshold):
    """Return the items whose quantity is below threshold, alphabetically.

    Args:
        inventory (dict[str, tuple[int, float]]): Item name ->
            (quantity, unit_price).
        threshold (int): Items with quantity strictly less than this
            value need restocking.

    Returns:
        list[str]: Sorted item names built with a list comprehension.

    Example:
        >>> restock_list({"pencils": (120, 0.25), "erasers": (3, 0.75)}, 10)
        ['erasers']
    """
    # TODO: implement per PRD Feature 4.2
    raise NotImplementedError("TODO: implement restock_list")


def inventory_value(inventory):
    """Return the total value (quantity * unit_price) of all inventory.

    Args:
        inventory (dict[str, tuple[int, float]]): Item name ->
            (quantity, unit_price).

    Returns:
        float: The total value rounded to 2 decimal places (0.0 if empty).

    Example:
        >>> inventory_value({"markers": (3, 1.99)})
        5.97
    """
    # TODO: implement per PRD Feature 4.2
    raise NotImplementedError("TODO: implement inventory_value")


def transpose(matrix):
    """Return the transpose of a rectangular matrix (a list of rows).

    Args:
        matrix (list[list[int | float]]): The matrix to transpose.

    Returns:
        list[list[int | float]]: The transposed matrix built with a nested
        list comprehension, or [] if the matrix is empty or its rows are
        not all the same length.

    Example:
        >>> transpose([[1, 2, 3], [4, 5, 6]])
        [[1, 4], [2, 5], [3, 6]]
    """
    # TODO: implement per PRD Feature 4.3
    raise NotImplementedError("TODO: implement transpose")


def group_anagrams(words):
    """Group words that are anagrams of each other.

    Each word's signature is "".join(sorted(word.lower())). Only groups
    with two or more words are kept (use a dictionary comprehension).

    Args:
        words (list[str]): The words to group.

    Returns:
        dict[str, list[str]]: Signature -> words sharing it, in their
        original order and capitalization.

    Example:
        >>> group_anagrams(["Tea", "eat", "ate", "tan", "Nat", "bat"])
        {'aet': ['Tea', 'eat', 'ate'], 'ant': ['tan', 'Nat']}
    """
    # TODO: implement per PRD Feature 4.4
    raise NotImplementedError("TODO: implement group_anagrams")


# ---------------------------------------------------------------------------
# Interactive Menu Functions (console I/O; not unit tested directly)
# ---------------------------------------------------------------------------

def level_1_menu():
    """Display and drive the Level 1 submenu until the user returns."""
    while True: 
        print("\n----------------------------------------")
        print("   LEVEL 1: List & Tuple Basics")
        print("----------------------------------------")

        print("1. Number List Statistics")
        print("2. Student Record Unpacker")
        print("3. Return to Main Menu")
        print("----------------------------------------")

        menu_choice = input("Enter choice (1-3): ")

        if menu_choice == "1":
            number_list_statistics()
        elif menu_choice == "2":
            student_record_unpacker()
        elif menu_choice == "3":
            print("Returning to Main Menu.")
            return
        else:
            print("[ERROR] Invalid input! Please enter a number between 1 and 3.")

def level_2_menu():
    """Display and drive the Level 2 submenu until the user returns."""
    while True:
        print("\n----------------------------------------")
        print("   LEVEL 2: List Manipulation & Slicing")
        print("----------------------------------------")

        print("1. Shopping List Editor")
        print("2. List Rotator & Chunker")
        print("3. Return to Main Menu")
        print("----------------------------------------")

        menu_choice = input("Enter choice (1-3): ")

        if menu_choice == "1":
            shopping_list_editor()
        elif menu_choice == "2":
            list_rotator_and_chunker()
        elif menu_choice == "3":
            return
        else:
            print("[ERROR] Invalid input! Please enter a number between 1 and 3.")
    

def level_3_menu():
    """Display and drive the Level 3 submenu until the user returns."""
    # TODO: implement per PRD Section 3 (Submenu 3)
    pass


def level_4_menu():
    """Display and drive the Level 4 submenu until the user returns."""
    # TODO: implement per PRD Section 3 (Submenu 4)
    pass


def main_menu():
    """Display the main menu and drive navigation to each level's submenu."""
    while True: 
        print("\n========================================")
        print("   CIS 1713 - Python Collections Lab")
        print("========================================")

        print("1. List & Tuple Basics (Level 1)")
        print("2. List Manipulation & Slicing (Level 2)")
        print("3. Dictionaries & Sets (Level 3)")
        print("4. Nested Collections & Comprehensions (Level 4)")
        print("5. Exit Application")
        print("========================================")
        menu_choice = input("Enter menu choice (1-5): ")

        if menu_choice == "1":
            level_1_menu()
        elif menu_choice == "2":
            level_2_menu()
        elif menu_choice == "3":
            level_3_menu()
        elif menu_choice == "4":
            level_4_menu()
        elif menu_choice == "5":
            print("Exiting Application. Goodbye!")
            return 
        else:
            print("[ERROR] Invalid input! Please enter a number between 1 and 5.")

def main() -> None:
    """Application entry point."""
    main_menu()


if __name__ == "__main__":
    main()
