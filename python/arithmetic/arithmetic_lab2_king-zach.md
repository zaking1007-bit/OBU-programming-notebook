# Arithmetic Lab 2 Feedback — Zach King

**Assignment:** Arithmetic Operations Lab, Levels 3–4 (Features 3.1, 3.2, 4.1, 4.2, 4.3, 4.4)  
**Reviewed version:** `king-zach/obu-programming-notebook`, branch `main`, commit `ddff354` (2026-10-06)  
**Project folder:** `python/arithmetic/`  
**Your tests:** the instructor's Level 3–4 tests in `tests/test_001.py` (`TestAnalyzeDivisibility` … `TestDistanceFromOrbitalPeriod`): 19 of 19 pass.

All file paths are relative to `python/arithmetic/`, and the line numbers refer to commit `ddff354`. The **Requirement** column shows which feature each item relates to; "General" items are about the menus or the file as a whole.

## Defects

| # | File:line | What's wrong | How to fix it | Requirement |
|:-:|---|---|---|---|
| 1 | `src/main.py:206-207, 238-239, 265-266, 291` | These prompts use `int(input(...))` / `float(input(...))` with no `try`, so `x` crashes. Your quadratic and Kepler prompts already handle bad input. | Protect them the same way, or use one helper everywhere. | F3.1, F3.2, F4.1, F4.2 |

## How your functions did on the probe calls

Each call was made directly on your function. You can paste these into your own tests.

| Call | Expected | Yours | |
|---|---|---|:-:|
| `analyze_divisibility(17, 5)` | `'Quotient: 3\nRemainder: 2\nEvenly Divisible: False'` | same | ✓ |
| `analyze_divisibility(20, 4)` | `'Quotient: 5\nRemainder: 0\nEvenly Divisible: True'` | same | ✓ |
| `analyze_divisibility(10, 0)` | `'Error: Cannot divide by zero.'` | same | ✓ |
| `analyze_divisibility(-17, 5)` | `'Quotient: -4\nRemainder: 3\nEvenly Divisible: False'` | same | ✓ |
| `analyze_divisibility(0, 7)` | `'Quotient: 0\nRemainder: 0\nEvenly Divisible: True'` | same | ✓ |
| `round_and_format(7.5678, 2)` | `'Original Value: 7.5678\nRounded (2 decimals): 7.57\nFloor Value: 7\nCeiling Value: 8'` | same | ✓ |
| `round_and_format(3.14159, 0)` | `'Original Value: 3.14159\nRounded (0 decimals): 3.0\nFloor Value: 3\nCeiling Value: 4'` | same | ✓ |
| `round_and_format(-2.5, 0)` | `'Original Value: -2.5\nRounded (0 decimals): -2.0\nFloor Value: -3\nCeiling Value: -2'` | same | ✓ |
| `round_and_format(2.0, 3)` | `'Original Value: 2.0\nRounded (3 decimals): 2.0\nFloor Value: 2\nCeiling Value: 2'` | same | ✓ |
| `calculate_gcd(48, 18)` | `6` | same | ✓ |
| `calculate_gcd(17, 5)` | `1` | same | ✓ |
| `calculate_gcd(0, 5)` | `5` | same | ✓ |
| `calculate_gcd(5, 0)` | `5` | same | ✓ |
| `calculate_gcd(18, 48)` | `6` | same | ✓ |
| `calculate_lcm(4, 6)` | `12` | same | ✓ |
| `calculate_lcm(21, 6)` | `42` | same | ✓ |
| `calculate_lcm(7, 5)` | `35` | same | ✓ |
| `calculate_lcm(6, 6)` | `6` | same | ✓ |
| `solve_quadratic(1, -3, 2)` | `'Discriminant: 1\nRoot 1: 2.0\nRoot 2: 1.0'` | same | ✓ |
| `solve_quadratic(1, 2, 1)` | `'Discriminant: 0\nRoot: -1.0 (one repeated real root)'` | same | ✓ |
| `solve_quadratic(1, 0, 1)` | `'Discriminant: -4\nNo real roots exist.'` | same | ✓ |
| `solve_quadratic(2, -4, -6)` | `'Discriminant: 64\nRoot 1: 3.0\nRoot 2: -1.0'` | same | ✓ |
| `solve_quadratic(1, 1, -1)` | `'Discriminant: 5\nRoot 1: 0.62\nRoot 2: -1.62'` | same | ✓ |
| `orbital_period_from_distance(1)` | `'Semi-Major Axis: 1 AU\nStep 1 (Cube the Distance): 1 ** 3 = 1\nStep 2 (Square Root): sqrt(1) = 1.0\nOrbital Period: 1.0 years'` | same | ✓ |
| `orbital_period_from_distance(1.524)` | `'Semi-Major Axis: 1.524 AU\nStep 1 (Cube the Distance): 1.524 ** 3 = 3.539605824\nStep 2 (Square Root): sqrt(3.539605824) = 1.88\nOrbital Period: 1.88 years'` | same | ✓ |
| `orbital_period_from_distance(4)` | `'Semi-Major Axis: 4 AU\nStep 1 (Cube the Distance): 4 ** 3 = 64\nStep 2 (Square Root): sqrt(64) = 8.0\nOrbital Period: 8.0 years'` | same | ✓ |
| `orbital_period_from_distance(0)` | `'Error: Semi-major axis must be a positive number of AU.'` | same | ✓ |
| `orbital_period_from_distance(-1)` | `'Error: Semi-major axis must be a positive number of AU.'` | same | ✓ |
| `distance_from_orbital_period(8)` | `'Orbital Period: 8 years\nStep 1 (Square the Period): 8 ** 2 = 64\nStep 2 (Cube Root): 64 ** (1/3) = 4.0\nSemi-Major Axis: 4.0 AU'` | same | ✓ |
| `distance_from_orbital_period(1)` | `'Orbital Period: 1 years\nStep 1 (Square the Period): 1 ** 2 = 1\nStep 2 (Cube Root): 1 ** (1/3) = 1.0\nSemi-Major Axis: 1.0 AU'` | same | ✓ |
| `distance_from_orbital_period(-2)` | `'Error: Orbital period must be a positive number of years.'` | same | ✓ |
| `distance_from_orbital_period(0)` | `'Error: Orbital period must be a positive number of years.'` | same | ✓ |

## How the running program did

Each case was typed into `python src/main.py` from the project folder, starting at the main menu.

| Case | Expected | Yours | |
|---|---|---|:-:|
| 3.1 Divisibility: `17`, `5` | `Quotient: 3`, `Remainder: 2`, `Evenly Divisible: False` | as expected | ✓ |
| 3.1 Divisibility: `10`, `0` | a divide-by-zero message, no crash | as expected | ✓ |
| 3.1 Divisibility: first number `x` | an error message, no crash | crash: `ValueError` | ✗ |
| 3.2 Rounding: `7.5678`, `2` | `Rounded (2 decimals): 7.57`, floor `7`, ceiling `8` | as expected | ✓ |
| 3.2 Rounding: value `abc` | an error message, no crash | crash: `ValueError` | ✗ |
| 4.1 GCD: `48`, `18` | `GCD of 48 and 18 is 6` | as expected | ✓ |
| 4.1 GCD: first integer `x` | an error message, no crash | crash: `ValueError` | ✗ |
| 4.2 LCM: `4`, `6` | `LCM of 4 and 6 is 12` | as expected | ✓ |
| 4.3 Quadratic: `1`, `-3`, `2` | `Discriminant: 1`, `Root 1: 2.0`, `Root 2: 1.0` | as expected | ✓ |
| 4.3 Quadratic: coefficient a `x` | an error message, no crash | as expected | ✓ |
| 4.4 Kepler: period from distance `1.524` | `Orbital Period: 1.88 years` | as expected | ✓ |
| 4.4 Kepler: distance from period `8` | `Semi-Major Axis: 4.0 AU` | as expected | ✓ |
| 4.4 Kepler: distance `-1` | the positive-number error message, no crash | as expected | ✓ |
| 4.4 Kepler: distance `x` | an error message, no crash | as expected | ✓ |
