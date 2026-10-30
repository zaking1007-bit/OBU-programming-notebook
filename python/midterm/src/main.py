"""CIS 1703 - Midterm Exam (Form A): Strings & Arithmetic.

Every function in this file is a pure function: it takes parameters and
returns a value. No function may call input() or print(), and there is no
interactive menu. All functions are graded by the pytest suite in tests/.

Part 1 (in class): Problems 1-4.
Part 2 (take-home): Problems 5-8.
"""

import math


# The letters on phone keys 2 through 9, in order (Problem 7).
KEYPAD = ("abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz")

# Kilometers in one mile (Problem 4).
KM_PER_MILE = 1.609344


# ---------------------------------------------------------------------------
# Part 1 (in class): Problems 1-4
# ---------------------------------------------------------------------------

def format_name_tag(first, last, role):
    """Build a cleaned, formatted name tag string.

    Args:
        first (str): First name (may contain extra whitespace or odd casing).
        last (str): Last name (may contain extra whitespace or odd casing).
        role (str): Job title or role (may be several words).

    Returns:
        str: A one-line name tag, or an error message if the first or last
        name is blank.
    """
    first = first.strip().capitalize()
    last = last.strip().capitalize()
    role = role.strip().title()

    if first == "":
        return "Error: First and last name are required."
    if last == "":
        return "Error: First and last name are required."

    first_initial = first[0]
    last_initial = last[0]

    return f"Name Tag: {first} {last} | Role: {role} | Initials: {first_initial}.{last_initial}."


def inspect_integer(num):
    """Return a multi-line summary of an integer's properties.

    Args:
        num (int): The integer to inspect.

    Returns:
        str: Multi-line string reporting value, sign, parity, last digit,
        whether it is a multiple of 3, and its cube.
    """
    last_digit = abs(num) % 10
    cube = num * num * num

    if num < 0:
        sign = "Negative"
    elif num > 0:
        sign = "Positive"
    else:
        sign = "Zero"

    if num % 3 == 0:
        mult_3 = True 
    else:
        mult_3 = False

    if num % 2 == 0:
        parity = "Even"
    else: 
        parity = "Odd"

    return f"Value: {num}\nSign: {sign}\nParity: {parity}\nLast Digit: {last_digit}\nMultiple of 3: {mult_3}\nCubed: {cube}"



def search_report(text, target):
    """Report where and how often target appears in text.

    Args:
        text (str): The text to search.
        target (str): The substring to look for (case-sensitive).

    Returns:
        str: Multi-line report of character count, occurrences, last index,
        whether text starts with target, and text with every occurrence of
        target uppercased; or an error message if target is empty.
    """

    if target == "":
        return "Error: Search target cannot be empty."

    char_count = len(text)
    occurrences = text.count(target)
    last_index = text.rfind(target)
    highlighted = text.replace(target, target.upper())
    start_target = text.startswith(target)

    return (f"Character Count: {char_count}\n"
        f"Occurrences: {occurrences}\n"
        f"Last Index: {last_index}\n"
        f"Starts With Target: {start_target}\n"
        f"Highlighted: {highlighted}")


def miles_to_kilometers(miles):
    """Convert miles to kilometers.

    Args:
        miles (int | float): Distance in miles.

    Returns:
        float: Distance in kilometers, rounded to 2 decimals.
    """

    return (round(miles * 1.609344, 2))


def kilometers_to_miles(km):
    """Convert kilometers to miles.

    Args:
        km (int | float): Distance in kilometers.

    Returns:
        float: Distance in miles, rounded to 2 decimals.
    """

    return round(km / 1.609344, 2)


# ---------------------------------------------------------------------------
# Part 2 (take-home): Problems 5-8
# ---------------------------------------------------------------------------

def is_anagram(text1, text2):
    """Return True if two phrases are anagrams, ignoring case and punctuation.

    Args:
        text1 (str): The first phrase.
        text2 (str): The second phrase.

    Returns:
        bool: True if the letters and digits of text1 can be rearranged to
        form those of text2; False otherwise (including when either phrase
        has no letters or digits).
    """
    text1 = text1.lower()
    text2 = text2.lower()

    cleaned_1 = ""
    cleaned_2 = ""

    for char in text1:
        if char.isalnum():
            cleaned_1 = cleaned_1 + char

    for char in text2:
        if char.isalnum():
            cleaned_2 = cleaned_2 + char

    if cleaned_1 == "":
        return False
    elif len(cleaned_1) != len(cleaned_2):
        return False

    for char in cleaned_1:
        if cleaned_1.count(char) != cleaned_2.count(char):
            return False
    return True

        
def split_bill(subtotal, tip_percent, people):
    """Compute tip, total, and each person's share of a restaurant bill.

    Args:
        subtotal (int | float): The bill before tip, in dollars.
        tip_percent (int | float): The tip as a percentage (e.g. 20 for 20%).
        people (int): How many people are splitting the bill.

    Returns:
        str: Multi-line summary with money shown to 2 decimals and the
        per-person share rounded up to a whole dollar, or an error message
        if people is less than 1.
    """
    if people < 1:
        return "Error: Number of people must be at least 1."

    tip = subtotal * tip_percent / 100 
    total = subtotal + tip
    per_person = total / people
    per_person_rounded_up = math.ceil(per_person)

    return f"Subtotal: ${subtotal:.2f}\nTip ({tip_percent}%): ${tip:.2f}\nTotal: ${total:.2f}\nPer Person: ${per_person:.2f}\nPer Person (rounded up): ${per_person_rounded_up}"

    
def encode_multitap(text):
    """Encode text as phone-keypad multi-tap presses.

    Args:
        text (str): Words made of letters, separated by spaces.

    Returns:
        str: One group of key presses per letter, separated by spaces, with
        a "0" group between words (e.g. "Hi there" ->
        "44 444 0 8 44 33 777 33").
    """
    words = text.split()

    if words == []:
        return ""

    result = []

    for word_num in range(len(words)):
        word = words[word_num].lower()

        for letter in word:
            keys = ("abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz")

            for i in range(len(keys)):
                if letter in keys[i]:
                    digit = str(i + 2)
                    presses = keys[i].find(letter) + 1
                    result.append(digit * presses)
                    break

        if word_num != len(words) - 1:
            result.append("0")

    return " ".join(result)


def decode_multitap(code):
    """Reverse encode_multitap: turn each group of key presses into a letter.

    Args:
        code (str): Groups of key presses separated by spaces, with "0"
            between words.

    Returns:
        str: The decoded lowercase words separated by single spaces, or an
        error message if any group is not a valid run of key presses.
    """
    groups = code.split()

    if groups == []:
        return ""

    answer = ""

    for group in groups:
        if group == "0":
            answer += " "
        else:
            if not group.isdigit():
                return "Error: Invalid code."

            first_digit = group[0]

            if first_digit < "2" or first_digit > "9":
                return "Error: Invalid code."

            for digit in group:
                if digit != first_digit:
                    return "Error: Invalid code."

            keys = ("abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz")
            key_index = int(first_digit) - 2
            letters = keys[key_index]

            if len(group) > len(letters):
                return "Error: Invalid code."

            answer += letters[len(group) - 1]

    return answer


def mask_card(num):

    cleaned = "" 

    for ch in num:
        if ch == "-":
            cleaned = cleaned + ch
            continue
        elif ch.isdigit():
            ch = "*"
            cleaned = cleaned + "*"

    return cleaned



def triangle_report(a, b, c):
    """Describe the triangle with side lengths a, b, and c.

    Args:
        a (int): Length of the first side.
        b (int): Length of the second side.
        c (int): Length of the third side.

    Returns:
        str: Multi-line report of the sides, perimeter, area (Heron's
        formula, two decimal places), type (Equilateral, Isosceles, or
        Scalene), and whether it is a right triangle; or an error message
        if a side is not positive or the sides cannot form a triangle.
    """
    if a <= 0 or b <= 0 or c <= 0:
        return "Error: Sides must be positive."

    if a + b <= c or a + c <= b or b + c <= a:
        return "Error: These sides cannot form a triangle."

    perimeter = a + b + c

    s = perimeter / 2
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))

    if a == b and b == c:
        triangle_type = "Equilateral"
    elif a == b or a == c or b == c:
        triangle_type = "Isosceles"
    else:
        triangle_type = "Scalene"

    longest = max(a, b, c)
    total = a + b + c
    shortest = min(a, b, c)
    middle = total - longest - shortest

    if shortest ** 2 + middle ** 2 == longest ** 2:
        right_triangle = "Yes"
    else:
        right_triangle = "No"

    return f"Sides: {a}, {b}, {c}\nPerimeter: {perimeter}\nArea: {area:.2f}\nType: {triangle_type}\nRight Triangle: {right_triangle}"
