# Product Requirements Document (PRD)

## Project Title: Python Collections & Interactive Menu Application
**Course**: CIS 1713 - Computer Science I  
**Target Audience**: First-Year Programming Students  
**Primary Topic**: Python Lists, Tuples, Dictionaries, Sets, and Comprehensions  

---

## 1. Executive Summary & Objective

The goal of this assignment is to develop an interactive Command-Line Interface (CLI) application in Python that demonstrates and reinforces student understanding of Python's built-in collection types (lists, tuples, dictionaries, and sets), list and dictionary comprehensions, and modular application design.

Students will implement a menu-driven application featuring a main menu and four submenus. Each submenu tests specific collection concepts with increasing levels of difficulty. All core logic must be written as testable functions within `src/main.py`.

This assignment does **not** require classes, file input/output, `lambda` functions, or the `collections` module (`Counter`, `defaultdict`, etc.), and you should not use them. All data is typed in at the keyboard, usually as comma-separated values, and stored using only the built-in `list`, `tuple`, `dict`, and `set` types. Levels 1 and 2 can be solved with ordinary `for` loops; Levels 3 and 4 **require** list, dictionary, or set comprehensions wherever the Detailed Logic says so.

---

## 2. Project Architecture & Structure

Students must follow the provided repository layout:

```text
collections/
├── src/
│   ├── __init__.py
│   └── main.py          # Primary application code, menu loops, & collection functions
├── tests/
│   └── test_001.py      # Automated tests using pytest
├── environment.yml
├── pyproject.toml
├── README.md
└── PRD.md
```

### Key Architectural Guidelines:
1. **Separation of Concerns**: Pure logic functions (e.g., statistics, list edits, counting, grouping) must be decoupled from interactive console I/O (`input()` / `print()`). Pure functions must take parameters and return values (strings, numbers, lists, or dictionaries).
2. **No Side Effects on Arguments**: Pure functions must **not** modify (mutate) the lists or dictionaries passed to them. When a function "changes" a collection, it builds and returns a **new** collection instead. The automated tests check that your inputs are unchanged after each call.
3. **Modular Functions**: All code must reside in `src/main.py`, structured into clear, single-purpose functions.
4. **Testability**: Pure logic functions must be testable via `pytest` without triggering interactive prompts.

---

## 3. Main Menu & Submenu Navigation Specifications

The application uses a hierarchical CLI menu structure. The user selects options by typing the corresponding number.

### Main Menu Interface
```text
========================================
   CIS 1713 - Python Collections Lab
========================================
1. List & Tuple Basics (Level 1)
2. List Manipulation & Slicing (Level 2)
3. Dictionaries & Sets (Level 3)
4. Nested Collections & Comprehensions (Level 4)
5. Exit Application
========================================
Enter menu choice (1-5): 
```

### Submenu Layouts

#### Submenu 1: Level 1 Options
```text
----------------------------------------
   LEVEL 1: List & Tuple Basics
----------------------------------------
1. Number List Statistics
2. Student Record Unpacker
3. Return to Main Menu
----------------------------------------
Enter choice (1-3): 
```

#### Submenu 2: Level 2 Options
```text
----------------------------------------
   LEVEL 2: List Manipulation & Slicing
----------------------------------------
1. Shopping List Editor
2. List Rotator & Chunker
3. Return to Main Menu
----------------------------------------
Enter choice (1-3): 
```

#### Submenu 3: Level 3 Options
```text
----------------------------------------
   LEVEL 3: Dictionaries & Sets
----------------------------------------
1. Word Frequency Counter
2. Class Roster Comparer
3. Return to Main Menu
----------------------------------------
Enter choice (1-3): 
```

#### Submenu 4: Level 4 Options
```text
----------------------------------------
   LEVEL 4: Nested Collections & Comprehensions
----------------------------------------
1. Gradebook Averages
2. Inventory Restock Report
3. Matrix Transposer
4. Anagram Grouper
5. Return to Main Menu
----------------------------------------
Enter choice (1-5): 
```

---

## 4. Detailed Feature Specifications & Example I/O

---

### Level 1: List & Tuple Basics (Easy)

#### Feature 1.1: Number List Statistics
- **Concept**: List length (`len()`), built-in aggregate functions (`sum()`, `min()`, `max()`), guarding against an empty list, `round()`, and formatted strings (`f-strings`).
- **Function Signature**: `list_stats(numbers)`
- **Parameters**: `numbers` (list of int or float)
- **Return Value**: `str` containing a multi-line formatted summary, or an error message if the list is empty:
  - Count of values
  - Sum of values
  - Smallest value
  - Largest value
  - Average, rounded to 2 decimal places
- **Detailed Logic**:
  1. If `numbers` is empty, return `"Error: The list is empty."`.
  2. Compute `count = len(numbers)` and `total = sum(numbers)`.
  3. Compute `smallest = min(numbers)` and `largest = max(numbers)`.
  4. Compute `average = round(total / count, 2)`.
  5. Return a multi-line formatted string (using f-strings).

##### Pure Function Examples:
```python
# Call:
list_stats([4, 8, 15, 16, 23, 42])
# Returns:
"Count: 6\nSum: 108\nMin: 4\nMax: 42\nAverage: 18.0"

# Call:
list_stats([2.5, -1, 3])
# Returns:
"Count: 3\nSum: 4.5\nMin: -1\nMax: 3\nAverage: 1.5"

# Call:
list_stats([10, 20, 25])
# Returns:
"Count: 3\nSum: 55\nMin: 10\nMax: 25\nAverage: 18.33"

# Call:
list_stats([])
# Returns:
"Error: The list is empty."
```

##### Interactive Console Session Example:
```text
--- Number List Statistics ---
Enter whole numbers separated by commas: 4, 8, 15, 16, 23, 42

[Statistics]
- Count   : 6
- Sum     : 108
- Min     : 4
- Max     : 42
- Average : 18.0
```

---

#### Feature 1.2: Student Record Unpacker
- **Concept**: Tuples as fixed-size records, tuple length checking, tuple unpacking (`name, student_id, gpa = record`), and format specifiers (`:.2f`).
- **Function Signature**: `format_record(record)`
- **Parameters**: `record` (tuple in the form `(name, student_id, gpa)` where `name` is a str, `student_id` is an int, and `gpa` is an int or float)
- **Return Value**: `str` containing a multi-line formatted student record, or an error message if the tuple does not contain exactly three values.
- **Detailed Logic**:
  1. If `len(record)` is not `3`, return `"Error: Record must contain exactly 3 values (name, student_id, gpa)."`.
  2. Unpack the tuple in one statement: `name, student_id, gpa = record`.
  3. Return a multi-line formatted string, displaying the GPA with exactly 2 decimal places (`f"{gpa:.2f}"`).

##### Pure Function Examples:
```python
# Call:
format_record(("Ada Lovelace", 1001, 3.9))
# Returns:
"Name: Ada Lovelace\nStudent ID: 1001\nGPA: 3.90"

# Call:
format_record(("Grace Hopper", 2002, 4))
# Returns:
"Name: Grace Hopper\nStudent ID: 2002\nGPA: 4.00"

# Call:
format_record(("Alan Turing", 3003))
# Returns:
"Error: Record must contain exactly 3 values (name, student_id, gpa)."
```

##### Interactive Console Session Example:
```text
--- Student Record Unpacker ---
Enter student name: Ada Lovelace
Enter student ID: 1001
Enter GPA: 3.9

[Student Record]
Name: Ada Lovelace
Student ID: 1001
GPA: 3.90
```

---

### Level 2: List Manipulation & Slicing (Intermediate)

#### Feature 2.1: Shopping List Editor
- **Concept**: Copying lists (`.copy()` or `[:]`), membership testing (`in`), adding and removing elements (`.append()`, `.remove()`), and returning a new list instead of mutating the original.
- **Function Signatures**:
  - `add_item(items, item)`
  - `remove_item(items, item)`
- **Parameters**:
  - `add_item`: `items` (list of str), `item` (str)
  - `remove_item`: `items` (list of str), `item` (str)
- **Return Value**: `list` — a **new** list; the original `items` list must be unchanged.
- **Detailed Logic**:
  - **Add**:
    1. Make a copy of `items`.
    2. If `item` is already in the copy, return the copy unchanged (no duplicates allowed).
    3. Otherwise, append `item` to the end of the copy and return it.
  - **Remove**:
    1. Make a copy of `items`.
    2. If `item` is in the copy, remove it with `.remove(item)`.
    3. Return the copy (unchanged if `item` was not found).
  - Comparisons are exact and case-sensitive. The interactive handler is responsible for cleaning input with `.strip().lower()` before calling these functions.

##### Pure Function Examples:
```python
# Call:
add_item(["milk", "eggs"], "bread")
# Returns:
["milk", "eggs", "bread"]

# Call:
add_item(["milk", "eggs"], "milk")
# Returns:
["milk", "eggs"]

# Call:
add_item([], "apples")
# Returns:
["apples"]

# Call:
remove_item(["milk", "eggs", "bread"], "eggs")
# Returns:
["milk", "bread"]

# Call:
remove_item(["milk"], "butter")
# Returns:
["milk"]
```

##### Interactive Console Session Example:
```text
--- Shopping List Editor ---
Current list: (empty)
Action - (a)dd, (r)emove, (d)one: a
Item name: Milk

[Updated List]
1. milk

Action - (a)dd, (r)emove, (d)one: a
Item name: eggs

[Updated List]
1. milk
2. eggs

Action - (a)dd, (r)emove, (d)one: a
Item name:  MILK 
[INFO] 'milk' is already on the list.

Action - (a)dd, (r)emove, (d)one: r
Item name: milk

[Updated List]
1. eggs

Action - (a)dd, (r)emove, (d)one: d
Final shopping list: eggs
```

---

#### Feature 2.2: List Rotator & Chunker
- **Concept**: List slicing (`items[a:b]`), negative indices, list concatenation (`+`), the modulus operator (`%`), `range()` with a step value, and lists of lists.

  **Background (for students):** Two common ways to rearrange a list are *rotating* it and *chunking* it.

  **Rotating** a list to the right by `k` positions moves the last `k` items to the front, and everything else slides right. Picture five friends sitting around a round table, `[A, B, C, D, E]`. If everyone moves two seats to the right, the two people at the end "wrap around" to the front: `[D, E, A, B, C]`. Rotating by the length of the list (5 here) puts everyone back where they started, so rotating by `7` is the same as rotating by `7 % 5 = 2`. A negative `k` rotates to the left. Python's `%` handles this for you: `-1 % 5` is `4`, and rotating right by 4 is the same as rotating left by 1.

  **Chunking** a list splits it into smaller lists of a fixed size, like dividing a class of seven students into lab groups of three: `[[A, B, C], [D, E, F], [G]]`. If the items don't divide evenly, the last chunk is simply shorter.

- **Function Signatures**:
  - `rotate_list(items, k)`
  - `chunk_list(items, size)`
- **Parameters**:
  - `rotate_list`: `items` (list), `k` (int; positive rotates right, negative rotates left)
  - `chunk_list`: `items` (list), `size` (int)
- **Return Value**:
  - `rotate_list`: `list` — a new, rotated list.
  - `chunk_list`: `list` of lists.
- **Detailed Logic** for `rotate_list`:
  1. If `items` is empty, return `[]`.
  2. Reduce the rotation amount with `k = k % len(items)`.
  3. Return `items[-k:] + items[:-k]` if `k` is not `0`; otherwise return a copy of `items`.
- **Detailed Logic** for `chunk_list`:
  1. If `size` is less than or equal to `0`, return `[]`.
  2. Create an empty result list.
  3. Loop `for start in range(0, len(items), size):` and append the slice `items[start:start + size]` to the result.
  4. Return the result.

##### Pure Function Examples:
```python
# Call:
rotate_list([1, 2, 3, 4, 5], 2)
# Returns:
[4, 5, 1, 2, 3]

# Call:
rotate_list([1, 2, 3, 4, 5], -1)
# Returns:
[2, 3, 4, 5, 1]

# Call:
rotate_list([1, 2, 3], 7)
# Returns:
[3, 1, 2]

# Call:
rotate_list([], 3)
# Returns:
[]

# Call:
chunk_list([1, 2, 3, 4, 5, 6, 7], 3)
# Returns:
[[1, 2, 3], [4, 5, 6], [7]]

# Call:
chunk_list(["a", "b", "c", "d"], 2)
# Returns:
[["a", "b"], ["c", "d"]]

# Call:
chunk_list([1, 2], 5)
# Returns:
[[1, 2]]

# Call:
chunk_list([1, 2, 3], 0)
# Returns:
[]
```

##### Interactive Console Session Example:
```text
--- List Rotator & Chunker ---
Enter items separated by commas: a, b, c, d, e, f, g
Enter rotation amount (k): 2
Enter chunk size: 3

[Results]
- Original List : a, b, c, d, e, f, g
- Rotated by 2  : f, g, a, b, c, d, e
- Chunk 1       : a, b, c
- Chunk 2       : d, e, f
- Chunk 3       : g
```

---

### Level 3: Dictionaries & Sets (Advanced Intermediate)

#### Feature 3.1: Word Frequency Counter
- **Concept**: Building a dictionary with a loop, the `.get(key, default)` method, `.items()`, string cleaning (`.lower()`, `.replace()`, `.split()`), and filtering with a **dictionary comprehension**.
- **Function Signature**: `word_frequencies(text, min_count)`
- **Parameters**: `text` (str), `min_count` (int)
- **Return Value**: `dict` mapping each word (str) to the number of times it appears (int), including only words that appear at least `min_count` times. Words appear in the dictionary in the order they first occur in the text.
- **Detailed Logic**:
  1. Convert `text` to lowercase.
  2. Remove the four punctuation characters `.` `,` `!` `?` by replacing each with `""`. (No other characters are removed.)
  3. Split the cleaned text into words with `.split()`.
  4. Build a `counts` dictionary with a `for` loop: `counts[word] = counts.get(word, 0) + 1`.
  5. Return a **dictionary comprehension** that keeps only the entries whose count is `>= min_count`:
     `{word: count for word, count in counts.items() if count >= min_count}`

##### Pure Function Examples:
```python
# Call:
word_frequencies("The cat and the hat. The end!", 1)
# Returns:
{"the": 3, "cat": 1, "and": 1, "hat": 1, "end": 1}

# Call:
word_frequencies("The cat and the hat. The end!", 2)
# Returns:
{"the": 3}

# Call:
word_frequencies("Go, go, GO! Stop. Wait? Go!", 2)
# Returns:
{"go": 4}

# Call:
word_frequencies("", 1)
# Returns:
{}
```

##### Interactive Console Session Example:
```text
--- Word Frequency Counter ---
Enter a sentence or paragraph: The cat and the hat. The end!
Enter minimum count to display: 1

[Word Frequencies]
- the : 3
- cat : 1
- and : 1
- hat : 1
- end : 1
```

---

#### Feature 3.2: Class Roster Comparer
- **Concept**: Converting lists to sets, **set comprehensions**, set operators for intersection (`&`), difference (`-`), and union (`|`), and `sorted()` to turn a set back into an ordered list.

  **Background (for students):** A **set** is a collection with no duplicates and no particular order, just like a set in math class. Sets are perfect for questions like "who is in both of my classes?" Picture a **Venn diagram** with two overlapping circles, one for Class A and one for Class B:
  - The **intersection** (`a & b`) is the overlapping middle: students in *both* classes.
  - The **difference** (`a - b`) is the part of circle A that doesn't overlap: students *only* in Class A. Note that `b - a` is a different set, the students only in Class B.
  - The **union** (`a | b`) is everything inside either circle: *every* student, with each name counted once.

  Because sets have no order, this feature uses `sorted()` to turn each result into an alphabetical list so the output is predictable.

- **Function Signature**: `compare_rosters(roster_a, roster_b)`
- **Parameters**: `roster_a` (list of str), `roster_b` (list of str)
- **Return Value**: `dict` with exactly four keys, each mapped to an alphabetically sorted list of names:
  - `"both"` — names in both rosters
  - `"only_a"` — names only in `roster_a`
  - `"only_b"` — names only in `roster_b`
  - `"all"` — every name in either roster
- **Detailed Logic**:
  1. Build `set_a` with a **set comprehension** that cleans each name with `.strip().title()` and skips any name that is empty after stripping:
     `{name.strip().title() for name in roster_a if name.strip() != ""}`
  2. Build `set_b` the same way from `roster_b`.
  3. Compute the intersection, both differences, and the union with `&`, `-`, and `|`.
  4. Return a dictionary with the four keys above, passing each set through `sorted()`.

##### Pure Function Examples:
```python
# Call:
compare_rosters(["ana", "Ben", "cara "], ["Ben", "Dev", "ANA"])
# Returns:
{"both": ["Ana", "Ben"], "only_a": ["Cara"], "only_b": ["Dev"], "all": ["Ana", "Ben", "Cara", "Dev"]}

# Call:
compare_rosters(["Eli", "eli", "Fay"], ["Gus"])
# Returns:
{"both": [], "only_a": ["Eli", "Fay"], "only_b": ["Gus"], "all": ["Eli", "Fay", "Gus"]}

# Call:
compare_rosters(["Ana", "  "], [])
# Returns:
{"both": [], "only_a": ["Ana"], "only_b": [], "all": ["Ana"]}
```

##### Interactive Console Session Example:
```text
--- Class Roster Comparer ---
Enter Class A names separated by commas: ana, Ben, cara
Enter Class B names separated by commas: Ben, Dev, ANA

[Roster Comparison]
- In Both Classes : Ana, Ben
- Only in Class A : Cara
- Only in Class B : Dev
- All Students    : Ana, Ben, Cara, Dev
```

---

### Level 4: Nested Collections & Comprehensions (Challenging)

#### Feature 4.1: Gradebook Averages
- **Concept**: Nested collections (a dictionary whose values are lists), iterating with `.items()`, computing averages with `sum()` / `len()`, helper functions, and building a result with a **dictionary comprehension**.

  **Background (for students):** So far, each collection has held simple values like numbers or strings. But a collection can also hold *other collections*. A gradebook is a natural example: each student's **name** is a key, and the matching **value** is that student's whole **list of scores**:

  ```text
  {"Ana": [89, 92, 78], "Ben": [100, 95]}
  ```

  Here `gradebook["Ana"]` is the list `[89, 92, 78]`, and `gradebook["Ana"][0]` is the single score `89`. Looping with `for name, scores in gradebook.items():` hands you one name and its entire list on each pass.

- **Function Signature**: `student_averages(gradebook)`
- **Parameters**: `gradebook` (dict mapping student name (str) to a list of scores (int or float))
- **Return Value**: `dict` mapping each student name to their average score (float), rounded to 2 decimal places.
- **Detailed Logic**:
  1. Write a small helper function (for example, `average(scores)`) that returns `0.0` for an empty list, and otherwise returns `round(sum(scores) / len(scores), 2)`.
  2. Return a **dictionary comprehension** that calls the helper for each student:
     `{name: average(scores) for name, scores in gradebook.items()}`
  3. An empty `gradebook` returns an empty dictionary `{}`.

##### Pure Function Examples:
```python
# Call:
student_averages({"Ana": [89, 92, 78], "Ben": [100, 95], "Cara": []})
# Returns:
{"Ana": 86.33, "Ben": 97.5, "Cara": 0.0}

# Call:
student_averages({"Dev": [88, 91, 79, 85]})
# Returns:
{"Dev": 85.75}

# Call:
student_averages({"Eli": [90, 90]})
# Returns:
{"Eli": 90.0}

# Call:
student_averages({})
# Returns:
{}
```

##### Interactive Console Session Example:
```text
--- Gradebook Averages ---
Enter student name (blank to finish): Ana
Enter Ana's scores separated by commas: 89, 92, 78
Enter student name (blank to finish): Ben
Enter Ben's scores separated by commas: 100, 95
Enter student name (blank to finish): 

[Student Averages]
- Ana : 86.33
- Ben : 97.5
```

---

#### Feature 4.2: Inventory Restock Report
- **Concept**: Dictionaries whose values are tuples, tuple unpacking inside a loop or comprehension, filtering with a **list comprehension**, `sorted()`, and `sum()`.

  **Background (for students):** Stores track **inventory**: how many of each product are on the shelf and what each one costs. Two common questions a store manager asks are:
  - **What is my inventory worth?** For each product, multiply the *quantity on hand* by the *unit price* (the price of one item), then add up those amounts for every product. For example, 8 notebooks at $2.50 each are worth `8 × 2.50 = $20.00`.
  - **What do I need to reorder?** Stores pick a **restock threshold** (sometimes called a *reorder point*). Any product whose quantity has dropped *below* that number goes on the restock list before it runs out.

  In this feature, each product name maps to a tuple `(quantity, unit_price)`, for example `"notebooks": (8, 2.5)`.

- **Function Signatures**:
  - `restock_list(inventory, threshold)`
  - `inventory_value(inventory)`
- **Parameters**:
  - `restock_list`: `inventory` (dict mapping item name (str) to a tuple `(quantity, unit_price)`), `threshold` (int)
  - `inventory_value`: `inventory` (same structure as above)
- **Return Value**:
  - `restock_list`: `list` of item names (str) whose quantity is **strictly less than** `threshold`, in alphabetical order.
  - `inventory_value`: `float` — the total value of all inventory, rounded to 2 decimal places.
- **Detailed Logic** for `restock_list`:
  1. Use a **list comprehension** over `inventory.items()` to collect every item name whose quantity is less than `threshold`. (Tip: `for name, (qty, price) in inventory.items()` unpacks the tuple right in the loop header.)
  2. Return the list passed through `sorted()`.
- **Detailed Logic** for `inventory_value`:
  1. Use a **list comprehension** to build a list of `qty * price` for every item.
  2. Add the values with `sum()`.
  3. Return `round(float(total), 2)`. (Wrapping in `float()` guarantees that an empty inventory returns `0.0`, not `0`.)

##### Pure Function Examples:
```python
# Call:
restock_list({"pencils": (120, 0.25), "notebooks": (8, 2.5), "erasers": (3, 0.75), "folders": (15, 1.2)}, 10)
# Returns:
["erasers", "notebooks"]

# Call:
restock_list({"pencils": (120, 0.25), "notebooks": (8, 2.5)}, 2)
# Returns:
[]

# Call:
inventory_value({"pencils": (120, 0.25), "notebooks": (8, 2.5), "erasers": (3, 0.75), "folders": (15, 1.2)})
# Returns:
70.25

# Call:
inventory_value({"markers": (3, 1.99)})
# Returns:
5.97

# Call:
inventory_value({})
# Returns:
0.0
```

##### Interactive Console Session Example:
```text
--- Inventory Restock Report ---
Enter item name (blank to finish): pencils
Quantity on hand: 120
Unit price: 0.25
Enter item name (blank to finish): notebooks
Quantity on hand: 8
Unit price: 2.50
Enter item name (blank to finish): erasers
Quantity on hand: 3
Unit price: 0.75
Enter item name (blank to finish): folders
Quantity on hand: 15
Unit price: 1.20
Enter item name (blank to finish): 
Enter restock threshold: 10

[Inventory Report]
- Total Inventory Value      : $70.25
- Items to Restock (qty < 10): erasers, notebooks
```

---

#### Feature 4.3: Matrix Transposer
- **Concept**: Lists of lists (2-D data), row and column indexing (`matrix[row][col]`), validating that all rows have the same length, and **nested list comprehensions**.

  **Background (for students):** A **matrix** is a rectangular grid of numbers arranged in **rows** (across) and **columns** (down). In Python, we store a matrix as a *list of rows*, where each row is itself a list:

  ```text
  matrix = [[1, 2, 3],        1  2  3     <- row 0
            [4, 5, 6]]        4  5  6     <- row 1
  ```

  This matrix has 2 rows and 3 columns, and `matrix[1][2]` is `6` (row 1, column 2). To **transpose** a matrix, you flip it along its diagonal so that its **rows become columns** and its **columns become rows**. The first column (`1, 4`) becomes the first row, the second column (`2, 5`) becomes the second row, and so on:

  ```text
  1  4
  2  5
  3  6
  ```

  A 2 × 3 matrix becomes a 3 × 2 matrix. If you have ever swapped the rows and columns of a spreadsheet, you have transposed a table. Transposing is used constantly in graphics, statistics, and data science.

- **Function Signature**: `transpose(matrix)`
- **Parameters**: `matrix` (list of lists of int or float)
- **Return Value**: `list` of lists — the transposed matrix, or an empty list `[]` if the matrix is empty or its rows are not all the same length.
- **Detailed Logic**:
  1. If `matrix` is empty or its first row is empty, return `[]`.
  2. Let `num_cols = len(matrix[0])`. If any row has a length different from `num_cols`, return `[]`.
  3. Return a **nested list comprehension** in which each new row is built from one column of the original:
     `[[row[col] for row in matrix] for col in range(num_cols)]`

##### Pure Function Examples:
```python
# Call:
transpose([[1, 2, 3], [4, 5, 6]])
# Returns:
[[1, 4], [2, 5], [3, 6]]

# Call:
transpose([[1, 2], [3, 4]])
# Returns:
[[1, 3], [2, 4]]

# Call:
transpose([[7, 8, 9]])
# Returns:
[[7], [8], [9]]

# Call:
transpose([[1, 2], [3]])
# Returns:
[]

# Call:
transpose([])
# Returns:
[]
```

##### Interactive Console Session Example:
```text
--- Matrix Transposer ---
Enter number of rows: 2
Enter row 1 values separated by commas: 1, 2, 3
Enter row 2 values separated by commas: 4, 5, 6

[Original Matrix (2 x 3)]
1  2  3
4  5  6

[Transposed Matrix (3 x 2)]
1  4
2  5
3  6
```

---

#### Feature 4.4: Anagram Grouper
- **Concept**: Using a computed value as a dictionary key, `sorted()` on a string, `"".join()`, grouping values into lists stored in a dictionary, and filtering with a **dictionary comprehension**.

  **Background (for students):** Two words are **anagrams** if they use exactly the same letters the same number of times, just rearranged. For example, `listen`, `silent`, and `enlist` are anagrams of one another.

  A neat trick for detecting anagrams is to give every word a **signature**: its letters sorted into alphabetical order. Anagrams always have the same signature:

  ```text
  listen  -> e i l n s t -> "eilnst"
  silent  -> e i l n s t -> "eilnst"
  google  -> e g g l o o -> "eggloo"
  ```

  In Python, `sorted("listen")` returns the list `['e', 'i', 'l', 'n', 's', 't']`, and `"".join(...)` glues it back into the string `"eilnst"`. If you use the signature as a dictionary key, every word with that signature can be collected into the same list, so the dictionary groups the anagrams for you.

- **Function Signature**: `group_anagrams(words)`
- **Parameters**: `words` (list of str)
- **Return Value**: `dict` mapping each signature (str) to the list of original words that share it, in the order they appear in `words`. **Only groups containing two or more words are included.**
- **Detailed Logic**:
  1. Create an empty dictionary `groups`.
  2. For each word in `words`, compute its signature with `"".join(sorted(word.lower()))`. Note that the signature is lowercase, but the word stored in the group keeps its original capitalization.
  3. If the signature is not yet a key in `groups`, map it to a new empty list. Then append the original word to that list.
  4. Return a **dictionary comprehension** that keeps only the groups with at least two words:
     `{sig: group for sig, group in groups.items() if len(group) >= 2}`

##### Pure Function Examples:
```python
# Call:
group_anagrams(["listen", "silent", "enlist", "google", "inlets", "banana"])
# Returns:
{"eilnst": ["listen", "silent", "enlist", "inlets"]}

# Call:
group_anagrams(["Tea", "eat", "ate", "tan", "Nat", "bat"])
# Returns:
{"aet": ["Tea", "eat", "ate"], "ant": ["tan", "Nat"]}

# Call:
group_anagrams(["one", "two"])
# Returns:
{}

# Call:
group_anagrams([])
# Returns:
{}
```

##### Interactive Console Session Example:
```text
--- Anagram Grouper ---
Enter words separated by commas: Tea, eat, ate, tan, Nat, bat

[Anagram Groups]
- aet : Tea, eat, ate
- ant : tan, Nat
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
- **Comma-Separated Input Parsing**:
  Whenever the user enters several values on one line, split the input on `","`, apply `.strip()` to each piece, and ignore any pieces that are empty. For example, `"a, b,, c, "` becomes `["a", "b", "c"]`. If a list of numbers is expected (Features 1.1, 4.1, 4.3), convert each piece and reject the whole line if any piece is not a valid number:
  ```text
  Enter whole numbers separated by commas: 4, 8, fifteen
  [ERROR] 'fifteen' is not a valid number. Please try again.
  ```
- **Integer Value Protection**:
  When prompting for a single integer (student ID, rotation amount, chunk size, minimum count, quantity, threshold, number of rows), wrap the conversion in error checks to avoid crashing on non-integer input:
  ```text
  Enter chunk size: three
  [ERROR] Invalid integer provided. Please enter numeric digits only.
  ```
- **Matrix Row Length Protection**:
  In Feature 4.3, if the user enters rows of different lengths, print a friendly message instead of an empty result:
  ```text
  [ERROR] All rows must have the same number of values.
  ```

---

## 6. Testing & Evaluation Criteria

Students' submissions will be graded based on:
1. **Functional Correctness (50%)**: All pure functions in `src/main.py` pass automated unit tests in `tests/test_001.py`, including tests confirming that input collections are not modified.
2. **Interactive UI & Menu Flow (25%)**: Submenus operate smoothly without crashing, handling invalid menu selections, malformed comma-separated input, and invalid numeric input gracefully.
3. **Code Quality & Modular Structure (15%)**: Clean separation of logic functions vs. console I/O functions, and use of comprehensions where Levels 3 and 4 require them.
4. **Documentation & Formatting (10%)**: Proper docstrings for all functions and well-formatted console output.
