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
    try:
        with open(path_a, "r", encoding="utf-8") as f:
            a_reader = json.load(f)
    except FileNotFoundError:
        return f"Error: File '{path_a}' not found."

    try:
        with open(path_b, "r", encoding="utf-8") as f:
            b_reader = json.load(f)
    except FileNotFoundError:
        return f"Error: File '{path_b}' not found."

    cleaned_a = {name.strip().title() for name in a_reader if name.strip() != ""}
    cleaned_b = {name.strip().title() for name in b_reader if name.strip() != ""}

    result = {
        "both": sorted(cleaned_a & cleaned_b),
        "only_a": sorted(cleaned_a - cleaned_b),
        "only_b": sorted(cleaned_b - cleaned_a),
        "all": sorted(cleaned_a | cleaned_b),
    }

    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)

    return (
        f"In Both: {len(result['both'])}\n"
        f"Only in A: {len(result['only_a'])}\n"
        f"Only in B: {len(result['only_b'])}\n"
        f"All Students: {len(result['all'])}"
    )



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


def _prompt_nonempty(prompt, error_message):
    """Re-prompt until the user enters a non-empty value."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print(f"[ERROR] {error_message}")


def _prompt_menu_choice(prompt, minimum, maximum):
    """Validate and return a menu choice between minimum and maximum."""
    while True:
        choice = input(prompt).strip()
        if choice.isdigit() and minimum <= int(choice) <= maximum:
            return choice
        print(f"[ERROR] Invalid input! Please enter a number between {minimum} and {maximum}.")


def _print_result_or_error(result, label=None):
    """Print a pure-function result, prefixed with [ERROR] if it is an error."""
    if result.startswith("Error:"):
        print(f"[ERROR] {result}")
    else:
        if label:
            print(f"\n[{label}]")
        print(result)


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

        menu_choice = _prompt_menu_choice("Enter choice (1-3): ", 1, 3)

        if menu_choice == "1":
            print("\n--- Text File Inspector ---")
            file_name = _prompt_nonempty("Enter file name: ", "File name cannot be empty.")
            print("\n[Inspection Results]")
            result = inspect_file(file_name)
            if result.startswith("Error:"):
                print(f"[ERROR] {result}")
            else:
                lines = result.split("\n")
                for line in lines:
                    if line.startswith("Lines:"):
                        print(f"- {line.replace(':', ' :', 1)}")
                    elif line.startswith("Words:"):
                        print(f"- {line.replace(':', ' :', 1)}")
                    elif line.startswith("Characters:"):
                        print(f"- {line.replace(':', ' :', 1)}")
                    elif line.startswith("Longest Line:"):
                        print(f"- {line.replace(':', ' :', 1)}")
                    else:
                        print(line)

        elif menu_choice == "2":
            print("\n--- CSV Column Statistics ---")
            file_name = _prompt_nonempty("Enter CSV file name: ", "File name cannot be empty.")

            columns = _get_csv_columns(file_name)
            if columns:
                print(f"Available columns: {', '.join(columns)}")
            else:
                print("Available columns: none")

            column_name = _prompt_nonempty("Enter column name: ", "Column name cannot be empty.")
            result = csv_column_stats(file_name, column_name)
            if result.startswith("Error:"):
                print(f"[ERROR] {result}")
            else:
                print("\n[Statistics]")
                for line in result.split("\n"):
                    label, _, value = line.partition(": ")
                    print(f"- {label:<8}: {value}")

        elif menu_choice == "3":
            return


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

        menu_choice = _prompt_menu_choice("Enter choice (1-3): ", 1, 3)

        if menu_choice == "1":
            print("\n--- Shopping List JSON Editor ---")
            list_file = _prompt_nonempty("Enter list file name: ", "File name cannot be empty.")
            current_list = load_list(list_file)

            if current_list:
                print(f"Current list: {', '.join(current_list)}")
            else:
                print("Current list: (empty)")

            while True:
                item = input("Item to add (blank to finish): ").strip()
                if item == "":
                    break

                cleaned_item = item.strip().lower()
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
            in_file = _prompt_nonempty("Enter input CSV file name: ", "File name cannot be empty.")
            out_file = _prompt_nonempty("Enter output CSV file name: ", "File name cannot be empty.")

            if in_file == out_file:
                print("[ERROR] The output file must be different from the input file.")
                continue

            result = convert_temperature_file(in_file, out_file)
            print("\n[Conversion Summary]")
            if result.startswith("Error:"):
                print(f"[ERROR] {result}")
            else:
                print(result)
                print(f"Saved to {out_file}")

        elif menu_choice == "3":
            return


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

        menu_choice = _prompt_menu_choice("Enter choice (1-3): ", 1, 3)

        if menu_choice == "1":
            print("\n--- Gradebook CSV Report ---")
            grade_file = _prompt_nonempty("Enter gradebook CSV file name: ", "File name cannot be empty.")
            gradebook = load_gradebook(grade_file)
            if not gradebook:
                print(f"[INFO] No students found in {grade_file}.")
                continue
            print(f"Loaded {len(gradebook)} students.")

            report_file = _prompt_nonempty("Enter report file name: ", "File name cannot be empty.")
            if grade_file == report_file:
                print("[ERROR] The output file must be different from the input file.")
                continue

            save_averages(gradebook, report_file)
            print("\n[Student Averages]")
            for name, scores in gradebook.items():
                average = round(sum(scores) / len(scores), 2) if scores else 0.0
                print(f"- {name:<6}: {average}")
            print(f"Saved to {report_file}")

        elif menu_choice == "2":
            print("\n--- Word Frequency CSV Report ---")
            in_file = _prompt_nonempty("Enter text file name: ", "File name cannot be empty.")
            out_file = _prompt_nonempty("Enter report file name: ", "File name cannot be empty.")
            if in_file == out_file:
                print("[ERROR] The output file must be different from the input file.")
                continue

            while True:
                raw_min = input("Enter minimum count to include: ").strip()
                if raw_min.isdigit():
                    min_count = int(raw_min)
                    break
                print("[ERROR] Invalid integer provided. Please enter numeric digits only.")

            result = word_frequency_file(in_file, out_file, min_count)
            print("\n[Report Summary]")
            if result.startswith("Error:"):
                print(f"[ERROR] {result}")
            else:
                print(result)
                print(f"Saved to {out_file}")

        elif menu_choice == "3":
            return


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

        menu_choice = _prompt_menu_choice("Enter choice (1-5): ", 1, 5)

        if menu_choice == "1":
            print("\n--- Inventory JSON Save & Load ---")
            action = input("(s)ave a new inventory or (l)oad an existing one? ").strip().lower()
            inventory_file = _prompt_nonempty("Enter file name: ", "File name cannot be empty.")

            if action == "s":
                inventory = {}
                while True:
                    item = input("Enter item name (blank to finish): ").strip()
                    if item == "":
                        break
                    while True:
                        qty = input(f"Enter quantity for {item}: ").strip()
                        if qty.isdigit():
                            break
                        print("[ERROR] Invalid integer provided. Please enter numeric digits only.")
                    while True:
                        unit_price = input(f"Enter unit price for {item}: ").strip()
                        try:
                            price = float(unit_price)
                            break
                        except ValueError:
                            print("[ERROR] Invalid decimal provided. Please enter a valid number.")
                    inventory[item] = (int(qty), price)
                save_inventory(inventory, inventory_file)
                print(f"\n[Saved]\n{len(inventory)} items written to {inventory_file}")

            elif action == "l":
                loaded = load_inventory(inventory_file)
                if not loaded:
                    print(f"[INFO] No inventory found in {inventory_file}.")
                    continue
                print("\n[Inventory]")
                for name, pair in loaded.items():
                    qty, price = pair
                    print(f"- {name:<10}: {qty} @ ${price:.2f}")

            else:
                print("[ERROR] Please choose 's' for save or 'l' for load.")

        elif menu_choice == "2":
            print("\n--- Student Records CSV to JSON Converter ---")
            in_file = _prompt_nonempty("Enter input CSV file name: ", "File name cannot be empty.")
            out_file = _prompt_nonempty("Enter output JSON file name: ", "File name cannot be empty.")
            if in_file == out_file:
                print("[ERROR] The output file must be different from the input file.")
                continue

            result = records_csv_to_json(in_file, out_file)
            print("\n[Conversion Summary]")
            if result.startswith("Error:"):
                print(f"[ERROR] {result}")
            else:
                print(result)
                print(f"Saved to {out_file}")

        elif menu_choice == "3":
            print("\n--- Planet Data Report ---")
            in_file = _prompt_nonempty("Enter planet CSV file name: ", "File name cannot be empty.")
            out_file = _prompt_nonempty("Enter report file name: ", "File name cannot be empty.")
            if in_file == out_file:
                print("[ERROR] The output file must be different from the input file.")
                continue

            result = planet_report(in_file, out_file)
            print("\n[Report Summary]")
            if result.startswith("Error:"):
                print(f"[ERROR] {result}")
            else:
                print(result)
                print(f"Saved to {out_file}")

        elif menu_choice == "4":
            print("\n--- Roster Comparer with JSON Files ---")
            path_a = _prompt_nonempty("Enter Class A roster file name: ", "File name cannot be empty.")
            path_b = _prompt_nonempty("Enter Class B roster file name: ", "File name cannot be empty.")
            out_file = _prompt_nonempty("Enter output JSON file name: ", "File name cannot be empty.")
            if path_a == out_file or path_b == out_file:
                print("[ERROR] The output file must be different from both input files.")
                continue

            result = compare_roster_files(path_a, path_b, out_file)
            if result.startswith("Error:"):
                print(f"[ERROR] {result}")
            else:
                print("\n[Roster Comparison]")
                print(result)
                print(f"Saved to {out_file}")

        elif menu_choice == "5":
            return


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
        menu_choice = _prompt_menu_choice("Enter menu choice (1-5): ", 1, 5)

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


def main() -> None:
    """Application entry point."""
    main_menu()


if __name__ == "__main__":
    main()
