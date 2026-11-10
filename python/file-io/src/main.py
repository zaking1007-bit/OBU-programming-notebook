"""CIS 1703 - File Input/Output Lab.

Pure logic functions (below) must not call input()/print() and must be
fully testable via pytest. They may read and write the files whose paths
they are given. Interactive menu functions handle console I/O and call
the pure functions to do the actual work.

Always open files in a `with` statement with encoding="utf-8" (and
newline="" for CSV files). Do not use classes, lambda functions, or the
`os`, `pathlib`, or `collections` modules in this assignment.
"""

import csv
import json


# ---------------------------------------------------------------------------
# Level 1: Reading Text & CSV Files
# ---------------------------------------------------------------------------

def inspect_file(path):
    """Return a multi-line summary of a text file's lines, words, and characters.

    Args:
        path (str): The name of a text file.

    Returns:
        str: Multi-line string reporting the line count, word count,
        character count (including newlines), and the longest line, or
        "Error: File '<path>' not found." if the file does not exist.

    Example:
        >>> inspect_file("data/haiku.txt")
        'Lines: 3\\nWords: 13\\nCharacters: 69\\nLongest Line: Line 2 (26 characters)'
    """
    # implement per PRD Feature 1.1

    try:
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        return f"Error: File '{path}' not found."

    lines = text.splitlines()
    line_count = len(lines)

    word_count = len(text.split())
    char_count = len(text)

    longest_length = 0 # will hold the length (in characters) of the longest line found so far
    longest_position = 0 # will hold which line number that was

    for position, line in enumerate(lines, start=1): # Loops through every line, pairing each with a 1-based line number
        if len(line) > longest_length: # For each line, it checks whether this line is longer than the best one found so far
            longest_length = len(line)
            longest_position = position

    # Handles the edge case where the file was empty or contained only blank lines
    # (every line has length 0), in which case there's no meaningful "longest line" to report — 
    # it just says "none"
    if longest_length == 0:
        longest_description = "none"
    else:
        longest_description = f"Line {longest_position} ({longest_length} characters)"

    return f"Lines: {line_count}\nWords: {word_count}\nCharacters: {char_count}\nLongest Line: {longest_description}"


def csv_column_stats(path, column):
    """Return statistics for one numeric column of a CSV file with a header row.

    Args:
        path (str): The name of a CSV file with a header row.
        column (str): The name of the column to summarize.

    Returns:
        str: Multi-line string reporting the column name, count, sum, min,
        max, and average, or an error message if the file or column does
        not exist, a value is not a number, or the column has no values.

    Example:
        >>> csv_column_stats("data/scores.csv", "score")
        'Column: score\\nCount: 4\\nSum: 359.0\\nMin: 78.0\\nMax: 100.0\\nAverage: 89.75'
    """
    # implement PRD 1.2 

    values = []

    try:
        with open(path, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)

            if reader.fieldnames is None or column not in reader.fieldnames: # fieldnames holds the list of column names that the reader pulled from the first row of the CSV file
                return f"Error: Column '{column}' not found."

            # Iterates over each data row, pairing it with a line number. 
            # start=2 accounts for the header occupying line 1, 
            # so the first actual data row is correctly labeled line 2 
            for line_num, row in enumerate(reader, start=2): 
                raw_value = row.get(column)

                # Skips the row entirely if the value is missing (None) or blank after trimming whitespace ("")
                if raw_value is None or raw_value.strip() == "":
                    continue

                try: #Attempts to convert the remaining (non-empty) string to a float and store it
                    values.append(float(raw_value))
                except (TypeError, ValueError):
                    return f"Error: Line {line_num} has an invalid number: '{raw_value}'."

    except FileNotFoundError:
        return f"Error: File '{path}' not found."

    if not values:
        return f"Error: Column '{column}' has no values."

    total = round(sum(values), 2)
    average = round(sum(values) / len(values), 2)

    return f"Column: {column}\nCount: {len(values)}\nSum: {total}\nMin: {min(values)}\nMax: {max(values)}\nAverage: {average}"
    

# ---------------------------------------------------------------------------
# Level 2: Saving Data with JSON & CSV
# ---------------------------------------------------------------------------

def load_list(path):
    """Load a list of strings from a JSON file.

    Args:
        path (str): The name of a JSON file holding a list of strings.

    Returns:
        list[str]: The saved list, or [] if the file does not exist yet.

    Example:
        >>> load_list("data/shopping.json")
        ['milk', 'eggs']
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save_list(path, items):
    """Save a list of strings to a JSON file, replacing its contents.

    Args:
        path (str): The JSON file to write.
        items (list[str]): The list to save.

    Returns:
        int: The number of items written.

    Example:
        >>> save_list("data/my_list.json", ["milk", "eggs", "bread"])
        3
    """
    with open(path, "w", encoding="utf-8") as f:
        json.dump(items, f, indent=2)
        return len(items)


def add_item_to_file(path, item):
    """Add item to the list saved in a JSON file, unless it is already there.

    Args:
        path (str): The JSON file holding the list (created if missing).
        item (str): The item to add.

    Returns:
        bool: True if the item was added and saved, False if it was
        already on the list.

    Example:
        >>> add_item_to_file("data/my_list.json", "butter")
        True
    """
    current_list = load_list(path)

    if item in current_list:
        return False
    else:
        current_list.append(item)
        save_list(path, current_list)  
        return True


def convert_temperature_file(in_path, out_path):
    """Convert a CSV of Fahrenheit temperatures to a CSV with a Celsius column.

    Args:
        in_path (str): A CSV file with the header city,fahrenheit.
        out_path (str): The CSV file to create.

    Returns:
        str: "Rows Converted: <n>\\nRows Skipped: <m>", or
        "Error: File '<in_path>' not found." if the input does not exist.

    Example:
        >>> convert_temperature_file("data/temps.csv", "data/temps_celsius.csv")
        'Rows Converted: 3\\nRows Skipped: 1'
    """
    converted = 0
    skipped = 0

    try:
        with open(in_path, "r", newline="", encoding="utf-8") as in_file:
            reader = csv.DictReader(in_file)

            with open(out_path, "w", newline="", encoding="utf-8") as out_file:
                writer = csv.writer(out_file)
                writer.writerow(["city", "fahrenheit", "celsius"])

                for row in reader:
                    city = row["city"]
                    raw_fahrenheit = row["fahrenheit"]

                    if raw_fahrenheit is None:
                        skipped += 1
                        continue

                    try:
                        float_value = float(raw_fahrenheit)
                    except ValueError:
                        skipped += 1
                        continue

                    celsius = round((float_value - 32) * 5 / 9, 2)
                    writer.writerow([city, raw_fahrenheit.strip(), celsius])
                    converted += 1
                    
    except FileNotFoundError:
        return f"Error: File '{in_path}' not found."

    return f"Rows Converted: {converted}\nRows Skipped: {skipped}"


# ---------------------------------------------------------------------------
# Level 3: CSV Reports
# ---------------------------------------------------------------------------

def load_gradebook(path):
    """Load a headerless CSV of student names and scores into a dictionary.

    Args:
        path (str): A CSV file in which each row is a name followed by
            zero or more scores.

    Returns:
        dict[str, list[float]]: Each student's name mapped to their scores,
        in file order, or {} if the file does not exist.

    Example:
        >>> load_gradebook("data/grades.csv")["Ben"]
        [100.0, 95.0]
    """
    gradebook = {}
    try: 
        with open(path, "r", newline="", encoding="utf-8") as f:
            reader = csv.reader(f) # this is a reader without headers
            for row in reader:
                if len(row) == 0:
                    continue # skip blank lines
        
                student_name = row[0].strip() # this is the student's name


                # list comprehension 
                # row[1:] selects the score fields.
                # score.strip() != "" skips empty and whitespace-only fields.
                # float(score) converts each retained score.
                scores = [float(score) for score in row[1:] if score.strip() != ""]  
        
                gradebook[student_name] = scores
    except FileNotFoundError:
        return {} 

    return gradebook


def average(scores):
    """Return the average of scores rounded to 2 places, or 0.0 if empty.

    Example:
        >>> average([100.0, 95.0])
        97.5
    """
    if scores == []:
        return 0.0
    else:
        return round(sum(scores) / len(scores), 2)


def save_averages(gradebook, path):
    """Write each student's average score to a CSV file with a header row.

    Args:
        gradebook (dict[str, list[float]]): Student name -> list of scores.
        path (str): The CSV file to create.

    Returns:
        int: The number of student rows written (not counting the header).

    Example:
        >>> save_averages({"Ben": [100.0, 95.0]}, "data/averages.csv")
        1
    """

    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "average"])

        for name, scores in gradebook.items():
            writer.writerow([name, average(scores)])

    return len(gradebook)
        

def word_frequency_file(in_path, out_path, min_count):
    """Count the words in a text file and save the frequent ones as a CSV report.

    Args:
        in_path (str): A plain text file.
        out_path (str): The CSV file to create (header word,count).
        min_count (int): Only words appearing at least this often are written.

    Returns:
        str: "Total Words: <n>\\nUnique Words: <u>\\nRows Written: <r>", or
        "Error: File '<in_path>' not found." if the input does not exist.

    Example:
        >>> word_frequency_file("data/story.txt", "data/story_counts.csv", 2)
        'Total Words: 13\\nUnique Words: 8\\nRows Written: 2'
    """
    try:
        with open(in_path, "r", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        return f"Error: File '{in_path}' not found."

    text = text.lower()
    words = text.replace(".","").replace(",","").replace("!","").replace("?","").split()

    counts = {}

    for word in words:
        counts[word] = counts.get(word, 0) + 1

    frequent_words = {
        word: count
        for word, count in counts.items()
        if count >= min_count
    }

    with open(out_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["word", "count"])
        writer.writerows(frequent_words.items())

    return (
        f"Total Words: {len(words)}\n"
        f"Unique Words: {len(counts)}\n"
        f"Rows Written: {len(frequent_words)}"
    )


# ---------------------------------------------------------------------------
# Level 4: JSON & Format Conversion
# ---------------------------------------------------------------------------

def save_inventory(inventory, path):
    """Save an inventory dictionary of (quantity, unit_price) tuples as JSON.

    Args:
        inventory (dict[str, tuple]): Item name -> (quantity, unit_price).
        path (str): The JSON file to create.

    Returns:
        int: The number of items written.

    Example:
        >>> save_inventory({"markers": (3, 1.99), "tape": (12, 0.5)}, "data/my_inventory.json")
        2
    """
    with open(path, "w", encoding="utf-8") as f:
        json.dump(inventory, f, indent=2)
        return len(inventory)


def load_inventory(path):
    """Load an inventory saved by save_inventory, turning lists back into tuples.

    Args:
        path (str): A JSON file written by save_inventory.

    Returns:
        dict[str, tuple]: Item name -> (quantity, unit_price), or {} if the
        file does not exist.

    Example:
        >>> load_inventory("data/my_inventory.json")
        {'markers': (3, 1.99), 'tape': (12, 0.5)}
    """
    try: 
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return {}

    return {name: tuple(pair) for name, pair in data.items()}


def records_csv_to_json(in_path, out_path):
    """Convert a CSV of student records to a JSON list of dictionaries.

    Args:
        in_path (str): A CSV file with the header name,student_id,gpa.
        out_path (str): The JSON file to create.

    Returns:
        str: "Records Converted: <n>\\nRows Skipped: <m>", or
        "Error: File '<in_path>' not found." if the input does not exist.

    Example:
        >>> records_csv_to_json("data/students.csv", "data/students.json")
        'Records Converted: 3\\nRows Skipped: 2'
    """
    skipped = 0
    records = []

    try:
        with open(in_path, "r", newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            next(reader, None)
            for row in reader:
                if len(row) == 0:
                    continue
                elif len(row) != 3:
                    skipped = skipped + 1
                    continue
                try:
                    name, student_id, gpa = row
                    records.append({"name": name.strip(), "student_id": int(student_id), "gpa": float(gpa)})
                except ValueError:
                    skipped = skipped + 1
                    continue
    except FileNotFoundError:
        return f"Error: File '{in_path}' not found."

    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2)

    return f"Records Converted: {len(records)}\nRows Skipped: {skipped}"

def planet_report(in_path, out_path):
    """Add an orbital period column (Kepler's Third Law) to a CSV of planet distances.

    Args:
        in_path (str): A CSV file with the header planet,distance_au.
        out_path (str): The CSV file to create
            (header planet,distance_au,period_years).

    Returns:
        str: Multi-line summary of planets written and rows skipped, plus
        the fastest and slowest orbits if any planet was written, or
        "Error: File '<in_path>' not found." if the input does not exist.

    Example:
        >>> planet_report("data/planets_bad.csv", "data/planets_bad_report.csv")
        'Planets Written: 2\\nRows Skipped: 2\\nFastest Orbit: Earth (1.0 years)\\nSlowest Orbit: Mars (1.88 years)'
    """
    fieldnames = ["planet", "distance_au", "period_years"]
    written_rows = []
    skipped = 0

    try:
        with open(in_path, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                distance_text = row.get("distance_au")

                if distance_text is None:
                    skipped += 1
                    continue

                try:
                    distance = float(distance_text)
                except ValueError:
                    skipped += 1
                    continue

                if distance <= 0:
                    skipped += 1
                    continue

                period = round(distance ** 1.5, 2)
                written_rows.append({
                    "planet": row.get("planet"),
                    "distance_au": distance_text.strip(),
                    "period_years": period
                })
    except FileNotFoundError:
        return f"Error: File '{in_path}' not found."

    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for r in written_rows:
            writer.writerow(r)

    fastest = None
    slowest = None
    for r in written_rows:
        if fastest is None or r["period_years"] < fastest["period_years"]:
            fastest = r
        if slowest is None or r["period_years"] > slowest["period_years"]:
            slowest = r

    result = f"Planets Written: {len(written_rows)}\nRows Skipped: {skipped}"

    if written_rows and fastest is not None and slowest is not None:
        result += f"\nFastest Orbit: {fastest['planet']} ({fastest['period_years']} years)"
        result += f"\nSlowest Orbit: {slowest['planet']} ({slowest['period_years']} years)"
    return result


def compare_roster_files(path_a, path_b, out_path):
    """Compare two JSON roster files and save the comparison as JSON.

    Args:
        path_a (str): A JSON file holding Class A's list of names.
        path_b (str): A JSON file holding Class B's list of names.
        out_path (str): The JSON file to create, with the keys "both",
            "only_a", "only_b", and "all".

    Returns:
        str: Four-line summary of how many names are in each group, or
        "Error: File '<path>' not found." naming the first missing file.

    Example:
        >>> compare_roster_files("data/roster_a.json", "data/roster_b.json", "data/comparison.json")
        'In Both: 2\\nOnly in A: 1\\nOnly in B: 1\\nAll Students: 4'
    """
    # TODO: implement per PRD Feature 4.4
    raise NotImplementedError("TODO: implement compare_roster_files")


# ---------------------------------------------------------------------------
# Interactive Menu Functions (console I/O; not unit tested directly)
# ---------------------------------------------------------------------------

def _get_csv_columns(path):
    """Return the column names from a CSV file, or an empty list if it is missing."""
    try:
        with open(path, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames is None:
                return []
            return reader.fieldnames
    except FileNotFoundError:
        return []


def level_1_menu():
    """Display and drive the Level 1 submenu until the user returns."""
    while True:
        print("\n----------------------------------------")
        print("   LEVEL 1: Reading Text & CSV Files")
        print("----------------------------------------")
        print("1. Text File Inspector")
        print("2. CSV Column Statistics")
        print("3. Return to Main Menu")
        print("----------------------------------------")

        menu_choice = input("Enter choice (1-3): ").strip()

        if menu_choice == "1":
            print("\n--- Text File Inspector ---")
            file_name = input("Enter file name: ").strip()
            print(inspect_file(file_name))

        elif menu_choice == "2":
            print("\n--- CSV Column Statistics ---")
            file_name = input("Enter CSV file name: ").strip()

            columns = _get_csv_columns(file_name)
            if columns:
                print(f"Available columns: {', '.join(columns)}")
            else:
                print("Available columns: none")

            column_name = input("Enter column name: ").strip()
            print(csv_column_stats(file_name, column_name))

        elif menu_choice == "3":
            return

        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


def level_2_menu():
    """Display and drive the Level 2 submenu until the user returns."""
    while True:
        print("\n----------------------------------------")
        print("   LEVEL 2: Saving Data with JSON & CSV")
        print("----------------------------------------")
        print("1. Shopping List JSON Editor")
        print("2. Temperature CSV Converter")
        print("3. Return to Main Menu")
        print("----------------------------------------")

        menu_choice = input("Enter choice (1-3): ").strip()

        if menu_choice == "1":
            print("\n--- Shopping List JSON Editor ---")
            list_file = input("Enter list file name: ").strip()
            current_list = load_list(list_file)

            if current_list:
                print(f"Current list: {', '.join(current_list)}")
            else:
                print("Current list: (empty)")

            while True:
                item = input("Item to add (blank to finish): ").strip()
                if item == "":
                    break

                cleaned_item = item.lower()
                if add_item_to_file(list_file, cleaned_item):
                    print(f"[SAVED] '{cleaned_item}' added to {list_file}.")
                else:
                    print(f"[INFO] '{cleaned_item}' is already on the list.")

            print("\n[Final List]")
            final_list = load_list(list_file)
            for index, item in enumerate(final_list, start=1):
                print(f"{index}. {item}")

        elif menu_choice == "2":
            print("\n--- Temperature CSV Converter ---")
            in_file = input("Enter input CSV file name: ").strip()
            out_file = input("Enter output CSV file name: ").strip()

            if in_file == out_file:
                print("Error: Input and output file names cannot be the same.")
                continue

            result = convert_temperature_file(in_file, out_file)
            print("\n[Conversion Summary]")
            print(result)
            if "Error:" not in result:
                print(f"Saved to {out_file}")

        elif menu_choice == "3":
            return

        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


def level_3_menu():
    """Display and drive the Level 3 submenu until the user returns."""
    while True:
        print("\n----------------------------------------")
        print("   LEVEL 3: CSV Reports")
        print("----------------------------------------")
        print("1. Gradebook CSV Report")
        print("2. Word Frequency CSV Report")
        print("3. Return to Main Menu")
        print("----------------------------------------")

        menu_choice = input("Enter choice (1-3): ").strip()

        if menu_choice == "3":
            return
        print("This feature is not implemented yet.")


def level_4_menu():
    """Display and drive the Level 4 submenu until the user returns."""
    while True:
        print("\n----------------------------------------")
        print("   LEVEL 4: JSON & Format Conversion")
        print("----------------------------------------")
        print("1. Inventory JSON Save & Load")
        print("2. Student Records CSV to JSON Converter")
        print("3. Planet Data Report")
        print("4. Roster Comparer with JSON Files")
        print("5. Return to Main Menu")
        print("----------------------------------------")

        menu_choice = input("Enter choice (1-5): ").strip()

        if menu_choice == "5":
            return
        print("This feature is not implemented yet.")


def main_menu():
    """Display the main menu and drive navigation to each level's submenu."""
    while True:
        print("\n========================================")
        print("   CIS 1703 - File Input/Output Lab")
        print("========================================")
        print("1. Reading Text & CSV Files (Level 1)")
        print("2. Saving Data with JSON & CSV (Level 2)")
        print("3. CSV Reports (Level 3)")
        print("4. JSON & Format Conversion (Level 4)")
        print("5. Exit Application")
        print("========================================")
        menu_choice = input("Enter menu choice (1-5): ").strip()

        if menu_choice == "5":
            print("Thank you for using the File Input/Output Lab!")
            return
        elif menu_choice == "1":
            level_1_menu()
        elif menu_choice == "2":
            level_2_menu()
        elif menu_choice == "3":
            level_3_menu()
        elif menu_choice == "4":
            level_4_menu()
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")
        
def main() -> None:
    """Application entry point."""
    main_menu()


if __name__ == "__main__":
    main()
