# Arithmetic Lab Feedback — Zach King

**Assignment:** Arithmetic Operations Lab, Levels 1–2 (Features 1.1, 1.2, 2.1, 2.2)  
**Reviewed version:** `king-zach/obu-programming-notebook`, branch `main`, commit `b538c08` (2026-10-05)  
**Project folder:** `python/arithmetic/`  
**Your tests:** the instructor's Level 1–2 tests in `tests/test_001.py` (`TestCalculate` … `TestCelsiusToFahrenheit`): 15 of 17 pass.

All file paths are relative to `python/arithmetic/`, and the line numbers refer to commit `b538c08`. The **Requirement** column shows which feature each item relates to; "General" items are about the menus or the file as a whole.

## Defects

| # | File:line | What's wrong | How to fix it | Requirement |
|:-:|---|---|---|---|
| 1 | `src/main.py:47, 49` | The calculator reads numbers with `int(input(...))`, so `five` crashes and decimals like `2.5` crash too. | Read with `float()` inside a `try`/`except ValueError` loop and print `[ERROR] Invalid number. Please enter a numeric value.` | F1.1 |
| 2 | `src/main.py:85` | `int(input(...))` crashes on `five`. | Use the same safe number helper. | F1.2 |
| 3 | `src/main.py:111` | The step lines read `Step 1: (Exponent 4**2)  16`. | Use `Step 1 (Exponent 4**2): 16` (no colon after `Step 1`, one `: ` before the value). | F2.1 |
| 4 | `src/main.py:116-118` | `int(input(...))` crashes on `two` and on decimals. | Use the safe number helper. | F2.1 |
| 5 | `src/main.py:150, 155` | Only an uppercase `F` or `C` is accepted; typing `f` does nothing and gives no message. | Compare `degree_type.upper()`, and add an `else` that prints an error. | F2.2 |
| 6 | `src/main.py:151, 156` | `float(input(...))` crashes on `hot`. | Use the safe number helper. | F2.2 |
| 7 | `src/main.py:364` | `if menu_choice == "3":` should be `elif`, so `Invalid selection` prints after options 1 and 2. | Change line 364 to `elif`. | General |

## How your functions did on the probe calls

Each call was made directly on your function. You can paste these into your own tests.

| Call | Expected | Yours | |
|---|---|---|:-:|
| `calculate(10, 5, '+')` | `'10 + 5 = 15'` | same | ✓ |
| `calculate(10, 4, '/')` | `'10 / 4 = 2.5'` | same | ✓ |
| `calculate(10, 0, '/')` | `'Error: Division by zero is not allowed.'` | same | ✓ |
| `calculate(10, 5, '%')` | `'Error: Invalid operator. Please use +, -, *, or /.'` | same | ✓ |
| `calculate(2.5, 1.5, '+')` | `'2.5 + 1.5 = 4.0'` | same | ✓ |
| `inspect_number(-7)` | `'Value: -7\nSign: Negative\nParity: Odd\nAbsolute Value: 7\nSquared: 49'` | same | ✓ |
| `inspect_number(0)` | `'Value: 0\nSign: Zero\nParity: Even\nAbsolute Value: 0\nSquared: 0'` | same | ✓ |
| `inspect_number(8)` | `'Value: 8\nSign: Positive\nParity: Even\nAbsolute Value: 8\nSquared: 64'` | same | ✓ |
| `inspect_number(-7.0)` | `'Value: -7.0\nSign: Negative\nParity: Odd\nAbsolute Value: 7.0\nSquared: 49.0'` | same | ✓ |
| `evaluate_expression(2, 3, 4)` | `'Expression: 2 + 3 * 4 ** 2\nStep 1 (Exponent 4**2): 16\nStep 2 (Multiply 3*16): 48\nStep 3 (Add 2+48): 50\nFinal Result: 50'` | `'Expression: 2 + 3 * 4 ** 2\nStep 1: (Exponent 4**2)  16\nStep 2: (Multiply 3*16)  48\nStep 3: (Add 2+48)  50\nFinal Result: 50'` | ✗ |
| `evaluate_expression(1, -2, 3)` | `'Expression: 1 + -2 * 3 ** 2\nStep 1 (Exponent 3**2): 9\nStep 2 (Multiply -2*9): -18\nStep 3 (Add 1+-18): -17\nFinal Result: -17'` | `'Expression: 1 + -2 * 3 ** 2\nStep 1: (Exponent 3**2)  9\nStep 2: (Multiply -2*9)  -18\nStep 3: (Add 1+-18)  -17\nFinal Result: -17'` | ✗ |
| `fahrenheit_to_celsius(98.6)` | `37.0` | same | ✓ |
| `fahrenheit_to_celsius(100)` | `37.78` | same | ✓ |
| `fahrenheit_to_celsius(-40)` | `-40.0` | same | ✓ |
| `celsius_to_fahrenheit(37)` | `98.6` | same | ✓ |
| `celsius_to_fahrenheit(0)` | `32.0` | same | ✓ |
| `celsius_to_fahrenheit(36.6)` | `97.88` | same | ✓ |

## How the running program did

Each case was typed into `python src/main.py` from the project folder, starting at the main menu.

| Case | Expected | Yours | |
|---|---|---|:-:|
| Calculator: `10`, `/`, `4` | `10.0 / 4.0 = 2.5` (or `10 / 4 = 2.5`) | `10 / 4 = 2.5` | ✓ |
| Calculator: first number `five` | an error message, no crash | crash: `ValueError` | ✗ |
| Calculator: `10`, `/`, `0` | a division-by-zero message, no crash | as expected | ✓ |
| Number Inspector: `-7` | the five-line summary (Negative, Odd, 7, 49) | as expected | ✓ |
| Number Inspector: `five` | an error message, no crash | crash: `ValueError` | ✗ |
| Order of Operations: `2`, `3`, `4` | the breakdown ending `Final Result: 50` | breakdown ends `Final Result: 50` | ✓ |
| Order of Operations: a = `two` | an error message, no crash | crash: `ValueError` | ✗ |
| Temperature: Fahrenheit `98.6` | `98.6°F = 37.0°C` | typing `f` does nothing (only `F` works) | ✗ |
| Temperature: Celsius `37` | `37.0°C = 98.6°F` | typing `c` does nothing (only `C` works) | ✗ |
| Temperature: `hot` | an error message, no crash | crash: `ValueError` | ✗ |
