# Product Requirements Document (PRD)

## Project Title: Arithmetic Operations & Interactive Menu Application
**Course**: CIS 1713 - Computer Science I
**Target Audience**: First-Year Programming Students
**Primary Topic**: Python Arithmetic Operators, Numeric Types, and Input/Output

---

## 1. Executive Summary & Objective

The goal of this assignment is to develop an interactive Command-Line Interface (CLI) application in Python that demonstrates and reinforces student understanding of arithmetic operators, numeric type conversion, operator precedence, rounding, and modular application design.

Students will implement a menu-driven application featuring a main menu and four submenus. Each submenu tests specific arithmetic concepts with increasing levels of difficulty. All core logic must be written as testable functions within `src/main.py`.

This assignment does **not** require lists or dictionaries. All computations should be performed using individual numeric variables (`int`/`float`), arithmetic operators, and built-in functions such as `round()`, `abs()`, and the `math` module.

---

## 2. Project Architecture & Structure

Students must follow the provided repository layout:

```text
arithmetic/
├── src/
│   ├── __init__.py
│   └── main.py          # Primary application code, menu loops, & arithmetic functions
├── tests/
│   └── test_001.py      # Automated tests using pytest
├── environment.yml
├── pyproject.toml
├── README.md
└── PRD.md
```

### Key Architectural Guidelines:
1. **Separation of Concerns**: Pure logic functions (e.g., calculations, conversions, validation logic) must be decoupled from interactive console I/O (`input()` / `print()`). Pure functions must take parameters and return values (numbers, strings, or booleans).
2. **Modular Functions**: All code must reside in `src/main.py`, structured into clear, single-purpose functions.
3. **Testability**: Pure logic functions must be testable via `pytest` without triggering interactive prompts.

---

## 3. Main Menu & Submenu Navigation Specifications

The application uses a hierarchical CLI menu structure. The user selects options by typing the corresponding number.

### Main Menu Interface
```text
========================================
   CIS 1713 - Arithmetic Operations Lab
========================================
1. Basic Arithmetic & Formatted Output (Level 1)
2. Expressions & Precedence (Level 2)
3. Divisibility, Modulus & Rounding (Level 3)
4. Advanced Numeric Problems (Level 4)
5. Exit Application
========================================
Enter menu choice (1-5): 
```

### Submenu Layouts

#### Submenu 1: Level 1 Options
```text
----------------------------------------
   LEVEL 1: Basic Arithmetic & Formatting
----------------------------------------
1. Simple Four-Function Calculator
2. Number Inspector
3. Return to Main Menu
----------------------------------------
Enter choice (1-3): 
```

#### Submenu 2: Level 2 Options
```text
----------------------------------------
   LEVEL 2: Expressions & Precedence
----------------------------------------
1. Order of Operations Evaluator
2. Temperature Converter
3. Return to Main Menu
----------------------------------------
Enter choice (1-3): 
```

#### Submenu 3: Level 3 Options
```text
----------------------------------------
   LEVEL 3: Divisibility, Modulus & Rounding
----------------------------------------
1. Divisibility & Remainder Analyzer
2. Rounding & Precision Formatter
3. Return to Main Menu
----------------------------------------
Enter choice (1-3): 
```

#### Submenu 4: Level 4 Options
```text
----------------------------------------
   LEVEL 4: Advanced Numeric Problems
----------------------------------------
1. GCD Calculator
2. LCM Calculator
3. Quadratic Equation Solver
4. Kepler's Third Law: Planetary Motion Calculator
5. Return to Main Menu
----------------------------------------
Enter choice (1-5): 
```

---

## 4. Detailed Feature Specifications & Example I/O

---

### Level 1: Basic Arithmetic & Formatted Output (Easy)

#### Feature 1.1: Simple Four-Function Calculator
- **Concept**: Arithmetic operators (`+`, `-`, `*`, `/`), input casting (`float()`), formatted strings (`f-strings`), guarding against division by zero.
- **Function Signature**: `calculate(num1, num2, operator)`
- **Parameters**: `num1` (int or float), `num2` (int or float), `operator` (str: one of `"+"`, `"-"`, `"*"`, `"/"`)
- **Return Value**: `str` containing a formatted equation and result, or an error message.
- **Detailed Logic**:
  1. If `operator` is `"/"` and `num2` is `0`, return `"Error: Division by zero is not allowed."`.
  2. If `operator` is not one of `"+"`, `"-"`, `"*"`, `"/"`, return `"Error: Invalid operator. Please use +, -, *, or /."`.
  3. Otherwise, perform the corresponding operation and return a formatted equation string.

##### Pure Function Examples:
```python
# Call:
calculate(10, 5, "+")
# Returns:
"10 + 5 = 15"

# Call:
calculate(10, 4, "/")
# Returns:
"10 / 4 = 2.5"

# Call:
calculate(10, 0, "/")
# Returns:
"Error: Division by zero is not allowed."

# Call:
calculate(10, 5, "%")
# Returns:
"Error: Invalid operator. Please use +, -, *, or /."
```

##### Interactive Console Session Example:
```text
--- Simple Four-Function Calculator ---
Enter the first number: 10
Enter an operator (+, -, *, /): /
Enter the second number: 4

[Result]
10 / 4 = 2.5
```

---

#### Feature 1.2: Number Inspector
- **Concept**: Type casting (`int()`, `float()`), sign checking, modulus (`%`) for even/odd, `abs()`, exponentiation (`**`).
- **Function Signature**: `inspect_number(num)`
- **Parameters**: `num` (int or float)
- **Return Value**: `str` containing a multi-line formatted summary:
  - Original value
  - Sign (`Positive`, `Negative`, or `Zero`)
  - Parity (`Even` or `Odd`, based on `num % 2 == 0`)
  - Absolute value
  - Squared value
- **Detailed Logic**:
  1. Determine sign using comparison operators.
  2. Determine parity using `num % 2 == 0`.
  3. Compute `abs(num)` and `num ** 2`.
  4. Return a multi-line formatted text string (using f-strings).

##### Pure Function Examples:
```python
# Call:
inspect_number(-7)
# Returns:
"Value: -7\nSign: Negative\nParity: Odd\nAbsolute Value: 7\nSquared: 49"

# Call:
inspect_number(0)
# Returns:
"Value: 0\nSign: Zero\nParity: Even\nAbsolute Value: 0\nSquared: 0"
```

##### Interactive Console Session Example:
```text
--- Number Inspector ---
Enter a number: -7

[Inspection Results]
- Value          : -7
- Sign           : Negative
- Parity         : Odd
- Absolute Value : 7
- Squared        : 49
```

---

### Level 2: Expressions & Precedence (Intermediate)

#### Feature 2.1: Order of Operations Evaluator
- **Concept**: Operator precedence (PEMDAS), exponentiation (`**`), multi-step arithmetic, formatted strings showing intermediate steps.
- **Function Signature**: `evaluate_expression(a, b, c)`
- **Parameters**: `a` (int or float), `b` (int or float), `c` (int or float)
- **Return Value**: `str` containing a multi-line breakdown of evaluating `a + b * c ** 2`.
- **Detailed Logic**:
  1. Compute `step1 = c ** 2`.
  2. Compute `step2 = b * step1`.
  3. Compute `step3 = a + step2`.
  4. Return a multi-line formatted string showing each step and the final result.

##### Pure Function Examples:
```python
# Call:
evaluate_expression(2, 3, 4)
# Returns:
"Expression: 2 + 3 * 4 ** 2\nStep 1 (Exponent 4**2): 16\nStep 2 (Multiply 3*16): 48\nStep 3 (Add 2+48): 50\nFinal Result: 50"

# Call:
evaluate_expression(5, 2, 3)
# Returns:
"Expression: 5 + 2 * 3 ** 2\nStep 1 (Exponent 3**2): 9\nStep 2 (Multiply 2*9): 18\nStep 3 (Add 5+18): 23\nFinal Result: 23"
```

##### Interactive Console Session Example:
```text
--- Order of Operations Evaluator ---
Enter value for a: 2
Enter value for b: 3
Enter value for c: 4

[Evaluation Breakdown]
Expression: 2 + 3 * 4 ** 2
Step 1 (Exponent 4**2): 16
Step 2 (Multiply 3*16): 48
Step 3 (Add 2+48): 50
Final Result: 50
```

---

#### Feature 2.2: Temperature Converter
- **Concept**: Formula application with float arithmetic, `round()` for precision.
- **Function Signatures**:
  - `fahrenheit_to_celsius(f)`
  - `celsius_to_fahrenheit(c)`
- **Parameters**:
  - `fahrenheit_to_celsius`: `f` (int or float)
  - `celsius_to_fahrenheit`: `c` (int or float)
- **Return Value**: `float` rounded to 2 decimal places.
- **Detailed Logic**:
  - `fahrenheit_to_celsius`: `round((f - 32) * 5 / 9, 2)`
  - `celsius_to_fahrenheit`: `round(c * 9 / 5 + 32, 2)`

##### Pure Function Examples:
```python
# Call:
fahrenheit_to_celsius(98.6)
# Returns:
37.0

# Call:
fahrenheit_to_celsius(100)
# Returns:
37.78

# Call:
celsius_to_fahrenheit(37)
# Returns:
98.6

# Call:
celsius_to_fahrenheit(0)
# Returns:
32.0
```

##### Interactive Console Session Example:
```text
--- Temperature Converter ---
Convert (F)ahrenheit to Celsius or (C)elsius to Fahrenheit? f
Enter the temperature in Fahrenheit: 98.6

[Conversion Result]
98.6°F = 37.0°C
```

---

### Level 3: Divisibility, Modulus & Rounding (Advanced Intermediate)

#### Feature 3.1: Divisibility & Remainder Analyzer
- **Concept**: Floor division (`//`), modulus (`%`), divisibility testing, guarding against division by zero.
- **Function Signature**: `analyze_divisibility(num, divisor)`
- **Parameters**: `num` (int), `divisor` (int)
- **Return Value**: `str` containing a multi-line summary, or an error message if `divisor` is `0`.
- **Detailed Logic**:
  1. If `divisor` is `0`, return `"Error: Cannot divide by zero."`.
  2. Compute `quotient = num // divisor`.
  3. Compute `remainder = num % divisor`.
  4. Determine `evenly_divisible = (remainder == 0)`.
  5. Return a multi-line formatted string.

##### Pure Function Examples:
```python
# Call:
analyze_divisibility(17, 5)
# Returns:
"Quotient: 3\nRemainder: 2\nEvenly Divisible: False"

# Call:
analyze_divisibility(20, 4)
# Returns:
"Quotient: 5\nRemainder: 0\nEvenly Divisible: True"

# Call:
analyze_divisibility(10, 0)
# Returns:
"Error: Cannot divide by zero."
```

##### Interactive Console Session Example:
```text
--- Divisibility & Remainder Analyzer ---
Enter a number: 17
Enter a divisor: 5

[Analysis Results]
- Quotient        : 3
- Remainder       : 2
- Evenly Divisible: False
```

---

#### Feature 3.2: Rounding & Precision Formatter
- **Concept**: `round()` with a precision argument, `math.floor()`, `math.ceil()`.
- **Function Signature**: `round_and_format(value, decimals)`
- **Parameters**: `value` (float), `decimals` (int)
- **Return Value**: `str` containing a multi-line summary:
  - Original value
  - Value rounded to `decimals` places
  - Floor value (`math.floor()`)
  - Ceiling value (`math.ceil()`)
- **Detailed Logic**:
  1. Import the `math` module.
  2. Compute `rounded = round(value, decimals)`.
  3. Compute `floor_value = math.floor(value)` and `ceiling_value = math.ceil(value)`.
  4. Return a multi-line formatted string.

##### Pure Function Examples:
```python
# Call:
round_and_format(7.5678, 2)
# Returns:
"Original Value: 7.5678\nRounded (2 decimals): 7.57\nFloor Value: 7\nCeiling Value: 8"

# Call:
round_and_format(3.14159, 0)
# Returns:
"Original Value: 3.14159\nRounded (0 decimals): 3.0\nFloor Value: 3\nCeiling Value: 4"
```

##### Interactive Console Session Example:
```text
--- Rounding & Precision Formatter ---
Enter a decimal value: 7.5678
Enter number of decimal places: 2

[Formatting Results]
- Original Value      : 7.5678
- Rounded (2 decimals): 7.57
- Floor Value         : 7
- Ceiling Value       : 8
```

---

### Level 4: Advanced Numeric Problems (Challenging)

#### Feature 4.1: GCD Calculator
- **Concept**: The Euclidean algorithm, `while` loops, modulus (`%`), variable reassignment.
- **Function Signature**: `calculate_gcd(a, b)`
- **Parameters**: `a` (int), `b` (int)
- **Return Value**: `int` — the greatest common divisor of `a` and `b`.
- **Detailed Logic**:
  1. Repeatedly apply `a, b = b, a % b` inside a `while b != 0:` loop.
  2. Return `a` once `b` reaches `0`.

##### Pure Function Examples:
```python
# Call:
calculate_gcd(48, 18)
# Returns:
6

# Call:
calculate_gcd(17, 5)
# Returns:
1
```

##### Interactive Console Session Example:
```text
--- GCD Calculator ---
Enter the first integer: 48
Enter the second integer: 18

[Result]
GCD of 48 and 18 is 6
```

---

#### Feature 4.2: LCM Calculator
- **Concept**: Relationship between GCD and LCM, integer division (`//`), function reuse.
- **Function Signature**: `calculate_lcm(a, b)`
- **Parameters**: `a` (int), `b` (int)
- **Return Value**: `int` — the least common multiple of `a` and `b`.
- **Detailed Logic**:
  1. Compute the GCD of `a` and `b` (may call `calculate_gcd(a, b)`).
  2. Return `abs(a * b) // gcd`.

##### Pure Function Examples:
```python
# Call:
calculate_lcm(4, 6)
# Returns:
12

# Call:
calculate_lcm(21, 6)
# Returns:
42
```

##### Interactive Console Session Example:
```text
--- LCM Calculator ---
Enter the first integer: 4
Enter the second integer: 6

[Result]
LCM of 4 and 6 is 12
```

---

#### Feature 4.3: Quadratic Equation Solver
- **Concept**: The quadratic formula, `math.sqrt()`, conditional branching on the discriminant, `round()`.
- **Function Signature**: `solve_quadratic(a, b, c)`
- **Parameters**: `a` (float, nonzero), `b` (float), `c` (float)
- **Return Value**: `str` containing the discriminant and the root(s), or a message stating no real roots exist.
- **Detailed Logic**:
  1. Compute `discriminant = b ** 2 - 4 * a * c`.
  2. If `discriminant > 0`: compute two real roots using `(-b ± math.sqrt(discriminant)) / (2 * a)`, each rounded to 2 decimals.
  3. If `discriminant == 0`: compute the single repeated root `-b / (2 * a)`, rounded to 2 decimals.
  4. If `discriminant < 0`: return a message indicating no real roots exist.

##### Pure Function Examples:
```python
# Call:
solve_quadratic(1, -3, 2)
# Returns:
"Discriminant: 1\nRoot 1: 2.0\nRoot 2: 1.0"

# Call:
solve_quadratic(1, 2, 1)
# Returns:
"Discriminant: 0\nRoot: -1.0 (one repeated real root)"

# Call:
solve_quadratic(1, 0, 1)
# Returns:
"Discriminant: -4\nNo real roots exist."
```

##### Interactive Console Session Example:
```text
--- Quadratic Equation Solver ---
Enter coefficient a: 1
Enter coefficient b: -3
Enter coefficient c: 2

[Solution]
Discriminant: 1
Root 1: 2.0
Root 2: 1.0
```

---

#### Feature 4.4: Kepler's Third Law — Planetary Motion Calculator
- **Concept**: Rational (fractional) exponents, `math.sqrt()`, and applying a real-world formula from algebra to astronomy.

  **Background (for students):** In 1619, the astronomer Johannes Kepler discovered a simple mathematical relationship between how far a planet is from the Sun and how long it takes to complete one orbit. If you measure a planet's average distance from the Sun in **Astronomical Units** (1 AU = Earth's average distance from the Sun, about 93 million miles) and its **orbital period** in **Earth years**, Kepler's Third Law says:

  ```text
  T² = a³
  ```

  where `T` is the orbital period (in years) and `a` is the semi-major axis, i.e., the average orbital distance (in AU). Solving this equation for each variable using the exponent rules from algebra gives two useful forms:
  - Solve for `T`: `T = a^(3/2)`, which is the same as `T = sqrt(a³)`.
  - Solve for `a`: `a = T^(2/3)`, which is the same as `a = cube_root(T²)`, computed in Python as `T ** 2` raised to the `1/3` power.

  This is why Mercury (close to the Sun, small `a`) zips around in 88 days, while Neptune (far from the Sun, large `a`) takes about 165 years to complete a single orbit — the cube of the distance grows much faster than the square of the period, so distant planets need dramatically longer periods to balance the equation.

- **Function Signatures**:
  - `orbital_period_from_distance(semi_major_axis_au)`
  - `distance_from_orbital_period(orbital_period_years)`
- **Parameters**:
  - `orbital_period_from_distance`: `semi_major_axis_au` (int or float) — average distance from the Sun, in AU.
  - `distance_from_orbital_period`: `orbital_period_years` (int or float) — orbital period, in Earth years.
- **Return Value**: `str` containing a multi-line breakdown of the calculation and final result, or an error message if the input is not a positive number.
- **Detailed Logic** for `orbital_period_from_distance`:
  1. If `semi_major_axis_au` is less than or equal to `0`, return `"Error: Semi-major axis must be a positive number of AU."`.
  2. Compute `a_cubed = semi_major_axis_au ** 3`.
  3. Compute `orbital_period = round(math.sqrt(a_cubed), 2)`.
  4. Return a multi-line formatted string showing the cubing step, the square-root step, and the final orbital period.
- **Detailed Logic** for `distance_from_orbital_period`:
  1. If `orbital_period_years` is less than or equal to `0`, return `"Error: Orbital period must be a positive number of years."`.
  2. Compute `period_squared = orbital_period_years ** 2`.
  3. Compute `semi_major_axis = round(period_squared ** (1 / 3), 2)`.
  4. Return a multi-line formatted string showing the squaring step, the cube-root step, and the final distance.

##### Pure Function Examples:
```python
# Call:
orbital_period_from_distance(1)
# Returns:
"Semi-Major Axis: 1 AU\nStep 1 (Cube the Distance): 1 ** 3 = 1\nStep 2 (Square Root): sqrt(1) = 1.0\nOrbital Period: 1.0 years"

# Call:
orbital_period_from_distance(1.524)
# Returns:
"Semi-Major Axis: 1.524 AU\nStep 1 (Cube the Distance): 1.524 ** 3 = 3.539605824\nStep 2 (Square Root): sqrt(3.539605824) = 1.88\nOrbital Period: 1.88 years"

# Call:
orbital_period_from_distance(0)
# Returns:
"Error: Semi-major axis must be a positive number of AU."

# Call:
distance_from_orbital_period(8)
# Returns:
"Orbital Period: 8 years\nStep 1 (Square the Period): 8 ** 2 = 64\nStep 2 (Cube Root): 64 ** (1/3) = 4.0\nSemi-Major Axis: 4.0 AU"

# Call:
distance_from_orbital_period(-2)
# Returns:
"Error: Orbital period must be a positive number of years."
```

##### Interactive Console Session Example:
```text
--- Kepler's Third Law: Planetary Motion Calculator ---
Find (P)eriod from distance, or (D)istance from period? p
Enter the semi-major axis in AU: 1.524

[Result]
Semi-Major Axis: 1.524 AU
Step 1 (Cube the Distance): 1.524 ** 3 = 3.539605824
Step 2 (Square Root): sqrt(3.539605824) = 1.88
Orbital Period: 1.88 years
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
- **Numeric Value Protection**:
  When prompting for a number (e.g., calculator operands, coefficients), wrap conversions in error checks to avoid crashing on non-numeric input:
  ```text
  Enter the first number: five
  [ERROR] Invalid number. Please enter a numeric value.
  ```
- **Division-by-Zero Protection**:
  Interactive handlers must check for zero divisors/denominators before calling functions that would otherwise raise `ZeroDivisionError`, and print a friendly error message instead of crashing:
  ```text
  Enter the second number: 0
  [ERROR] Division by zero is not allowed.
  ```

---

## 6. Testing & Evaluation Criteria

Students' submissions will be graded based on:
1. **Functional Correctness (50%)**: All pure functions in `src/main.py` pass automated unit tests in `tests/test_001.py`.
2. **Interactive UI & Menu Flow (25%)**: Submenus operate smoothly without crashing, handling invalid menu selections and invalid numeric input gracefully.
3. **Code Quality & Modular Structure (15%)**: Clean separation of logic functions vs. console I/O functions.
4. **Documentation & Formatting (10%)**: Proper docstrings for all functions and well-formatted console output.
