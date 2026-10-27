# Product Requirements Document (PRD)

## Project Title: File Input/Output & Interactive Menu Application
**Course**: CIS 1703 - Introduction to Programming  
**Target Audience**: First-Year Programming Students  
**Primary Topic**: Python Text Files, CSV Files (`csv` module), and JSON Files (`json` module)  

---

## 1. Executive Summary & Objective

The goal of this assignment is to develop an interactive Command-Line Interface (CLI) application in Python that demonstrates and reinforces student understanding of reading and writing files, the `with` statement, the `csv` and `json` modules, handling missing files and bad data with `try`/`except`, and modular application design.

Students will implement a menu-driven application featuring a main menu and four submenus. Each submenu tests specific file concepts with increasing levels of difficulty. All core logic must be written as testable functions within `src/main.py`.

Every feature in this lab **extends a task you already built** in the Arithmetic, Strings, or Collections lab. Instead of typing data at the keyboard, your program now reads it from a file, and instead of only printing results, it saves them to a file. Level 1 starts with one plain text file; every other feature works with **CSV** or **JSON** files, the two formats you will meet most often in real programs.

This assignment does **not** require classes, and you should not use them. Do not use the `os`, `pathlib`, or `collections` modules, `pandas`, or `lambda` functions. Use only the built-in `open()` function (always inside a `with` statement), the `csv` and `json` modules, and the lists, tuples, dictionaries, and sets you already know.

---

## 2. Project Architecture & Structure

Students must follow the provided repository layout:

```text
file-io/
├── data/                # Sample input files used by the examples below
│   ├── haiku.txt
│   ├── empty.txt
│   ├── blank_lines.txt
│   ├── scores.csv
│   ├── scores_bad.csv
│   ├── empty.csv
│   ├── shopping.json
│   ├── temps.csv
│   ├── grades.csv
│   ├── story.txt
│   ├── inventory.json
│   ├── students.csv
│   ├── planets.csv
│   ├── planets_bad.csv
│   ├── roster_a.json
│   └── roster_b.json
├── src/
│   ├── __init__.py
│   └── main.py          # Primary application code, menu loops, & file functions
├── tests/
│   └── test_001.py      # Automated tests using pytest
├── environment.yml
├── pyproject.toml
├── README.md
└── PRD.md
```

### Key Architectural Guidelines:
1. **Separation of Concerns**: Pure logic functions (e.g., reading a file and summarizing it, converting one file format to another) must be decoupled from interactive console I/O (`input()` / `print()`). Pure functions take file paths and other values as parameters and **return** values (strings, numbers, booleans, lists, or dictionaries). They may read and write the files they are given, but they must never call `input()` or `print()`.
2. **Always Use `with`**: Every file must be opened in a `with open(...) as f:` statement so it is closed automatically, even if an error occurs.
3. **Open Files the Same Way Every Time**:
   - Always pass `encoding="utf-8"`, so your program behaves the same on Windows, macOS, and Linux.
   - When opening a CSV file (for reading **or** writing), also pass `newline=""`, as the `csv` module documentation requires: `open(path, "r", newline="", encoding="utf-8")`.
   - Write JSON files with `json.dump(data, f, indent=2)` so they are easy to read.
4. **Missing Files**: When an input file does not exist, `open()` raises `FileNotFoundError`. Catch it with `try`/`except` and return the error value given in each feature's Detailed Logic. Your program must never crash because of a missing file.
5. **Modular Functions**: All code must reside in `src/main.py`, structured into clear, single-purpose functions.
6. **Testability**: Pure logic functions must be testable via `pytest` without triggering interactive prompts. The automated tests create their own temporary files, so your functions must use the `path` parameters they are given and never a hard-coded file name.

---

## 3. Main Menu & Submenu Navigation Specifications

The application uses a hierarchical CLI menu structure. The user selects options by typing the corresponding number.

### Main Menu Interface
```text
========================================
   CIS 1703 - File Input/Output Lab
========================================
1. Reading Text & CSV Files (Level 1)
2. Saving Data with JSON & CSV (Level 2)
3. CSV Reports (Level 3)
4. JSON & Format Conversion (Level 4)
5. Exit Application
========================================
Enter menu choice (1-5): 
```

### Submenu Layouts

#### Submenu 1: Level 1 Options
```text
----------------------------------------
   LEVEL 1: Reading Text & CSV Files
----------------------------------------
1. Text File Inspector
2. CSV Column Statistics
3. Return to Main Menu
----------------------------------------
Enter choice (1-3): 
```

#### Submenu 2: Level 2 Options
```text
----------------------------------------
   LEVEL 2: Saving Data with JSON & CSV
----------------------------------------
1. Shopping List JSON Editor
2. Temperature CSV Converter
3. Return to Main Menu
----------------------------------------
Enter choice (1-3): 
```

#### Submenu 3: Level 3 Options
```text
----------------------------------------
   LEVEL 3: CSV Reports
----------------------------------------
1. Gradebook CSV Report
2. Word Frequency CSV Report
3. Return to Main Menu
----------------------------------------
Enter choice (1-3): 
```

#### Submenu 4: Level 4 Options
```text
----------------------------------------
   LEVEL 4: JSON & Format Conversion
----------------------------------------
1. Inventory JSON Save & Load
2. Student Records CSV to JSON Converter
3. Planet Data Report
4. Roster Comparer with JSON Files
5. Return to Main Menu
----------------------------------------
Enter choice (1-5): 
```

---

## 4. Detailed Feature Specifications & Example I/O

Each feature lists the sample file(s) it uses from the `data/` folder. In the examples, a file's contents are shown in a text block. In the Pure Function Examples, comment lines starting with `# data/... now contains:` show what an output file holds after the call. Calls that write files are shown in the order they run, so a later call may depend on a file an earlier call wrote.

Real data files contain mistakes, and each feature handles a bad value in its own way. Read each feature's Detailed Logic carefully rather than copying the policy from another feature:

| Feature | What happens when a value in the file is not a valid number |
|---|---|
| 1.2 CSV Column Statistics | Stop and return an error message naming the line |
| 2.2 Temperature CSV Converter, 4.2 Student Records CSV to JSON Converter, 4.3 Planet Data Report | Skip the row, count it, and keep going |
| 3.1 Gradebook CSV Report | You may assume every non-empty score is valid |

---

### Level 1: Reading Text & CSV Files (Easy)

#### Feature 1.1: Text File Inspector
*Extends Strings Lab Feature 1.2 (Basic String Inspector).*

- **Concept**: Opening a file for reading with `with open(path, "r", encoding="utf-8") as f:`, reading the whole file with `f.read()`, splitting it into lines with `.splitlines()`, counting words with `.split()`, `enumerate()`, and catching `FileNotFoundError`.
- **Function Signature**: `inspect_file(path)`
- **Parameters**: `path` (str): the name of a text file
- **Return Value**: `str` containing a multi-line formatted summary, or an error message if the file does not exist:
  - Number of lines
  - Number of words
  - Number of characters (the length of the whole file's text, **including** the newline characters)
  - The longest line: its line number (starting at 1) and its length, not counting the newline
- **Detailed Logic**:
  1. Inside a `try` block, open the file and read all of its text with `text = f.read()`. If `FileNotFoundError` is raised, return `"Error: File '<path>' not found."` (for example, `"Error: File 'data/missing.txt' not found."`).
  2. Compute `lines = text.splitlines()`. The line count is `len(lines)`.
  3. Compute the word count with `len(text.split())` and the character count with `len(text)`.
  4. Loop over the lines with `enumerate(lines, start=1)` to find the longest line. Start with a longest length of `0`, and replace the longest line only when a line is **strictly longer** than the longest so far. That way, if two lines tie, the **first** one is kept.
  5. Format the longest line as `Line <number> (<length> characters)`. If no line has any characters (the file is empty, or every line is blank), use `none` instead.
  6. Return a multi-line formatted string (using f-strings).

**Sample file `data/haiku.txt`:**
```text
An old silent pond
A frog jumps into the pond
Splash! Silence again.
```

`data/empty.txt` is a completely empty file (0 characters), and `data/blank_lines.txt` holds two blank lines (the text `"\n\n"`).

##### Pure Function Examples:
```python
# Call:
inspect_file("data/haiku.txt")
# Returns:
"Lines: 3\nWords: 13\nCharacters: 69\nLongest Line: Line 2 (26 characters)"

# Call:
inspect_file("data/empty.txt")
# Returns:
"Lines: 0\nWords: 0\nCharacters: 0\nLongest Line: none"

# Call:
inspect_file("data/blank_lines.txt")
# Returns:
"Lines: 2\nWords: 0\nCharacters: 2\nLongest Line: none"

# Call:
inspect_file("data/missing.txt")
# Returns:
"Error: File 'data/missing.txt' not found."
```

##### Interactive Console Session Example:
```text
--- Text File Inspector ---
Enter file name: data/haiku.txt

[Inspection Results]
- Lines        : 3
- Words        : 13
- Characters   : 69
- Longest Line : Line 2 (26 characters)
```

---

#### Feature 1.2: CSV Column Statistics
*Extends Collections Lab Feature 1.1 (Number List Statistics).*

- **Concept**: Reading a CSV file with a header row using `csv.DictReader`, looking up values by column name, the `.fieldnames` attribute, converting text to numbers with `float()`, and reporting bad data with `try`/`except ValueError`.

  **Background (for students):** A **CSV** (Comma-Separated Values) file stores a table as plain text. Each line is one **row**, and commas separate the **columns**. The first line is usually a **header row** that names the columns:

  ```text
  name,score,quiz
  Ana,89,10
  Ben,92,
  ```

  Spreadsheet programs like Excel and Google Sheets can open and save CSV files, which makes CSV one of the most common ways to share data. Python's `csv` module does the splitting for you. `csv.DictReader(f)` reads the header row and then gives you each later row as a **dictionary** whose keys are the column names, so `row["score"]` is `"89"` for Ana. Every value comes back as a **string**, so you must convert numbers yourself with `int()` or `float()`. Notice that Ben's quiz value is empty: real data often has gaps, and your program must handle them.

- **Function Signature**: `csv_column_stats(path, column)`
- **Parameters**: `path` (str): the name of a CSV file with a header row; `column` (str): the name of the column to summarize
- **Return Value**: `str` containing a multi-line formatted summary, or an error message:
  - The column name
  - Count of values
  - Sum of values, rounded to 2 decimal places
  - Smallest value
  - Largest value
  - Average, rounded to 2 decimal places
- **Detailed Logic**:
  1. Open the file with `newline=""` and create a `csv.DictReader`. If the file does not exist, return `"Error: File '<path>' not found."`.
  2. If `column` is not in `reader.fieldnames`, return `"Error: Column '<column>' not found."`. If the file is completely empty, there is no header row and `reader.fieldnames` is `None`; check for that first and return the same error (`column in None` would raise `TypeError`).
  3. Loop over the rows with `enumerate(reader, start=2)`. The number is the row's **line number** in the file, because the header is line 1.
  4. Skip a value that is empty after `.strip()` (or `None`, which `DictReader` uses when a row is too short).
  5. Convert every other value with `float()`. If the conversion raises `ValueError`, immediately return `"Error: Line <n> has an invalid number: '<value>'."`.
  6. If no values were collected, return `"Error: Column '<column>' has no values."`.
  7. Otherwise, compute the statistics (the values are all floats, so `Min` and `Max` display as floats such as `78.0`) and return a multi-line formatted string.

**Sample file `data/scores.csv`:**
```text
name,score,quiz
Ana,89,10
Ben,92,
Cara,78,9
Dev,100,8
```

**Sample file `data/scores_bad.csv`:**
```text
name,score
Ana,89
Ben,ninety
```

`data/empty.csv` is a completely empty file (0 characters, so not even a header row).

##### Pure Function Examples:
```python
# Call:
csv_column_stats("data/scores.csv", "score")
# Returns:
"Column: score\nCount: 4\nSum: 359.0\nMin: 78.0\nMax: 100.0\nAverage: 89.75"

# Call:
csv_column_stats("data/scores.csv", "quiz")
# Returns:
"Column: quiz\nCount: 3\nSum: 27.0\nMin: 8.0\nMax: 10.0\nAverage: 9.0"

# Call:
csv_column_stats("data/scores.csv", "grade")
# Returns:
"Error: Column 'grade' not found."

# Call:
csv_column_stats("data/scores_bad.csv", "score")
# Returns:
"Error: Line 3 has an invalid number: 'ninety'."

# Call:
csv_column_stats("data/empty.csv", "score")
# Returns:
"Error: Column 'score' not found."

# Call:
csv_column_stats("data/missing.csv", "score")
# Returns:
"Error: File 'data/missing.csv' not found."
```

##### Interactive Console Session Example:
```text
--- CSV Column Statistics ---
Enter CSV file name: data/scores.csv
Available columns: name, score, quiz
Enter column name: score

[Statistics]
- Column  : score
- Count   : 4
- Sum     : 359.0
- Min     : 78.0
- Max     : 100.0
- Average : 89.75
```

---

### Level 2: Saving Data with JSON & CSV (Intermediate)

#### Feature 2.1: Shopping List JSON Editor
*Extends Collections Lab Feature 2.1 (Shopping List Editor).*

- **Concept**: Opening a file for writing (`"w"` mode), saving a list with `json.dump()`, loading it back with `json.load()`, treating a missing file as an empty list, and reusing your own functions.

  **Background (for students):** **JSON** (JavaScript Object Notation) is a text format for saving structured data. It looks almost exactly like Python lists and dictionaries:

  ```text
  [
    "milk",
    "eggs"
  ]
  ```

  The `json` module translates between Python and JSON for you. `json.dump(data, f, indent=2)` **writes** a Python list or dictionary to an open file, and `json.load(f)` **reads** it back as a Python list or dictionary. Unlike a CSV file, a JSON file can hold nested data, such as a dictionary whose values are lists. Web services, configuration files, and saved games very often use JSON. Opening a file in `"w"` mode creates the file if it does not exist, and **erases** it if it does, so saving always replaces the old contents.

- **Function Signatures**:
  - `load_list(path)`
  - `save_list(path, items)`
  - `add_item_to_file(path, item)`
- **Parameters**:
  - `load_list`: `path` (str): the name of a JSON file holding a list of strings
  - `save_list`: `path` (str), `items` (list of str)
  - `add_item_to_file`: `path` (str), `item` (str)
- **Return Value**:
  - `load_list`: `list` of str: the saved list, or `[]` if the file does not exist yet.
  - `save_list`: `int`: the number of items written.
  - `add_item_to_file`: `bool`: `True` if the item was added and saved, `False` if it was already on the list.
- **Detailed Logic**:
  - **Load**:
    1. Open the file for reading and return `json.load(f)`.
    2. If `FileNotFoundError` is raised, return `[]`. (A list that has never been saved is simply empty.)
  - **Save**:
    1. Open the file in `"w"` mode and write the list with `json.dump(items, f, indent=2)`.
    2. Return `len(items)`.
  - **Add**:
    1. Call `load_list(path)` to get the current list.
    2. If `item` is already in the list, return `False` without changing the file.
    3. Otherwise, append `item`, call `save_list(path, items)`, and return `True`.
  - Comparisons are exact and case-sensitive. The interactive handler is responsible for cleaning input with `.strip().lower()` before calling these functions.

**Sample file `data/shopping.json`:**
```text
[
  "milk",
  "eggs"
]
```

##### Pure Function Examples:
```python
# Call:
load_list("data/shopping.json")
# Returns:
["milk", "eggs"]

# Call:
load_list("data/missing.json")
# Returns:
[]

# Call:
save_list("data/my_list.json", ["milk", "eggs", "bread"])
# Returns:
3

# Call:
add_item_to_file("data/my_list.json", "butter")
# Returns:
True

# Call:
add_item_to_file("data/my_list.json", "milk")
# Returns:
False

# Call:
load_list("data/my_list.json")
# Returns:
["milk", "eggs", "bread", "butter"]

# Call:
add_item_to_file("data/new_list.json", "apples")
# Returns:
True
# data/new_list.json now contains:
# [
#   "apples"
# ]
```

##### Interactive Console Session Example:

If the file does not exist yet, the list starts empty and the first item you add creates the file. This session starts a new list in `data/groceries.json`. (If you enter `data/shopping.json` instead, it shows `Current list: milk, eggs` and saves your additions into that sample file.)

```text
--- Shopping List JSON Editor ---
Enter list file name: data/groceries.json
Current list: (empty)
Item to add (blank to finish): Bread
[SAVED] 'bread' added to data/groceries.json.
Item to add (blank to finish): eggs
[SAVED] 'eggs' added to data/groceries.json.
Item to add (blank to finish):  BREAD 
[INFO] 'bread' is already on the list.
Item to add (blank to finish): 

[Final List]
1. bread
2. eggs
```

---

#### Feature 2.2: Temperature CSV Converter
*Extends Arithmetic Lab Feature 2.2 (Temperature Converter).*

- **Concept**: Reading one CSV file while writing another, `csv.DictReader`, `csv.writer` and `.writerow()`, writing a header row, and skipping bad rows instead of crashing.
- **Function Signature**: `convert_temperature_file(in_path, out_path)`
- **Parameters**: `in_path` (str): a CSV file with the header `city,fahrenheit`; `out_path` (str): the CSV file to create
- **Return Value**: `str` containing a two-line summary of how many rows were converted and how many were skipped, or an error message if the input file does not exist.
- **Detailed Logic**:
  1. Open `in_path` and read its rows with `csv.DictReader`. If the file does not exist, return `"Error: File '<in_path>' not found."` **without** creating the output file.
  2. Open `out_path` in `"w"` mode and create a `csv.writer`. Write the header row `["city", "fahrenheit", "celsius"]`.
  3. For each input row, try to convert `row["fahrenheit"]` with `float()`. If the value is missing (`None`, which `DictReader` uses when a row is too short) or the conversion raises `ValueError`, count the row as skipped and move on.
  4. Otherwise, compute `celsius = round((f - 32) * 5 / 9, 2)` and write the row `[city, fahrenheit, celsius]`, where `fahrenheit` is the original text from the input file with `.strip()` applied (so `32` stays `32`, not `32.0`).
  5. Return `"Rows Converted: <n>\nRows Skipped: <m>"`.

**Sample file `data/temps.csv`:**
```text
city,fahrenheit
Shawnee,98.6
Tulsa,32
Anchorage,-40
Denver,unknown
```

##### Pure Function Examples:
```python
# Call:
convert_temperature_file("data/temps.csv", "data/temps_celsius.csv")
# Returns:
"Rows Converted: 3\nRows Skipped: 1"
# data/temps_celsius.csv now contains:
# city,fahrenheit,celsius
# Shawnee,98.6,37.0
# Tulsa,32,0.0
# Anchorage,-40,-40.0

# Call:
convert_temperature_file("data/missing.csv", "data/out.csv")
# Returns:
"Error: File 'data/missing.csv' not found."
```

##### Interactive Console Session Example:
```text
--- Temperature CSV Converter ---
Enter input CSV file name: data/temps.csv
Enter output CSV file name: data/temps_celsius.csv

[Conversion Summary]
Rows Converted: 3
Rows Skipped: 1
Saved to data/temps_celsius.csv
```

---

### Level 3: CSV Reports (Advanced Intermediate)

#### Feature 3.1: Gradebook CSV Report
*Extends Collections Lab Feature 4.1 (Gradebook Averages).*

- **Concept**: Reading a CSV file **without** a header using `csv.reader`, rows of different lengths, list slicing (`row[1:]`), building a dictionary of lists, a list comprehension, and writing a CSV report with `csv.writer`.
- **Function Signatures**:
  - `load_gradebook(path)`
  - `save_averages(gradebook, path)`
- **Parameters**:
  - `load_gradebook`: `path` (str): a CSV file in which each row is a student name followed by zero or more scores
  - `save_averages`: `gradebook` (dict mapping student name (str) to a list of scores (float)), `path` (str): the CSV file to create
- **Return Value**:
  - `load_gradebook`: `dict` mapping each student name to a list of their scores as floats, in file order, or `{}` if the file does not exist.
  - `save_averages`: `int`: the number of student rows written (not counting the header).
- **Detailed Logic** for `load_gradebook`:
  1. Open the file with `newline=""` and loop over `csv.reader(f)`. If the file does not exist, return `{}`.
  2. Skip blank rows (`len(row) == 0`).
  3. The student's name is `row[0].strip()`. Build the score list with a **list comprehension** over `row[1:]` that converts each value with `float()` and skips values that are empty after `.strip()`. You may assume every non-empty score is a valid number.
  4. Store the list in the dictionary under the student's name and return the dictionary.
- **Detailed Logic** for `save_averages`:
  1. Write a small helper function (for example, `average(scores)`) that returns `0.0` for an empty list, and otherwise returns `round(sum(scores) / len(scores), 2)`.
  2. Open `path` in `"w"` mode with `newline=""` and create a `csv.writer`.
  3. Write the header row `["name", "average"]`, then one row `[name, average(scores)]` for each student, in dictionary order.
  4. Return the number of students written.

**Sample file `data/grades.csv`:**
```text
Ana,89,92,78
Ben,100,95
Cara
Dev,88,91,79,85
```

##### Pure Function Examples:
```python
# Call:
load_gradebook("data/grades.csv")
# Returns:
{"Ana": [89.0, 92.0, 78.0], "Ben": [100.0, 95.0], "Cara": [], "Dev": [88.0, 91.0, 79.0, 85.0]}

# Call:
load_gradebook("data/missing.csv")
# Returns:
{}

# Call:
save_averages({"Ana": [89.0, 92.0, 78.0], "Ben": [100.0, 95.0], "Cara": [], "Dev": [88.0, 91.0, 79.0, 85.0]}, "data/averages.csv")
# Returns:
4
# data/averages.csv now contains:
# name,average
# Ana,86.33
# Ben,97.5
# Cara,0.0
# Dev,85.75

# Call:
save_averages({}, "data/no_students.csv")
# Returns:
0
# data/no_students.csv now contains:
# name,average
```

##### Interactive Console Session Example:
```text
--- Gradebook CSV Report ---
Enter gradebook CSV file name: data/grades.csv
Loaded 4 students.
Enter report file name: data/averages.csv

[Student Averages]
- Ana  : 86.33
- Ben  : 97.5
- Cara : 0.0
- Dev  : 85.75
Saved to data/averages.csv
```

---

#### Feature 3.2: Word Frequency CSV Report
*Extends Collections Lab Feature 3.1 (Word Frequency Counter).*

- **Concept**: Reading a whole text file, cleaning and splitting text, counting with a dictionary and `.get()`, filtering with a **dictionary comprehension**, and saving the counts as a CSV report.
- **Function Signature**: `word_frequency_file(in_path, out_path, min_count)`
- **Parameters**: `in_path` (str): a plain text file; `out_path` (str): the CSV file to create; `min_count` (int)
- **Return Value**: `str` containing a three-line summary, or an error message if the input file does not exist:
  - Total number of words in the file
  - Number of unique words
  - Number of rows written to the report (words appearing at least `min_count` times)
- **Detailed Logic**:
  1. Read the entire file with `f.read()`. If the file does not exist, return `"Error: File '<in_path>' not found."` without creating the output file.
  2. Clean the text exactly as in the Collections lab: convert it to lowercase, then remove the four punctuation characters `.` `,` `!` `?` by replacing each with `""`. Split the cleaned text into words with `.split()`.
  3. Build a `counts` dictionary with a `for` loop: `counts[word] = counts.get(word, 0) + 1`.
  4. Use a **dictionary comprehension** to keep only the entries whose count is `>= min_count`.
  5. Write a CSV file with the header row `["word", "count"]`, then one row per kept word, **in the order each word first appears in the text**.
  6. Return `"Total Words: <n>\nUnique Words: <u>\nRows Written: <r>"`.

**Sample file `data/story.txt`:**
```text
The cat and the hat. The end!
Go, go, GO! Stop. Wait? Go!
```

##### Pure Function Examples:
```python
# Call:
word_frequency_file("data/story.txt", "data/story_counts.csv", 2)
# Returns:
"Total Words: 13\nUnique Words: 8\nRows Written: 2"
# data/story_counts.csv now contains:
# word,count
# the,3
# go,4

# Call:
word_frequency_file("data/story.txt", "data/story_counts.csv", 1)
# Returns:
"Total Words: 13\nUnique Words: 8\nRows Written: 8"
# data/story_counts.csv now contains:
# word,count
# the,3
# cat,1
# and,1
# hat,1
# end,1
# go,4
# stop,1
# wait,1

# Call:
word_frequency_file("data/missing.txt", "data/counts.csv", 1)
# Returns:
"Error: File 'data/missing.txt' not found."
```

##### Interactive Console Session Example:
```text
--- Word Frequency CSV Report ---
Enter text file name: data/story.txt
Enter report file name: data/story_counts.csv
Enter minimum count to include: 2

[Report Summary]
Total Words: 13
Unique Words: 8
Rows Written: 2
Saved to data/story_counts.csv
```

---

### Level 4: JSON & Format Conversion (Challenging)

#### Feature 4.1: Inventory JSON Save & Load
*Extends Collections Lab Feature 4.2 (Inventory Restock Report).*

- **Concept**: Saving a dictionary of tuples with `json.dump()`, loading it with `json.load()`, how Python types change when they pass through JSON, and rebuilding tuples with a **dictionary comprehension**.

  **Background (for students):** JSON has only a few kinds of values: strings, numbers, `true`/`false`, `null`, **arrays** (written with `[ ]`), and **objects** (written with `{ }`). Python's lists become JSON arrays and dictionaries become JSON objects, but JSON has **no tuples**. When you save the inventory

  ```text
  {"pencils": (120, 0.25), "notebooks": (8, 2.5)}
  ```

  `json.dump()` quietly writes each tuple as an array, and `json.load()` gives it back as a **list**: `{"pencils": [120, 0.25], ...}`. Data that goes on a round trip through a file does not always come back with exactly the same types. To get your tuples back, convert each list with `tuple()` after loading.

- **Function Signatures**:
  - `save_inventory(inventory, path)`
  - `load_inventory(path)`
- **Parameters**:
  - `save_inventory`: `inventory` (dict mapping item name (str) to a tuple `(quantity, unit_price)`), `path` (str): the JSON file to create
  - `load_inventory`: `path` (str): a JSON file written by `save_inventory`
- **Return Value**:
  - `save_inventory`: `int`: the number of items written.
  - `load_inventory`: `dict` mapping each item name to a **tuple** `(quantity, unit_price)`, or `{}` if the file does not exist.
- **Detailed Logic** for `save_inventory`:
  1. Open `path` in `"w"` mode and write the dictionary with `json.dump(inventory, f, indent=2)`.
  2. Return `len(inventory)`.
- **Detailed Logic** for `load_inventory`:
  1. Open `path` and load the data with `json.load(f)`. If the file does not exist, return `{}`.
  2. Return a **dictionary comprehension** that turns each loaded list back into a tuple:
     `{name: tuple(pair) for name, pair in data.items()}`

**Sample file `data/inventory.json`:**
```text
{
  "pencils": [
    120,
    0.25
  ],
  "notebooks": [
    8,
    2.5
  ],
  "erasers": [
    3,
    0.75
  ],
  "folders": [
    15,
    1.2
  ]
}
```

##### Pure Function Examples:
```python
# Call:
load_inventory("data/inventory.json")
# Returns:
{"pencils": (120, 0.25), "notebooks": (8, 2.5), "erasers": (3, 0.75), "folders": (15, 1.2)}

# Call:
load_inventory("data/missing.json")
# Returns:
{}

# Call:
save_inventory({"markers": (3, 1.99), "tape": (12, 0.5)}, "data/my_inventory.json")
# Returns:
2

# Call:
load_inventory("data/my_inventory.json")
# Returns:
{"markers": (3, 1.99), "tape": (12, 0.5)}
```

##### Interactive Console Session Examples:

**Save Action:**
```text
--- Inventory JSON Save & Load ---
(s)ave a new inventory or (l)oad an existing one? s
Enter item name (blank to finish): markers
Quantity on hand: 3
Unit price: 1.99
Enter item name (blank to finish): tape
Quantity on hand: 12
Unit price: 0.50
Enter item name (blank to finish): 
Enter file name to save: data/my_inventory.json

[Saved]
2 items written to data/my_inventory.json
```

**Load Action:**
```text
--- Inventory JSON Save & Load ---
(s)ave a new inventory or (l)oad an existing one? l
Enter file name to load: data/inventory.json

[Inventory]
- pencils   : 120 @ $0.25
- notebooks : 8 @ $2.50
- erasers   : 3 @ $0.75
- folders   : 15 @ $1.20
```

---

#### Feature 4.2: Student Records CSV to JSON Converter
*Extends Collections Lab Feature 1.2 (Student Record Unpacker).*

- **Concept**: Converting data from one file format to another, `csv.reader` with `next()` to skip a header row, tuple unpacking, type conversion with `int()` and `float()`, validating rows with `try`/`except ValueError`, and writing a **list of dictionaries** as JSON.

  **Background (for students):** Programs often need to move data between formats. A spreadsheet might export a CSV file, but a web application might expect JSON. Because CSV stores everything as text, the converter must decide each column's type: a student ID becomes an `int` and a GPA becomes a `float`, so the JSON file holds real numbers (`1001`, not `"1001"`). Rows that cannot be converted are **skipped and counted** so the user knows something was wrong with the input.

- **Function Signature**: `records_csv_to_json(in_path, out_path)`
- **Parameters**: `in_path` (str): a CSV file with the header `name,student_id,gpa`; `out_path` (str): the JSON file to create
- **Return Value**: `str` containing a two-line summary of how many records were converted and how many rows were skipped, or an error message if the input file does not exist.
- **Detailed Logic**:
  1. Open `in_path` with `newline=""` and create a `csv.reader`. If the file does not exist, return `"Error: File '<in_path>' not found."` without creating the output file.
  2. Skip the header row with `next(reader, None)`. (The second argument, `None`, is what `next()` returns if there is no row at all, so a completely empty file does not raise an error.) Ignore blank rows (`len(row) == 0`); they are not counted as skipped.
  3. For each remaining row:
     - If the row does not contain exactly 3 values, count it as skipped.
     - Otherwise, unpack it with `name, student_id, gpa = row` and build the dictionary `{"name": name.strip(), "student_id": int(student_id), "gpa": float(gpa)}`. If either conversion raises `ValueError`, count the row as skipped.
  4. Write the list of record dictionaries to `out_path` with `json.dump(records, f, indent=2)`. Write the file even if the list is empty.
  5. Return `"Records Converted: <n>\nRows Skipped: <m>"`.

**Sample file `data/students.csv`:**
```text
name,student_id,gpa
Ada Lovelace,1001,3.9
Grace Hopper,2002,4
Alan Turing,3003
Katherine Johnson,4004,3.85
Linus,abc,3.0
```

##### Pure Function Examples:
```python
# Call:
records_csv_to_json("data/students.csv", "data/students.json")
# Returns:
"Records Converted: 3\nRows Skipped: 2"
# data/students.json now contains:
# [
#   {
#     "name": "Ada Lovelace",
#     "student_id": 1001,
#     "gpa": 3.9
#   },
#   {
#     "name": "Grace Hopper",
#     "student_id": 2002,
#     "gpa": 4.0
#   },
#   {
#     "name": "Katherine Johnson",
#     "student_id": 4004,
#     "gpa": 3.85
#   }
# ]

# Call:
records_csv_to_json("data/missing.csv", "data/students.json")
# Returns:
"Error: File 'data/missing.csv' not found."
```

##### Interactive Console Session Example:
```text
--- Student Records CSV to JSON Converter ---
Enter input CSV file name: data/students.csv
Enter output JSON file name: data/students.json

[Conversion Summary]
Records Converted: 3
Rows Skipped: 2
Saved to data/students.json
```

---

#### Feature 4.3: Planet Data Report
*Extends Arithmetic Lab Feature 4.4 (Kepler's Third Law: Planetary Motion Calculator).*

- **Concept**: Reading and writing CSV files by column name with `csv.DictReader` and `csv.DictWriter`, `.writeheader()`, rational exponents (`** 1.5`), validating data, and tracking a running minimum and maximum.

  **Background (for students):** In the Arithmetic lab you used Kepler's Third Law, `T² = a³`, to compute one planet's **orbital period** `T` (in Earth years) from its average distance from the Sun `a` (in AU): `T = a^(3/2)`, written in Python as `a ** 1.5`. Scientists rarely work with one value at a time. Instead, they keep measurements in a data file and let a program process every row. The file `data/planets.csv` holds the average distances of the eight planets, so a single run of your program can compute every orbital period and save a new table. **`csv.DictWriter`** is the writing partner of `DictReader`: you give it the list of column names (`fieldnames`), call `.writeheader()` once, and then write each row as a dictionary with `.writerow()`.

- **Function Signature**: `planet_report(in_path, out_path)`
- **Parameters**: `in_path` (str): a CSV file with the header `planet,distance_au`; `out_path` (str): the CSV file to create
- **Return Value**: `str` containing a multi-line summary, or an error message if the input file does not exist:
  - Number of planets written
  - Number of rows skipped
  - The planet with the shortest period (only if at least one planet was written)
  - The planet with the longest period (only if at least one planet was written)
- **Detailed Logic**:
  1. Open `in_path` and read its rows with `csv.DictReader`. If the file does not exist, return `"Error: File '<in_path>' not found."` without creating the output file.
  2. Open `out_path` in `"w"` mode and create a `csv.DictWriter` with `fieldnames=["planet", "distance_au", "period_years"]`. Call `.writeheader()`.
  3. For each input row, convert `row["distance_au"]` with `float()`. If the value is missing (`None`), the conversion raises `ValueError`, or the distance is less than or equal to `0`, count the row as skipped.
  4. Otherwise, compute `period = round(distance ** 1.5, 2)` and write a row whose `distance_au` is the original text with `.strip()` applied and whose `period_years` is `period`.
  5. While writing, keep track of the planet with the smallest period and the planet with the largest period. If two planets tie, keep the **first** one.
  6. Return `"Planets Written: <n>\nRows Skipped: <m>"`. If at least one planet was written, add two more lines: `"Fastest Orbit: <planet> (<period> years)"` and `"Slowest Orbit: <planet> (<period> years)"`.

**Sample file `data/planets.csv`:**
```text
planet,distance_au
Mercury,0.387
Venus,0.723
Earth,1
Mars,1.524
Jupiter,5.203
Saturn,9.537
Uranus,19.191
Neptune,30.069
```

**Sample file `data/planets_bad.csv`:**
```text
planet,distance_au
Earth,1
Planet X,0
Vulcan,unknown
Mars,1.524
```

##### Pure Function Examples:
```python
# Call:
planet_report("data/planets.csv", "data/planets_report.csv")
# Returns:
"Planets Written: 8\nRows Skipped: 0\nFastest Orbit: Mercury (0.24 years)\nSlowest Orbit: Neptune (164.88 years)"
# data/planets_report.csv now contains:
# planet,distance_au,period_years
# Mercury,0.387,0.24
# Venus,0.723,0.61
# Earth,1,1.0
# Mars,1.524,1.88
# Jupiter,5.203,11.87
# Saturn,9.537,29.45
# Uranus,19.191,84.07
# Neptune,30.069,164.88

# Call:
planet_report("data/planets_bad.csv", "data/planets_bad_report.csv")
# Returns:
"Planets Written: 2\nRows Skipped: 2\nFastest Orbit: Earth (1.0 years)\nSlowest Orbit: Mars (1.88 years)"

# Call:
planet_report("data/missing.csv", "data/report.csv")
# Returns:
"Error: File 'data/missing.csv' not found."
```

##### Interactive Console Session Example:
```text
--- Planet Data Report ---
Enter planet CSV file name: data/planets.csv
Enter report file name: data/planets_report.csv

[Report Summary]
Planets Written: 8
Rows Skipped: 0
Fastest Orbit: Mercury (0.24 years)
Slowest Orbit: Neptune (164.88 years)
Saved to data/planets_report.csv
```

---

#### Feature 4.4: Roster Comparer with JSON Files
*Extends Collections Lab Feature 3.2 (Class Roster Comparer).*

- **Concept**: Loading two JSON files, **set comprehensions**, set operators (`&`, `-`, `|`), `sorted()`, writing a dictionary of lists as JSON, and reporting which of several files is missing.
- **Function Signature**: `compare_roster_files(path_a, path_b, out_path)`
- **Parameters**: `path_a` (str) and `path_b` (str): JSON files, each holding a list of student names; `out_path` (str): the JSON file to create
- **Return Value**: `str` containing a four-line summary of how many names are in each group, or an error message if either input file does not exist. The full comparison is saved to `out_path`.
- **Detailed Logic**:
  1. Load the list from `path_a`, then the list from `path_b`, with `json.load()`. If either file does not exist, return `"Error: File '<path>' not found."` naming **the first file that is missing**, without creating the output file.
  2. Build `set_a` and `set_b` exactly as in the Collections lab, with a **set comprehension** that cleans each name with `.strip().title()` and skips names that are empty after stripping:
     `{name.strip().title() for name in roster_a if name.strip() != ""}`
  3. Build a dictionary with exactly four keys, each mapped to an alphabetically sorted list: `"both"` (`set_a & set_b`), `"only_a"` (`set_a - set_b`), `"only_b"` (`set_b - set_a`), and `"all"` (`set_a | set_b`).
  4. Save the dictionary to `out_path` with `json.dump(result, f, indent=2)`.
  5. Return `"In Both: <n>\nOnly in A: <n>\nOnly in B: <n>\nAll Students: <n>"`, using the length of each list.

**Sample file `data/roster_a.json`:**
```text
["ana", "Ben", "cara "]
```

**Sample file `data/roster_b.json`:**
```text
["Ben", "Dev", "ANA"]
```

##### Pure Function Examples:
```python
# Call:
compare_roster_files("data/roster_a.json", "data/roster_b.json", "data/comparison.json")
# Returns:
"In Both: 2\nOnly in A: 1\nOnly in B: 1\nAll Students: 4"
# data/comparison.json now holds (shown on one line):
# {"both": ["Ana", "Ben"], "only_a": ["Cara"], "only_b": ["Dev"], "all": ["Ana", "Ben", "Cara", "Dev"]}

# Call:
compare_roster_files("data/roster_a.json", "data/missing.json", "data/comparison.json")
# Returns:
"Error: File 'data/missing.json' not found."
```

##### Interactive Console Session Example:
```text
--- Roster Comparer with JSON Files ---
Enter Class A roster file name: data/roster_a.json
Enter Class B roster file name: data/roster_b.json
Enter output JSON file name: data/comparison.json

[Roster Comparison]
- In Both Classes : 2
- Only in Class A : 1
- Only in Class B : 1
- All Students    : 4
Saved to data/comparison.json
```

---

## 5. Submenu & Interactive Flow Requirements

### Main Loop Architecture
1. The program starts in `main()` by invoking `main_menu()`.
2. The CLI presents the **Main Menu** options (1 to 5).
3. If option 1–4 is chosen, the program calls the corresponding submenu handler (e.g., `level_1_menu()`, `level_2_menu()`, etc.).
4. Inside each submenu, options perform the requested feature action, display formatted results, and re-prompt the submenu choices until the user selects "Return to Main Menu".
5. Choosing 5 from the Main Menu exits the program with a polite closing message.

### Robust Input Validation Guidelines
- **Numeric Menu Choice Protection**:
  ```text
  Enter menu choice (1-5): abc
  [ERROR] Invalid input! Please enter a number between 1 and 5.
  ```
- **File Name Protection**:
  Strip whitespace from every file name the user types. If the name is empty, re-prompt. When a pure function returns a string starting with `"Error:"`, print it with an `[ERROR]` prefix and return to the submenu instead of crashing:
  ```text
  Enter file name: data/hiaku.txt
  [ERROR] Error: File 'data/hiaku.txt' not found.
  ```
- **Empty Load Warning**:
  `load_gradebook` and `load_inventory` return an empty dictionary for a missing file, so they cannot report the problem themselves. When one of these loads returns an empty result, the handler prints a friendly note so the user knows they may have mistyped the name, then returns to the submenu:
  ```text
  Enter gradebook CSV file name: data/grade.csv
  [INFO] No students found in data/grade.csv.
  ```
  `load_list` is the exception. An empty shopping list is a normal starting point, so the Shopping List JSON Editor shows `Current list: (empty)` and keeps going (see the Feature 2.1 session).
- **Integer and Decimal Value Protection**:
  When prompting for a number (minimum count, quantity, unit price), wrap the conversion in error checks to avoid crashing on non-numeric input:
  ```text
  Enter minimum count to include: two
  [ERROR] Invalid integer provided. Please enter numeric digits only.
  ```
- **Same-File Protection**:
  For features that read one file and write another (2.2, 3.1, 3.2, 4.2, 4.3, and 4.4), refuse to continue if the output file name is the same as an input file name (for 4.4, either roster file), because opening it in `"w"` mode would erase the input:
  ```text
  Enter input CSV file name: data/temps.csv
  Enter output CSV file name: data/temps.csv
  [ERROR] The output file must be different from the input file.
  ```

---

## 6. Testing & Evaluation Criteria

Students' submissions will be graded based on:
1. **Functional Correctness (50%)**: All pure functions in `src/main.py` pass the automated unit tests: the visible tests in `tests/test_001.py`, plus additional instructor tests of the edge cases and rules this PRD states (for example: blank rows, short rows, missing values, empty files, and output files that must not be created when an input file is missing). The tests create their own temporary input files, then check both the value each function returns and the contents of every file it writes.
2. **Interactive UI & Menu Flow (25%)**: Submenus operate smoothly without crashing, handling invalid menu selections, missing or mistyped file names, and invalid numeric input gracefully.
3. **Code Quality & Modular Structure (15%)**: Clean separation of logic functions vs. console I/O functions, every file opened in a `with` statement with `encoding="utf-8"` (plus `newline=""` for CSV files), and use of the `csv` and `json` modules (not hand-written parsing) for CSV and JSON files.
4. **Documentation & Formatting (10%)**: Proper docstrings for all functions and well-formatted console output.
