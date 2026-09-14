# Product Requirements Document (PRD)

## Project Title: String Operations & Interactive Menu Application
**Course**: CIS 1713 - Computer Science I  
**Target Audience**: First-Year Programming Students  
**Primary Topic**: Python Input/Output, Formatted Strings, and String Operations  

---

## 1. Executive Summary & Objective

The goal of this assignment is to develop an interactive Command-Line Interface (CLI) application in Python that demonstrates and reinforces student understanding of string manipulation, input/output operations, formatted output (f-strings), and modular application design.

Students will implement a menu-driven application featuring a main menu and four submenus. Each submenu tests specific string concepts with increasing levels of difficulty. All core logic must be written as testable functions within `src/main.py`.

---

## 2. Project Architecture & Structure

Students must follow the provided repository layout:

```text
strings/
├── src/
│   ├── __init__.py
│   └── main.py          # Primary application code, menu loops, & string functions
├── tests/
│   └── test_001.py      # Automated tests using pytest
├── environment.yml
├── pyproject.toml
├── README.md
└── PRD.md
```

### Key Architectural Guidelines:
1. **Separation of Concerns**: Pure logic functions (e.g., string transformations, character counts, validation logic) must be decoupled from interactive console I/O (`input()` / `print()`). Pure functions must take parameters and return values (strings, tuples, or booleans).
2. **Modular Functions**: All code must reside in `src/main.py`, structured into clear, single-purpose functions.
3. **Testability**: Pure logic functions must be testable via `pytest` without triggering interactive prompts.

---

## 3. Main Menu & Submenu Navigation Specifications

The application uses a hierarchical CLI menu structure. The user selects options by typing the corresponding number.

### Main Menu Interface
```text
========================================
   CIS 1713 - String Operations Lab
========================================
1. Basic String Formatting & Info (Level 1)
2. Search, Slice & Count (Level 2)
3. Validation & Parsing (Level 3)
4. Advanced Transformations & Text Encoders (Level 4)
5. Exit Application
========================================
Enter menu choice (1-5): 
```

### Submenu Layouts

#### Submenu 1: Level 1 Options
```text
----------------------------------------
   LEVEL 1: Basic Formatting & Info
----------------------------------------
1. Name & Greeting Formatter
2. Basic String Inspector
3. Return to Main Menu
----------------------------------------
Enter choice (1-3): 
```

#### Submenu 2: Level 2 Options
```text
----------------------------------------
   LEVEL 2: Search, Slice & Count
----------------------------------------
1. Substring Search & Frequency Counter
2. String Slicer & Reverser
3. Return to Main Menu
----------------------------------------
Enter choice (1-3): 
```

#### Submenu 3: Level 3 Options
```text
----------------------------------------
   LEVEL 3: Validation & Parsing
----------------------------------------
1. Strict Palindrome Checker
2. String Format & Content Validator
3. Return to Main Menu
----------------------------------------
Enter choice (1-3): 
```

#### Submenu 4: Level 4 Options
```text
----------------------------------------
   LEVEL 4: Advanced Transformations
----------------------------------------
1. Run-Length Encoder
2. Run-Length Decoder
3. Pig Latin Translator
4. Return to Main Menu
----------------------------------------
Enter choice (1-4): 
```

---

## 4. Detailed Feature Specifications & Example I/O

---

### Level 1: Basic Input/Output & String Formatting (Easy)

#### Feature 1.1: Name & Greeting Formatter
- **Concept**: String cleaning (`.strip()`), case conversions (`.capitalize()`, `.title()`, `.upper()`), and formatted strings (`f-strings`).
- **Function Signature**: `format_greeting(first, last, title)`
- **Parameters**: `first` (str), `last` (str), `title` (str)
- **Return Value**: `str` containing a formatted welcome message.
- **Detailed Logic**:
  1. Strip leading and trailing whitespace from all inputs.
  2. Format `title`, `first`, and `last` into Title Case (or Capitalized).
  3. Create an uppercase version of the full title and name.
  4. Return a formatted string combining the cleaned title and names.

##### Pure Function Examples:
```python
# Call:
format_greeting("  john  ", "doe", "captain")
# Returns:
"Welcome, Captain John Doe! (Uppercase: CAPTAIN JOHN DOE)"

# Call:
format_greeting("dr.", "smith", "  prof  ")
# Returns:
"Welcome, Prof Dr. Smith! (Uppercase: PROF DR. SMITH)"
```

##### Interactive Console Session Example:
```text
--- Name & Greeting Formatter ---
Enter first name:   john  
Enter last name: doe
Enter title/honorific: captain

[Result]
Welcome, Captain John Doe! (Uppercase: CAPTAIN JOHN DOE)
```

---

#### Feature 1.2: Basic String Inspector
- **Concept**: Measuring string length (`len()`), basic indexing (`text[0]`, `text[-1]`), and character counting (`.count()`).
- **Function Signature**: `inspect_string(text)`
- **Parameters**: `text` (str)
- **Return Value**: `str` containing a multi-line formatted summary:
  - Total character length (including spaces)
  - Character length (excluding spaces)
  - First character (or `""` if empty)
  - Last character (or `""` if empty)
  - Total space characters count
- **Detailed Logic**:
  1. Handle empty strings gracefully.
  2. Compute total length with `len(text)`.
  3. Compute spaces count with `text.count(" ")`.
  4. Compute length excluding spaces (`len(text) - text.count(" ")`).
  5. Retrieve `text[0]` and `text[-1]`.
  6. Return a multi-line formatted text string (using f-strings).

##### Pure Function Examples:
```python
# Call:
inspect_string("Hello CIS 1713!")
# Returns:
"Total Length: 15\nLength (no spaces): 13\nFirst Char: H\nLast Char: !\nSpace Count: 2"

# Call:
inspect_string("")
# Returns:
"Total Length: 0\nLength (no spaces): 0\nFirst Char: \nLast Char: \nSpace Count: 0"
```

##### Interactive Console Session Example:
```text
--- Basic String Inspector ---
Enter a sentence or phrase: Hello CIS 1713!

[Inspection Results]
- Total Length (with spaces): 15
- Length (without spaces)   : 13
- First Character           : 'H'
- Last Character            : '!'
- Total Space Characters    : 2
```

---

### Level 2: Search, Slice & Count (Intermediate)

#### Feature 2.1: Substring Search & Frequency Counter
- **Concept**: Finding positions (`.find()`), word splitting (`.split()`), string replacement (`.replace()`), and counting occurrences (`.count()`).
- **Function Signature**: `analyze_substring(text, target)`
- **Parameters**: `text` (str), `target` (str)
- **Return Value**: `str` containing a multi-line analysis text summary:
  - Total word count
  - Occurrences of target term
  - First index of target term (or -1 if not found)
  - Replaced text with target swapped for `"[TARGET]"`
- **Detailed Logic**:
  1. Calculate word count using `len(text.split())`.
  2. Use `.count(target)` to find frequency.
  3. Use `.find(target)` to locate the first occurrence index.
  4. Use `.replace(target, "[TARGET]")` to construct the replaced text.
  5. Format and return these results as a multi-line string.

##### Pure Function Examples:
```python
# Call:
analyze_substring("the quick brown fox jumps over the lazy dog", "the")
# Returns:
"Word Count: 9\nOccurrences: 2\nFirst Index: 0\nReplaced: [TARGET] quick brown fox jumps over [TARGET] lazy dog"

# Call:
analyze_substring("Python programming is fun", "java")
# Returns:
"Word Count: 4\nOccurrences: 0\nFirst Index: -1\nReplaced: Python programming is fun"
```

##### Interactive Console Session Example:
```text
--- Substring Search & Frequency Counter ---
Enter main text: the quick brown fox jumps over the lazy dog
Enter search target: the

[Analysis Output]
- Total Words in Text   : 9
- Occurrences of 'the'  : 2
- First Occurrence Index: 0
- Modified Text Output  : [TARGET] quick brown fox jumps over [TARGET] lazy dog
```

---

#### Feature 2.2: String Slicer & Reverser
- **Concept**: Extended slicing syntax `[start:end:step]`, negative step indexing for reversal (`[::-1]`).
- **Function Signatures**:
  - `reverse_string(text)`
  - `slice_string(text, start, end, step)`
- **Parameters**:
  - `reverse_string`: `text` (str)
  - `slice_string`: `text` (str), `start` (int), `end` (int), `step` (int)
- **Return Value**: `str`

##### Pure Function Examples:
```python
# Call:
reverse_string("Python")
# Returns:
"nohtyP"

# Call:
slice_string("ComputerScience", 0, 8, 1)
# Returns:
"Computer"

# Call:
slice_string("ComputerScience", 0, 15, 2)
# Returns:
"CmuteScne"
```

##### Interactive Console Session Example:
```text
--- String Slicer & Reverser ---
Enter text to slice: ComputerScience
Enter start index: 0
Enter end index: 8
Enter step value: 1

[Slicing Results]
- Original Text   : ComputerScience
- Reversed Text   : ecneicSretupmoC
- Sliced Result   : Computer
```

---

### Level 3: Validation & Parsing (Advanced Intermediate)

#### Feature 3.1: Strict Palindrome Checker
- **Concept**: Sanitizing strings (`.isalnum()`, `.lower()`), string reversal, and equality testing.
- **Function Signature**: `is_palindrome(text)`
- **Parameters**: `text` (str)
- **Return Value**: `bool` (`True` if phrase is palindrome ignoring case/punctuation, `False` otherwise).
- **Detailed Logic**:
  1. Convert `text` to lowercase.
  2. Filter out non-alphanumeric characters (keep only letters and digits).
  3. Compare the cleaned string against its reverse (`cleaned == cleaned[::-1]`).

##### Pure Function Examples:
```python
# Call:
is_palindrome("A man, a plan, a canal: Panama!")
# Returns:
True

# Call:
is_palindrome("No lemon, no melon")
# Returns:
True

# Call:
is_palindrome("Hello World")
# Returns:
False
```

##### Interactive Console Session Example:
```text
--- Strict Palindrome Checker ---
Enter text to evaluate: A man, a plan, a canal: Panama!

[Result]
Cleaned text: "amanaplanacanalpanama"
Reversed text: "amanaplanacanalpanama"
Is Palindrome? True
```

---

#### Feature 3.2: String Format & Content Validator
- **Concept**: String testing methods (`.isdigit()`, `.isalpha()`, `.isalnum()`, `.isspace()`, `.startswith()`, `.endswith()`, `in` operator).
- **Function Signature**: `validate_input_format(text)`
- **Parameters**: `text` (str)
- **Return Value**: `str` containing a multi-line formatted summary of validation checks:
  - Alphabetic letters only (`.isalpha()`)
  - Numeric digits only (`.isdigit()`)
  - Alphanumeric (`.isalnum()`)
  - Whitespace only (`.isspace()`)
  - Valid email format structure check (`"@" in text` and `"." in text`, does not start/end with `"@"` or `"."`)
- **Detailed Logic**:
  1. Test string methods on `text`.
  2. Perform email structure checks with string methods and substring searches.
  3. Format and return results as a multi-line text string.

##### Pure Function Examples:
```python
# Call:
validate_input_format("12345")
# Returns:
"Alphabetic: False\nNumeric: True\nAlphanumeric: True\nWhitespace: False\nEmail Format: False"

# Call:
validate_input_format("student@obu.edu")
# Returns:
"Alphabetic: False\nNumeric: False\nAlphanumeric: False\nWhitespace: False\nEmail Format: True"
```

##### Interactive Console Session Example:
```text
--- String Format & Content Validator ---
Enter string to validate: student@obu.edu

[Validation Analysis]
- Alphabetic Only (.isalpha()): False
- Numeric Digits Only (.isdigit()): False
- Alphanumeric (.isalnum())    : False
- Whitespace Only (.isspace())  : False
- Valid Email Format Structure : True
```

---

### Level 4: Advanced Transformations & Text Encoders (Challenging)

#### Feature 4.1: Run-Length Encoder & Decoder
- **Concept**: Iterative character traversal, state tracking (current character and count), string decoding with numeric parsing.
- **Function Signatures**:
  - `run_length_encode(text)`
  - `run_length_decode(rle_text)`
- **Parameters**:
  - `run_length_encode`: `text` (str)
  - `run_length_decode`: `rle_text` (str)
- **Return Value**: `str`
- **Detailed Logic**:
  - **Encode**: Iterate through characters. Count consecutive identical characters. When a character changes (or string ends), append `"{count}{char}"` to the output string.
  - **Decode**: Parse pairs of count + character (e.g., `"3a"` -> `"aaa"`). Reconstruct original string.

##### Pure Function Examples:
```python
# Call:
run_length_encode("aaabbc")
# Returns:
"3a2b1c"

# Call:
run_length_decode("3a2b1c")
# Returns:
"aaabbc"

# Call:
run_length_encode("WWWWWWBBBWWWWWWWWWWWWBBBWWWWWWWWWWWW")
# Returns:
"6W3B12W3B12W"
```

##### Interactive Console Session Examples:

**Encoding Submenu Action:**
```text
--- Run-Length Encoder ---
Enter plain text to compress: aaabbc

[Encoded Output]
Original Text: aaabbc
Compressed RLE Output: 3a2b1c
```

**Decoding Submenu Action:**
```text
--- Run-Length Decoder ---
Enter RLE compressed string to decode: 4x2y1z

[Decoded Output]
Compressed RLE Input: 4x2y1z
Decoded Plain Text  : xxxxyyz
```

---

#### Feature 4.2: Pig Latin Translator
- **Concept**: Word tokenization (`.split()`), string indexing and slicing, conditional checking for vowels (`'a', 'e', 'i', 'o', 'u'`), string concatenation.
- **Function Signature**: `to_pig_latin(sentence)`
- **Parameters**: `sentence` (str)
- **Return Value**: `str` (the full sentence converted to Pig Latin).
- **Detailed Logic**:
  1. Split sentence into individual words.
  2. For each word:
     - Convert word to lowercase for processing (preserve or standardize punctuation if present).
     - If word starts with a vowel (`a`, `e`, `i`, `o`, `u`), append `"way"` to the word.
     - If word starts with consonant(s), find index of first vowel, slice leading consonants to the end, and append `"ay"`.
  3. Rejoin translated words with spaces.

##### Pure Function Examples:
```python
# Call:
to_pig_latin("apple")
# Returns:
"appleway"

# Call:
to_pig_latin("python programming is awesome")
# Returns:
"ythonpay ogrammingpray isway awesomeway"

# Call:
to_pig_latin("straw thread")
# Returns:
"awstraw eadthray"
```

##### Interactive Console Session Example:
```text
--- Pig Latin Translator ---
Enter sentence to translate: python programming is awesome

[Pig Latin Output]
Original Sentence : python programming is awesome
Translated Output : ythonpay ogrammingpray isway awesomeway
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
- **Slice Index Protection**:
  When requesting start, end, or step integers in Feature 2.2, wrap numeric conversions in error checks to avoid crashing on non-integer input:
  ```text
  Enter start index: five
  [ERROR] Invalid integer provided. Please enter numeric digits only.
  ```

---

## 6. Testing & Evaluation Criteria

Students' submissions will be graded based on:
1. **Functional Correctness (50%)**: All pure functions in `src/main.py` pass automated unit tests in `tests/test_001.py`.
2. **Interactive UI & Menu Flow (25%)**: Submenus operate smoothly without crashing, handling invalid menu selections gracefully.
3. **Code Quality & Modular Structure (15%)**: Clean separation of logic functions vs. console I/O functions.
4. **Documentation & Formatting (10%)**: Proper docstrings for all functions and well-formatted console output.

