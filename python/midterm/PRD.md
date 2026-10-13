# Product Requirements Document (PRD)

## Project Title: Midterm Exam (Form A) — Strings & Arithmetic
**Course**: CIS 1703 - Computer Science I  
**Target Audience**: First-Year Programming Students  
**Primary Topic**: Python String Operations, Arithmetic Operators, and Pure Function Design  

---

## 1. Executive Summary & Objective

This midterm checks how well you have mastered the material from the **String Operations Lab** and the **Arithmetic Operations Lab**. The problems are new, but each one builds directly on a feature you implemented in one of those labs.

There are **8 problems**, one for each lab level you already know (1.1, 1.2, 2.1, 2.2, 3.1, 3.2, 4.1, 4.2). They alternate between the two labs: odd-numbered problems build on the String Operations Lab and even-numbered problems build on the Arithmetic Operations Lab.

The exam is taken in two parts:
- **Part 1 (in class, 75 minutes)**: Problems 1–4, from lab Levels 1 and 2. They are close to what you built in the labs.
- **Part 2 (take-home, due 5:00 PM on Wednesday, October 14)**: Problems 5–8, from lab Levels 3 and 4. They use the same skills as the labs, but they are new problems.

Every problem is a **pure function** (two problems have a pair of functions): it takes parameters and returns a value. Unlike the labs, there is **no interactive menu** and **no console I/O**. You do not write `input()` or `print()` calls anywhere. Your work is graded by the automated `pytest` suite in `tests/`. See [README.md](README.md) for the schedule, the resources you may use, how to submit, and the grading rubric.

---

## 2. Project Architecture & Structure

You must use the provided repository layout:

```text
midterm/
├── src/
│   ├── __init__.py
│   └── main.py          # All exam functions (stubs provided)
├── tests/
│   ├── test_part1.py    # Problems 1–4 (in class)
│   └── test_part2.py    # Problems 5–8 (take-home)
├── environment.yml
├── pyproject.toml
├── README.md
└── PRD.md
```

### Key Architectural Guidelines:
1. **Pure Functions Only**: Every function must take its inputs as parameters and `return` its result. Do **not** call `input()` or `print()`, and do not write a menu or a `main()` loop.
2. **Keep the Provided Signatures**: Do not rename functions, reorder parameters, or change the return types. The tests import each function by name.
3. **Exact Output Matters**: Many functions return formatted, multi-line strings. Labels, spacing, capitalization, punctuation, and `\n` line breaks must match the examples exactly.
4. **Allowed Tools**: Built-in functions, string methods, arithmetic operators, `if`/`elif`/`else`, `for` and `while` loops, and the `math` module (already imported). No other imports are allowed.
5. **Helper Functions Are Allowed**: You may add your own helper functions to `main.py` and call them from the exam functions.

---

## 3. Exam Map

| Problem | Part | Function(s) | Builds On |
|---------|------|-------------|-----------|
| 1 | 1 (in class) | `format_name_tag` | Strings Lab 1.1 Name & Greeting Formatter |
| 2 | 1 (in class) | `inspect_integer` | Arithmetic Lab 1.2 Number Inspector |
| 3 | 1 (in class) | `search_report` | Strings Lab 2.1 Substring Search & Frequency Counter |
| 4 | 1 (in class) | `miles_to_kilometers`, `kilometers_to_miles` | Arithmetic Lab 2.2 Temperature Converter |
| 5 | 2 (take-home) | `is_anagram` | Strings Lab 3.1 Strict Palindrome Checker |
| 6 | 2 (take-home) | `split_bill` | Arithmetic Lab 3.2 Rounding & Precision Formatter |
| 7 | 2 (take-home) | `encode_multitap`, `decode_multitap` | Strings Lab 4.1 Run-Length Encoder & Decoder |
| 8 | 2 (take-home) | `triangle_report` | Arithmetic Lab 4.2 LCM Calculator |

---

## 4. Detailed Problem Specifications & Example I/O

---

### Part 1 (In Class): Problems 1–4

#### Problem 1 (Strings): Name Tag Formatter
- **Builds On**: Strings Lab 1.1 Name & Greeting Formatter
- **Concept**: String cleaning (`.strip()`), the difference between `.capitalize()` and `.title()`, string indexing (`text[0]`), and f-strings.
- **Function Signature**: `format_name_tag(first, last, role)`
- **Parameters**: `first` (str), `last` (str), `role` (str)
- **Return Value**: `str` containing a one-line name tag, or an error message.
- **Detailed Logic**:
  1. Strip leading and trailing whitespace from all three inputs.
  2. If the stripped `first` or `last` is an empty string, return `"Error: First and last name are required."`.
  3. Format `first` and `last` with `.capitalize()` (first letter uppercase, the rest lowercase).
  4. Format `role` with `.title()` (every word capitalized).
  5. Build the initials from the first character of the formatted first and last names, each followed by a period (e.g. `"A.L."`).
  6. Return `"Name Tag: {First} {Last} | Role: {Role} | Initials: {Initials}"`.

##### Pure Function Examples:
```python
# Call:
format_name_tag("  ada ", "LOVELACE", "lead engineer")
# Returns:
"Name Tag: Ada Lovelace | Role: Lead Engineer | Initials: A.L."

# Call:
format_name_tag("grace", "  hopper  ", "  rear admiral ")
# Returns:
"Name Tag: Grace Hopper | Role: Rear Admiral | Initials: G.H."

# Call:
format_name_tag("   ", "turing", "mathematician")
# Returns:
"Error: First and last name are required."
```

---

#### Problem 2 (Arithmetic): Integer Inspector
- **Builds On**: Arithmetic Lab 1.2 Number Inspector
- **Concept**: Sign checking with comparison operators, parity and divisibility with `%`, `abs()`, extracting the last digit with `% 10`, and exponentiation (`**`).
- **Function Signature**: `inspect_integer(num)`
- **Parameters**: `num` (int)
- **Return Value**: `str` containing a multi-line summary:
  - Original value
  - Sign (`Positive`, `Negative`, or `Zero`)
  - Parity (`Even` or `Odd`)
  - Last digit: `abs(num) % 10` (always non-negative)
  - Multiple of 3: `True` or `False`
  - Cubed value
- **Detailed Logic**:
  1. Determine the sign using comparison operators.
  2. Determine parity using `num % 2 == 0`.
  3. Compute the last digit as `abs(num) % 10`.
  4. Determine whether `num % 3 == 0`.
  5. Compute `num ** 3`.
  6. Return a multi-line formatted string (using f-strings).

##### Pure Function Examples:
```python
# Call:
inspect_integer(-27)
# Returns:
"Value: -27\nSign: Negative\nParity: Odd\nLast Digit: 7\nMultiple of 3: True\nCubed: -19683"

# Call:
inspect_integer(0)
# Returns:
"Value: 0\nSign: Zero\nParity: Even\nLast Digit: 0\nMultiple of 3: True\nCubed: 0"

# Call:
inspect_integer(40)
# Returns:
"Value: 40\nSign: Positive\nParity: Even\nLast Digit: 0\nMultiple of 3: False\nCubed: 64000"
```

---

#### Problem 3 (Strings): Search Report
- **Builds On**: Strings Lab 2.1 Substring Search & Frequency Counter
- **Concept**: Searching from the right (`.rfind()`), counting (`.count()`), prefix testing (`.startswith()`), and replacement (`.replace()`).
- **Function Signature**: `search_report(text, target)`
- **Parameters**: `text` (str), `target` (str)
- **Return Value**: `str` containing a multi-line report, or an error message:
  - Character count of `text`
  - Number of occurrences of `target` (case-sensitive)
  - Index of the **last** occurrence of `target` (or `-1` if not found)
  - Whether `text` starts with `target`
  - `text` with every occurrence of `target` replaced by its uppercase form
- **Detailed Logic**:
  1. If `target` is the empty string, return `"Error: Search target cannot be empty."`.
  2. Use `len()`, `.count()`, `.rfind()`, and `.startswith()` to compute the first four values.
  3. Use `.replace(target, target.upper())` to build the highlighted text.
  4. Return the results as a multi-line string.

##### Pure Function Examples:
```python
# Call:
search_report("she sells sea shells by the sea shore", "sea")
# Returns:
"Character Count: 37\nOccurrences: 2\nLast Index: 28\nStarts With Target: False\nHighlighted: she sells SEA shells by the SEA shore"

# Call:
search_report("banana", "an")
# Returns:
"Character Count: 6\nOccurrences: 2\nLast Index: 3\nStarts With Target: False\nHighlighted: bANANa"

# Call:
search_report("data science", "java")
# Returns:
"Character Count: 12\nOccurrences: 0\nLast Index: -1\nStarts With Target: False\nHighlighted: data science"

# Call:
search_report("Python", "")
# Returns:
"Error: Search target cannot be empty."
```

---

#### Problem 4 (Arithmetic): Distance Converter
- **Builds On**: Arithmetic Lab 2.2 Temperature Converter
- **Concept**: Applying a conversion factor with float arithmetic, using a named constant, and `round()` for precision.
- **Function Signatures**:
  - `miles_to_kilometers(miles)`
  - `kilometers_to_miles(km)`
- **Parameters**:
  - `miles_to_kilometers`: `miles` (int or float)
  - `kilometers_to_miles`: `km` (int or float)
- **Return Value**: `float` rounded to 2 decimal places.
- **Detailed Logic**:
  - Use the exact conversion factor **1 mile = 1.609344 kilometers** (provided as the constant `KM_PER_MILE`).
  - `miles_to_kilometers`: `round(miles * 1.609344, 2)`
  - `kilometers_to_miles`: `round(km / 1.609344, 2)`

##### Pure Function Examples:
```python
# Call:
miles_to_kilometers(26.2)
# Returns:
42.16

# Call:
miles_to_kilometers(1)
# Returns:
1.61

# Call:
kilometers_to_miles(10)
# Returns:
6.21

# Call:
kilometers_to_miles(42.195)
# Returns:
26.22
```

---

### Part 2 (Take-Home): Problems 5–8

#### Problem 5 (Strings): Anagram Checker
- **Builds On**: Strings Lab 3.1 Strict Palindrome Checker
- **Concept**: Cleaning strings with `.lower()` and `.isalnum()`, building a new string in a loop, and comparing character counts with `.count()`.
- **Function Signature**: `is_anagram(text1, text2)`
- **Parameters**: `text1` (str), `text2` (str)
- **Return Value**: `bool`: `True` if the two phrases use exactly the same letters and digits the same number of times (ignoring case, spaces, and punctuation), `False` otherwise.
- **Detailed Logic**:
  1. Convert each phrase to lowercase and keep only its alphanumeric characters (the same cleaning step used by the palindrome checker).
  2. If the first cleaned string is empty, or the two cleaned strings have different lengths, return `False`.
  3. For every character in the first cleaned string, compare how many times it appears in each cleaned string. If any count differs, return `False`.
  4. Otherwise return `True`.

##### Pure Function Examples:
```python
# Call:
is_anagram("Listen", "Silent")
# Returns:
True

# Call:
is_anagram("Dormitory", "Dirty room!")
# Returns:
True

# Call:
is_anagram("aab", "abb")
# Returns:
False

# Call:
is_anagram("", "")
# Returns:
False
```

---

#### Problem 6 (Arithmetic): Bill Splitter
- **Builds On**: Arithmetic Lab 3.2 Rounding & Precision Formatter
- **Concept**: Percentages, formatting money to two decimals (`:.2f`), and rounding up with `math.ceil()`.
- **Function Signature**: `split_bill(subtotal, tip_percent, people)`
- **Parameters**: `subtotal` (int or float), `tip_percent` (int or float), `people` (int)
- **Return Value**: `str` containing a multi-line summary, or an error message.
- **Detailed Logic**:
  1. If `people` is less than `1`, return `"Error: Number of people must be at least 1."`.
  2. Compute `tip = subtotal * tip_percent / 100`.
  3. Compute `total = subtotal + tip`.
  4. Compute `per_person = total / people`.
  5. Compute `per_person_rounded_up = math.ceil(per_person)` (a whole number of dollars).
  6. Return a multi-line string. Show the subtotal, tip, total, and per-person share with a `$` and exactly 2 decimal places (`f"${value:.2f}"`). Show the tip percent exactly as passed in, and show the rounded-up share as a whole number.

##### Pure Function Examples:
```python
# Call:
split_bill(85.50, 20, 4)
# Returns:
"Subtotal: $85.50\nTip (20%): $17.10\nTotal: $102.60\nPer Person: $25.65\nPer Person (rounded up): $26"

# Call:
split_bill(100, 18, 3)
# Returns:
"Subtotal: $100.00\nTip (18%): $18.00\nTotal: $118.00\nPer Person: $39.33\nPer Person (rounded up): $40"

# Call:
split_bill(60, 15, 3)
# Returns:
"Subtotal: $60.00\nTip (15%): $9.00\nTotal: $69.00\nPer Person: $23.00\nPer Person (rounded up): $23"

# Call:
split_bill(50, 20, 0)
# Returns:
"Error: Number of people must be at least 1."
```

---

#### Problem 7 (Strings): Phone Keypad Multi-Tap Code
- **Builds On**: Strings Lab 4.1 Run-Length Encoder & Decoder
- **Concept**: Nested loops, searching a tuple of strings with `in`, finding a position with `.find()`, string repetition with `*`, placing separators only *between* items, and validating each piece of input before using it.

  **Background:** Before phones had full keyboards, people typed text messages on the number keys. Each key from 2 to 9 holds several letters, and you press a key once for its first letter, twice for its second, and so on. To type `h`, which is the 2nd letter on key 4 (`ghi`), you press 4 twice: `44`. Key 0 types a space.

- **Function Signatures**:
  - `encode_multitap(text)`
  - `decode_multitap(code)`
- **Parameters**:
  - `encode_multitap`: `text` (str, letters and spaces only)
  - `decode_multitap`: `code` (str in the format produced by `encode_multitap`)
- **Return Value**: `str`, or an error message from `decode_multitap`.
- **Provided Constant**: `KEYPAD = ("abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz")`. `KEYPAD[0]` holds the letters on key 2, `KEYPAD[1]` the letters on key 3, and so on, so the key number is always the index plus 2. Keys 7 (`pqrs`) and 9 (`wxyz`) have four letters; the others have three.
- **Format**: Each letter becomes a group of presses. Groups are separated by single spaces, and a `0` group goes between words. There is never a separator before the first group or after the last one.
- **Detailed Logic**:
  - **Encode**: Split the text into words with `.split()`, which also removes extra spaces. Convert each word to lowercase. For each letter, find the `KEYPAD` string that contains it. The key's digit is that string's index plus 2, and the number of presses is the letter's position in that string plus 1. Repeat the digit that many times. An empty string encodes to `""`.
  - **Decode**: Split the code with `.split()`. A group of `"0"` becomes a space. Any other group must pass **all** of these checks, or the function returns `"Error: Invalid code."`:
    1. It contains only digits (`.isdigit()`).
    2. Every digit in it is the same (`"444"` is valid; `"43"` is not).
    3. Its digit is from 2 to 9.
    4. Its length is no more than the number of letters on that key (`"4444"` is invalid because key 4 has only three letters).

    A valid group becomes the letter at position `len(group) - 1` in its key's string. An empty code decodes to `""`. You can assume the spacing and separators are in the format above (as `encode_multitap` produces them); only the checks listed here are required.

##### Pure Function Examples:
```python
# Call:
encode_multitap("hi")
# Returns:
"44 444"

# Call:
encode_multitap("Hi there")
# Returns:
"44 444 0 8 44 33 777 33"

# Call:
encode_multitap("SZ")
# Returns:
"7777 9999"

# Call:
decode_multitap("44 444 0 8 44 33 777 33")
# Returns:
"hi there"

# Call:
decode_multitap("444 4444")
# Returns:
"Error: Invalid code."
```

---

#### Problem 8 (Arithmetic): Triangle Report
- **Builds On**: Arithmetic Lab 4.2 LCM Calculator
- **Concept**: Validating input with compound conditions, applying a multi-step formula with `math.sqrt`, classifying with `if`/`elif`/`else`, using `max()`, and formatting floats with `:.2f`.

  **Background:** Three lengths form a triangle only if every pair of sides adds up to **more than** the third side. The area of any triangle can be found from its sides alone with **Heron's formula**: first compute the semi-perimeter `s = (a + b + c) / 2`, then `area = math.sqrt(s * (s - a) * (s - b) * (s - c))`. A triangle is a **right triangle** if the squares of the two shorter sides add up to the square of the longest side (the Pythagorean theorem).

- **Function Signature**: `triangle_report(a, b, c)`
- **Parameters**: `a` (int), `b` (int), `c` (int): the three side lengths, in any order.
- **Return Value**: `str` containing a multi-line report, or an error message.
- **Detailed Logic**:
  1. If any side is less than or equal to `0`, return `"Error: Sides must be positive."`.
  2. If `a + b <= c`, `a + c <= b`, or `b + c <= a`, return `"Error: These sides cannot form a triangle."`.
  3. Compute the perimeter (`a + b + c`) and the area with Heron's formula.
  4. Classify the triangle: `"Equilateral"` if all three sides are equal, `"Isosceles"` if exactly two are equal, otherwise `"Scalene"`.
  5. Find the longest side with `max(a, b, c)`. The sides may come in any order, so do not assume `c` is the longest. If the squares of the other two sides add up to the square of the longest side, it is a right triangle (`"Yes"`); otherwise `"No"`.
  6. Return the results as a multi-line string. Show the area with two decimal places (`:.2f`).

##### Pure Function Examples:
```python
# Call:
triangle_report(3, 4, 5)
# Returns:
"Sides: 3, 4, 5\nPerimeter: 12\nArea: 6.00\nType: Scalene\nRight Triangle: Yes"

# Call:
triangle_report(5, 8, 5)
# Returns:
"Sides: 5, 8, 5\nPerimeter: 18\nArea: 12.00\nType: Isosceles\nRight Triangle: No"

# Call:
triangle_report(1, 2, 3)
# Returns:
"Error: These sides cannot form a triangle."

# Call:
triangle_report(0, 4, 5)
# Returns:
"Error: Sides must be positive."
```

---

## 5. Exam Rules & Constraints

1. **No Console I/O**: Do not use `input()` or `print()` in any submitted function. Debugging `print()` calls must be removed before you submit.
2. **No Menus**: Do not add a main menu, submenus, or a `main()` loop. The test suite is the only "user" of your code.
3. **Do Not Modify the Tests**: Files in `tests/` must stay unchanged. Your submission is graded against the original copies.
4. **Stubs Must Be Replaced**: Every stub currently raises `NotImplementedError`. Replace each `raise NotImplementedError` with a working implementation.
5. **Run the Tests Early and Often**: Run one part with `pytest tests/test_part1.py` or `pytest tests/test_part2.py`, or one problem with `-k` (for example, `pytest -k search_report`). Use `pytest -v` to see which tests pass and fail.

---

## 6. Testing & Evaluation Criteria

Your exam is scored by the automated tests: each problem earns its points × the share of its tests that pass. The full rubric, including the rules that can set a problem to zero and how Part 1 earn-back works, is in [README.md](README.md#grading-rubric).

| Part | Problems | Points per Problem | Part Total |
|------|----------|--------------------|------------|
| Part 1 (in class) | 1–4 | 10 | 40 |
| Part 2 (take-home) | 5–8 | 15 | 60 |
| **Total** | **8 problems** | | **100** |
