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
    print("\n--- Number List Statistics ---")

    text = input("Enter whole numbers separated by commas: ")
    numbers = []
    
    for piece in text.split(","):
        cleaned_piece = piece.strip()
        if not cleaned_piece:
            continue
        try:
            numbers.append(int(cleaned_piece))
        except ValueError:
            print (f"[ERROR] '{cleaned_piece}' is not a valid number. Please try again.")
            return

    print("\n[Statistics]")
    print (list_stats(numbers))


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

    for number, chunk in enumerate(chunks, start=1): # enumerate adds a counter to the list or key. list in this example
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
    text = text.lower()
    words = text.replace(".","").replace(",","").replace("!","").replace("?","").split()

    counts = {}

    for word in words:
        counts[word] = counts.get(word, 0) + 1

    return {word: count for word, count in counts.items() if count >= min_count}


def word_frequency_counter():
    print("\n--- Word Frequency Counter ---")

    text = input("Enter a sentence or paragraph: ")

    try:
        min_count = int(input("Enter minimum count to display: "))
    except ValueError:
        print ("Error: Invalid count. Please type an integer")
        return

    result = word_frequencies(text,min_count)

    print("\n[Word Frequencies]")

    for word, count in result.items():
        print (f"- {word} : {count}")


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
    cleaned_a = {name.strip().title() for name in roster_a if name.strip() != ""}
    cleaned_b = {name.strip().title() for name in roster_b if name.strip() != ""}

    intersection = cleaned_a & cleaned_b # overlap between A and B
    only_a = cleaned_a - cleaned_b # in A after removing anyone also in B
    only_b = cleaned_b - cleaned_a # in B after removing anyone also in A
    union = cleaned_a | cleaned_b # everyone from A or B, duplicates counted once

    return {"both": sorted(intersection), "only_a": sorted(only_a), "only_b": sorted(only_b), "all": sorted(union),}

def class_roster_comparer():
    print("\n--- Class Roster Comparer ---")

    roster_a = input("Enter Class A names separated by commas: ")
    roster_b = input("Enter Class B names separated by commas: ")

    pieces_a = roster_a.split(",")
    pieces_b = roster_b.split(",")

    result = compare_rosters(pieces_a, pieces_b)

    print("\n[Roster Comparison]")
    print(f"- In both classes : {', '.join(sorted(result['both']))}")
    print(f"- Only in Class A : {', '.join(sorted(result['only_a']))}")
    print(f"- Only in Class B : {', '.join(sorted(result['only_b']))}")
    print(f"- All Students    : {', '.join(sorted(result['all']))}")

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

    if scores == []:
        return 0.0
    elif scores != []:
        return round(sum(scores) / len(scores), 2)
        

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
    
    if gradebook == {}:
        return {}
    
    return {name: average(scores) for name, scores in gradebook.items()}


def gradebook_averages():
    print("\n--- Gradebook Averages ---")

    gradebook = {}

    while True:
        name = input("Enter student name (blank to finish): ").strip()

        if name == "":
            break

        raw = input(f"Enter {name}'s scores separated by commas: ")

        scores = []                    
        
        for piece in raw.split(","):
            cleaned = piece.strip()
            if cleaned == "":
                continue
            scores.append(float(cleaned))  

        gradebook[name] = scores

    results = student_averages(gradebook)

    print("\n[Student Averages]")
    for student, avg in results.items():
        print(f"- {student.title()} : {avg}")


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

    shopping_list = [name for name, (qty, price) in inventory.items() if qty < threshold]
    sorted_shopping_list = sorted(shopping_list)

    return sorted_shopping_list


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
    value = [qty * price for item, (qty, price) in inventory.items()]

    added_value = sum(value)

    return round(float(added_value),2)


def inventory_restock_report():
    print("\n--- Inventory Restock Report ---")

    inventory = {}

    while True:
        item_name = input("Enter item name (blank to finish): ").strip()

        if item_name == "":
            restock_threshold = int(input("Enter restock threshold: "))
            break

        qty = int(input("Quantity on hand: "))
        price = float(input("Unit price: "))

        inventory[item_name] = (qty, price)

    restock_items = ", ".join(restock_list(inventory, restock_threshold))

    print("[Inventory Report]")
    print(f"- Total Inventory Value      : ${inventory_value(inventory):.2f}")
    print(f"- Items to Restock (qty < {restock_threshold}): {restock_items}")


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

    if matrix == []:
        return []

    if matrix[0] == []:
        return []

    num_cols = len(matrix[0])

    for row in matrix:
        if len(row) != num_cols:
            return []

    transposed = [[row[col] for row in matrix] for col in range(num_cols)]

    return transposed

def matrix_transposer():
    print("\n--- Matrix Transposer ---")

    rows = []

    row_count_text = input("Enter number of rows: ")

    try:
        row_count = int(row_count_text)
    except ValueError:
        print("[ERROR] Invalid count. Please type an integer.")
        return

    if row_count <= 0:
        print("[ERROR] Number of rows must be at least 1.")
        return

    for row_number in range(1, row_count + 1):
        line = input(f"Enter row {row_number} values separated by commas: ")

        pieces = line.split(",")

        cleaned_row = []

        for piece in pieces:
            stripped_piece = piece.strip()

            if stripped_piece == "":
                continue

            try:
                int_piece = int(stripped_piece)
            except ValueError:
                print("[ERROR] Invalid value. Please type only integers.")
                return

            cleaned_row.append(int_piece)

        if cleaned_row == []:
            print("[ERROR] A row cannot be empty.")
            return

        if len(rows) > 0 and len(cleaned_row) != len(rows[0]):
            print("[ERROR] All rows must have the same number of values.")
            return

        rows.append(cleaned_row)

    transposed = transpose(rows)

    if transposed == []:
        print("[ERROR] Could not transpose the matrix.")
        return

    print(f"\n[Original Matrix ({len(rows)} x {len(rows[0])})]")
    for row in rows:
        print("  ".join(str(value) for value in row))

    print(f"\n[Transposed Matrix ({len(transposed)} x {len(transposed[0])})]")
    for row in transposed:
        print("  ".join(str(value) for value in row))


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
    groups = {}

    for word in words:
        signature = "".join(sorted(word.lower()))

        if signature not in groups:
            groups[signature] = []

        groups[signature].append(word)

    return {sig: group for sig, group in groups.items() if len(group) >= 2}

def anagram_grouper():
    print("\n--- Anagram Grouper ---")

    line = input("Enter words separated by commas: ")

    pieces = line.split(",")

    words = []

    for piece in pieces:
        stripped_piece = piece.strip()

        if stripped_piece == "":
            continue

        words.append(stripped_piece)

    if words == []:
        print("[ERROR] Please enter at least one word.")
        return

    groups = group_anagrams(words)

    if groups == {}:
        print("\nNo anagram groups found.")
        return

    print("\n[Anagram Groups]")
    for signature, group in groups.items():
        print(f"- {signature} : {', '.join(group)}")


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

    while True:
        print("\n----------------------------------------")
        print("   LEVEL 3: Dictionaries & Sets")
        print("----------------------------------------")

        print("1. Word Frequency Counter")
        print("2. Class Roster Comparer")
        print("3. Return to Main Menu")
        print("----------------------------------------")

        menu_choice = input("Enter choice (1-3): ")

        if menu_choice == "1":
            word_frequency_counter()
        elif menu_choice == "2":
            class_roster_comparer()
        elif menu_choice == "3":
            print ("Returning to Main Menu.")
            return 
        else:
            print ("Invalid Input. Please enter a valid input.")
            return


def level_4_menu():
    """Display and drive the Level 4 submenu until the user returns."""
    while True:
        print("\n----------------------------------------")
        print("LEVEL 4: Nested Collections & Comprehensions")
        print("----------------------------------------")

        print("1. Gradebook Averages")
        print("2. Inventory Restock Report")
        print("3. Matrix Transposer")
        print("4. Anagram Grouper")
        print("5. Return to Main Menu")
        print("----------------------------------------")

        menu_choice = input("Enter choice (1-5): ")

        if menu_choice == "1":
            gradebook_averages()
        elif menu_choice == "2":
            inventory_restock_report()
        elif menu_choice == "3":
            matrix_transposer()
        elif menu_choice == "4":
            anagram_grouper()
        elif menu_choice == "5":
            print("Returning to Main Menu")
            return
        else:
            print ("Invalid Input. Please enter a valid input.")
            return

        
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
