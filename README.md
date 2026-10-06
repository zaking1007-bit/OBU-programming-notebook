# OBU Programming Notebook

## CIS 1703 Mid-Term Info
### Setting up Python Environment (Group of code for a task. This is only done one time, in your python directory)
Windows - PowerShell
```
py -m venv cis-1703
cis-1703\Scripts\Activate.ps1
python -m pip install --upgrade
python -m pip install -r requirements.txt
```
Mac - Terminal
```
python3 -m venv cis-1703
source cis-1703/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Activating your environment (when you want to test)
Windows
```
cis-1703\Scripts\Activate.ps1
```
Mac
```
source cis-1703/bin/activate
```

## Running Tests (in your python directory)
```
pytest
```
### On the Mid-Term, there are no Menu Interfaces

# Methods and Basic Input / Output Guide
 
A study guide on writing methods, printing menus, collecting validated user input, and building a menu loop. Examples are in **Python**, where methods are usually called *functions*. The concepts are identical in Java, C#, and most other languages.
 
---
 
## Table of Contents
 
1. [What Is a Method?](#1-what-is-a-method)
2. [Syntax, Naming, and Inputs / Outputs](#2-syntax-naming-and-inputs--outputs)
   - [Syntax](#syntax)
   - [Naming Conventions](#naming-conventions)
   - [Inputs (Parameters) and Outputs (Return Values)](#inputs-parameters-and-outputs-return-values)
3. [Method to Print a Menu](#3-method-to-print-a-menu)
4. [Method to Prompt, Validate, and Confirm User Input](#4-method-to-prompt-validate-and-confirm-user-input)
   - [Checking for Correct / Incorrect Values](#checking-for-correct--incorrect-values)
   - [Confirming the User's Input](#confirming-the-users-input)
   - [Displaying an Error Message](#displaying-an-error-message)
   - [Full Prompt Method](#full-prompt-method)
5. [Calling the Menu in a Loop Until the User Quits](#5-calling-the-menu-in-a-loop-until-the-user-quits)
6. [Complete Working Program](#6-complete-working-program)
7. [Common Mistakes](#7-common-mistakes)
8. [Quick Reference Cheat Sheet](#8-quick-reference-cheat-sheet)
9. [Practice Exercises](#9-practice-exercises)
---
 
## 1. What Is a Method?
 
A **method** is a named, reusable block of code that performs one specific task. You write it once, then *call* it whenever you need that task done.
 
**Why use methods?**
 
| Purpose | Explanation |
|---|---|
| **Reusability** | Write the code once, call it many times. |
| **Organization** | Break a large program into small, understandable pieces. |
| **Readability** | `print_menu()` tells you what happens without reading every line. |
| **Easier debugging** | If the menu looks wrong, you only fix it in one place. |
| **Easier testing** | Small methods can be tested on their own. |
 
> **Analogy:** A method is like a recipe card. The card has a name, a list of ingredients (inputs), steps (the body), and a finished dish (the output). You do not rewrite the recipe every time you cook it. You just say "make the recipe."
 
[Back to top](#table-of-contents)
 
---
 
## 2. Syntax, Naming, and Inputs / Outputs
 
### Syntax
 
```python
def method_name(parameter1, parameter2):
    """Optional docstring: describes what the method does."""
    # body: the code that runs when the method is called
    result = parameter1 + parameter2
    return result          # sends a value back to the caller
```
 
| Part | Meaning |
|---|---|
| `def` | Keyword that says "I am defining a method." |
| `method_name` | The name you use to call it. |
| `(parameter1, parameter2)` | The inputs the method accepts (can be empty `()`). |
| `:` | Required colon that starts the body. |
| Indented body | Everything indented underneath belongs to the method. |
| `return` | Sends a value back to whoever called the method (optional). |
 
**Calling a method:**
 
```python
total = method_name(3, 4)   # 3 and 4 are the arguments
print(total)                # 7
```
 
### Naming Conventions
 
| Language | Convention | Example |
|---|---|---|
| Python | `snake_case` | `print_menu`, `get_user_choice` |
| Java / C# | `camelCase` (Java) or `PascalCase` (C#) | `printMenu`, `PrintMenu` |
 
**Good naming rules:**
 
- Start with a **verb**, since methods *do* things: `print_menu`, `get_age`, `calculate_total`.
- Be **descriptive**: `get_menu_choice` is better than `gmc` or `doStuff`.
- No spaces, no special characters, and do not start with a number.
- Do not reuse built-in names like `print`, `input`, or `list`.
- Methods that return `True` / `False` often start with `is_` or `has_`: `is_valid_choice`.
### Inputs (Parameters) and Outputs (Return Values)
 
| Term | Definition |
|---|---|
| **Parameter** | A variable in the method *definition* that receives an input. |
| **Argument** | The actual value you pass in when you *call* the method. |
| **Return value** | The output the method sends back to the caller. |
 
There are four common combinations:
 
```python
# 1. No input, no output
def say_hello():
    print("Hello!")
 
# 2. Input, no output
def greet(name):
    print(f"Hello, {name}!")
 
# 3. No input, output
def get_pi():
    return 3.14159
 
# 4. Input AND output
def add(a, b):
    return a + b
```
 
> **Important:** `print()` and `return` are **not** the same.
> `print()` *shows* something on the screen. `return` *hands a value back* to the code that called the method so it can be stored and used.
 
[Back to top](#table-of-contents)
 
---
 
## 3. Method to Print a Menu
 
**Goal:** Display a list of options to the user. This method only *displays*. It takes no input and returns nothing.
 
```python
def print_menu():
    """Prints the main menu options to the screen."""
    print("\n==============================")
    print("          MAIN MENU           ")
    print("==============================")
    print("1. Say hello")
    print("2. Add two numbers")
    print("3. Show the current time")
    print("4. Quit")
    print("==============================")
```
 
**How it works:**
 
| Line | What it does |
|---|---|
| `def print_menu():` | Defines a method with **no parameters**. |
| `print("\n====...")` | `\n` adds a blank line before the menu for readability. |
| `print("1. Say hello")` | Each option gets a number so the user knows what to type. |
| *(no `return`)* | The method only displays text, so it returns nothing (`None`). |
 
**Calling it:**
 
```python
print_menu()
```
 
**Sample output:**
 
```
==============================
          MAIN MENU           
==============================
1. Say hello
2. Add two numbers
3. Show the current time
4. Quit
==============================
```
 
**Design tip:** Keep the menu *display* separate from the code that *collects* the choice. Each method should do one job.
 
[Back to top](#table-of-contents)
 
---
 
## 4. Method to Prompt, Validate, and Confirm User Input
 
**Goal:** Ask the user for a value, make sure it is valid, confirm it, and return it to the caller.
 
### Checking for Correct / Incorrect Values
 
User input from `input()` is always a **string**. You must:
 
1. **Convert** it to the type you need (such as `int`).
2. **Check** that the conversion worked.
3. **Check** that the value is in the allowed range.
```python
try:
    choice = int(user_text)      # Step 1 and 2: conversion might fail
except ValueError:
    print("That is not a number.")
else:
    if 1 <= choice <= 4:         # Step 3: range check
        print("Valid!")
    else:
        print("Out of range.")
```
 
| Error type | Example input | How to detect it |
|---|---|---|
| Wrong type | `"abc"` or `""` | `int()` raises `ValueError` |
| Out of range | `9` when only 1 to 4 are allowed | `if not (low <= value <= high)` |
 
### Confirming the User's Input
 
After a valid entry, repeat it back and ask the user to confirm. This prevents typos from causing mistakes.
 
```python
answer = input(f"You entered {choice}. Is this correct? (y/n): ").strip().lower()
if answer == "y":
    return choice
```
 
### Displaying an Error Message
 
Tell the user **what went wrong** and **what is allowed**, then ask again.
 
```python
print(f"Invalid entry. Please enter a number between {low} and {high}.")
```
 
### Full Prompt Method
 
```python
def get_int_in_range(prompt, low, high):
    """
    Prompts the user for an integer between low and high (inclusive).
    Validates the entry, confirms it, and returns it.
 
    Inputs:
        prompt (str): the message shown to the user
        low (int):    smallest allowed value
        high (int):   largest allowed value
    Output:
        int: a validated, confirmed integer
    """
    while True:                                    # repeat until we return
        user_text = input(prompt).strip()          # collect input
 
        # 1. Check the type
        try:
            value = int(user_text)
        except ValueError:
            print(f"Error: '{user_text}' is not a whole number.")
            continue                               # go back to the top of the loop
 
        # 2. Check the range
        if value < low or value > high:
            print(f"Error: {value} is out of range. Enter {low} to {high}.")
            continue
 
        # 3. Confirm the entry
        answer = input(f"You entered {value}. Is this correct? (y/n): ").strip().lower()
        if answer == "y":
            return value                           # valid AND confirmed: send it back
        print("Okay, let's try again.")
```
 
**How it works, step by step:**
 
| Step | Code | Purpose |
|---|---|---|
| 1 | `while True:` | Loops forever until a `return` ends it. |
| 2 | `input(prompt).strip()` | Gets the text and removes extra spaces. |
| 3 | `try / except ValueError` | Catches non-numeric input without crashing. |
| 4 | `continue` | Skips the rest of the loop and asks again. |
| 5 | Range `if` check | Rejects numbers outside `low` to `high`. |
| 6 | Confirmation `input` | Lets the user fix mistakes. |
| 7 | `return value` | Exits the loop and hands the value to the caller. |
 
**Sample run:**
 
```
Enter your choice (1-4): abc
Error: 'abc' is not a whole number.
Enter your choice (1-4): 9
Error: 9 is out of range. Enter 1 to 4.
Enter your choice (1-4): 2
You entered 2. Is this correct? (y/n): y
```
 
[Back to top](#table-of-contents)
 
---
 
## 5. Calling the Menu in a Loop Until the User Quits
 
**Goal:** Show the menu, get the user's choice, do the action, and **repeat until the user picks the terminating option** (Quit).
 
**The pattern:**
 
```
repeat:
    print the menu
    get the user's choice
    do what the choice says
until the choice is "Quit"
```
 
**The code:**
 
```python
QUIT_OPTION = 4        # constant: the "terminating" option
 
def main():
    choice = 0                                     # starting value (not the quit value)
 
    while choice != QUIT_OPTION:                   # keep going until Quit
        print_menu()                               # call the menu method
        choice = get_int_in_range("Enter your choice (1-4): ", 1, 4)
 
        if choice == 1:
            print("Hello! Nice to meet you.")
        elif choice == 2:
            a = get_int_in_range("First number (1-100): ", 1, 100)
            b = get_int_in_range("Second number (1-100): ", 1, 100)
            print(f"{a} + {b} = {a + b}")
        elif choice == 3:
            from datetime import datetime
            print("Current time:", datetime.now().strftime("%I:%M %p"))
        elif choice == QUIT_OPTION:
            print("Goodbye!")
 
main()
```
 
**How it works:**
 
| Piece | Explanation |
|---|---|
| `QUIT_OPTION = 4` | A named constant is clearer than a "magic number" `4` scattered in the code. |
| `choice = 0` | Initializes the variable so the `while` condition can be checked the first time. |
| `while choice != QUIT_OPTION:` | The loop runs as long as the user has **not** chosen Quit. |
| `print_menu()` | Called every time through the loop so the menu reappears. |
| `get_int_in_range(...)` | Validates the choice, so the `if / elif` chain only sees values 1 to 4. |
| `if / elif` chain | Decides what to do for each option. |
| Choosing 4 | Prints "Goodbye!", then the `while` condition is `False` and the loop ends. |
 
[Back to top](#table-of-contents)
 
---
 
## 6. Complete Working Program
 
Copy this into a file such as `menu_program.py` and run it.
 
```python
from datetime import datetime
 
QUIT_OPTION = 4
 
 
def print_menu():
    """Prints the main menu options to the screen."""
    print("\n==============================")
    print("          MAIN MENU           ")
    print("==============================")
    print("1. Say hello")
    print("2. Add two numbers")
    print("3. Show the current time")
    print("4. Quit")
    print("==============================")
 
 
def get_int_in_range(prompt, low, high):
    """
    Prompts for an integer between low and high (inclusive),
    validates it, confirms it, and returns it.
    """
    while True:
        user_text = input(prompt).strip()
 
        try:
            value = int(user_text)
        except ValueError:
            print(f"Error: '{user_text}' is not a whole number.")
            continue
 
        if value < low or value > high:
            print(f"Error: {value} is out of range. Enter {low} to {high}.")
            continue
 
        answer = input(f"You entered {value}. Is this correct? (y/n): ").strip().lower()
        if answer == "y":
            return value
        print("Okay, let's try again.")
 
 
def main():
    choice = 0
 
    while choice != QUIT_OPTION:
        print_menu()
        choice = get_int_in_range("Enter your choice (1-4): ", 1, 4)
 
        if choice == 1:
            print("Hello! Nice to meet you.")
        elif choice == 2:
            a = get_int_in_range("First number (1-100): ", 1, 100)
            b = get_int_in_range("Second number (1-100): ", 1, 100)
            print(f"{a} + {b} = {a + b}")
        elif choice == 3:
            print("Current time:", datetime.now().strftime("%I:%M %p"))
        elif choice == QUIT_OPTION:
            print("Goodbye!")
 
 
if __name__ == "__main__":
    main()
```
 
> `if __name__ == "__main__":` makes `main()` run only when you execute the file directly, not when another file imports it. It is a standard Python best practice.
 
[Back to top](#table-of-contents)
 
---
 
## 7. Common Mistakes
 
| Mistake | Problem | Fix |
|---|---|---|
| Using `print()` instead of `return` | The value is shown but cannot be stored or reused. | Use `return` to send values back. |
| Forgetting to call the method | Defining a method does not run it. | Add `print_menu()` where you need it. |
| Not converting `input()` | `"4" != 4` because input is a string. | Use `int(input(...))` inside `try / except`. |
| No `try / except` | Typing letters crashes the program. | Catch `ValueError`. |
| Menu printed outside the loop | The menu shows only once. | Call `print_menu()` *inside* the `while` loop. |
| Quit value never checked | Infinite loop. | Make sure the loop condition tests the quit option. |
| Wrong indentation | Code falls outside the method or loop. | Keep the body consistently indented (4 spaces). |
| Magic numbers | Hard to read and change. | Use named constants such as `QUIT_OPTION`. |
 
[Back to top](#table-of-contents)
 
---
 
## 8. Quick Reference Cheat Sheet
 
```python
# Define
def method_name(param1, param2):
    return param1 + param2
 
# Call
result = method_name(1, 2)
 
# Print menu (no input, no output)
def print_menu():
    print("1. Option")
 
# Validated input pattern
while True:
    text = input("Prompt: ").strip()
    try:
        value = int(text)
    except ValueError:
        print("Error message")
        continue
    if not (low <= value <= high):
        print("Range error message")
        continue
    if input("Confirm? (y/n): ").lower() == "y":
        return value
 
# Menu loop pattern
choice = 0
while choice != QUIT_OPTION:
    print_menu()
    choice = get_choice()
    # handle choice with if / elif
```
 
[Back to top](#table-of-contents)
 
---
 
## 9. Practice Exercises
 
1. **Easy:** Write `print_greeting(name)` that prints a personalized greeting.
2. **Easy:** Write `square(n)` that *returns* `n * n`. Call it and print the result.
3. **Medium:** Write `get_yes_no(prompt)` that keeps asking until the user enters `y` or `n`, then returns `True` or `False`.
4. **Medium:** Modify `get_int_in_range` so the confirmation step is optional using a parameter such as `confirm=True`.
5. **Challenge:** Add a menu option that asks for a temperature in Fahrenheit and prints the Celsius value, with full validation.
6. **Challenge:** Rewrite the program in Java using `Scanner`, `static` methods, and a `do...while` loop.
[Back to top](#table-of-contents)
