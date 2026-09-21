"""Unit tests for the pure logic functions in src/main.py.

Test cases are derived from the Pure Function Examples in PRD.md.
Every test here is expected to fail with NotImplementedError until each
function is implemented.
"""

from main import (
    calculate,
    inspect_number,
    evaluate_expression,
    fahrenheit_to_celsius,
    celsius_to_fahrenheit,
    analyze_divisibility,
    round_and_format,
    calculate_gcd,
    calculate_lcm,
    solve_quadratic,
    orbital_period_from_distance,
    distance_from_orbital_period,
)


# ---------------------------------------------------------------------------
# Level 1: Basic Arithmetic & Formatted Output
# ---------------------------------------------------------------------------

class TestCalculate:
    def test_addition(self):
        assert calculate(10, 5, "+") == "10 + 5 = 15"

    def test_subtraction(self):
        assert calculate(10, 5, "-") == "10 - 5 = 5"

    def test_multiplication(self):
        assert calculate(10, 5, "*") == "10 * 5 = 50"

    def test_division(self):
        assert calculate(10, 4, "/") == "10 / 4 = 2.5"

    def test_division_by_zero(self):
        assert calculate(10, 0, "/") == "Error: Division by zero is not allowed."

    def test_invalid_operator(self):
        assert calculate(10, 5, "%") == "Error: Invalid operator. Please use +, -, *, or /."


class TestInspectNumber:
    def test_negative_odd(self):
        assert inspect_number(-7) == (
            "Value: -7\nSign: Negative\nParity: Odd\n"
            "Absolute Value: 7\nSquared: 49"
        )

    def test_zero(self):
        assert inspect_number(0) == (
            "Value: 0\nSign: Zero\nParity: Even\n"
            "Absolute Value: 0\nSquared: 0"
        )

    def test_positive_even(self):
        assert inspect_number(8) == (
            "Value: 8\nSign: Positive\nParity: Even\n"
            "Absolute Value: 8\nSquared: 64"
        )


# ---------------------------------------------------------------------------
# Level 2: Expressions & Precedence
# ---------------------------------------------------------------------------

class TestEvaluateExpression:
    def test_example_one(self):
        assert evaluate_expression(2, 3, 4) == (
            "Expression: 2 + 3 * 4 ** 2\n"
            "Step 1 (Exponent 4**2): 16\n"
            "Step 2 (Multiply 3*16): 48\n"
            "Step 3 (Add 2+48): 50\n"
            "Final Result: 50"
        )

    def test_example_two(self):
        assert evaluate_expression(5, 2, 3) == (
            "Expression: 5 + 2 * 3 ** 2\n"
            "Step 1 (Exponent 3**2): 9\n"
            "Step 2 (Multiply 2*9): 18\n"
            "Step 3 (Add 5+18): 23\n"
            "Final Result: 23"
        )


class TestFahrenheitToCelsius:
    def test_body_temp(self):
        assert fahrenheit_to_celsius(98.6) == 37.0

    def test_rounding(self):
        assert fahrenheit_to_celsius(100) == 37.78

    def test_freezing(self):
        assert fahrenheit_to_celsius(32) == 0.0


class TestCelsiusToFahrenheit:
    def test_body_temp(self):
        assert celsius_to_fahrenheit(37) == 98.6

    def test_freezing(self):
        assert celsius_to_fahrenheit(0) == 32.0

    def test_boiling(self):
        assert celsius_to_fahrenheit(100) == 212.0


# ---------------------------------------------------------------------------
# Level 3: Divisibility, Modulus & Rounding
# ---------------------------------------------------------------------------

class TestAnalyzeDivisibility:
    def test_not_evenly_divisible(self):
        assert analyze_divisibility(17, 5) == (
            "Quotient: 3\nRemainder: 2\nEvenly Divisible: False"
        )

    def test_evenly_divisible(self):
        assert analyze_divisibility(20, 4) == (
            "Quotient: 5\nRemainder: 0\nEvenly Divisible: True"
        )

    def test_divisor_zero(self):
        assert analyze_divisibility(10, 0) == "Error: Cannot divide by zero."


class TestRoundAndFormat:
    def test_two_decimals(self):
        assert round_and_format(7.5678, 2) == (
            "Original Value: 7.5678\nRounded (2 decimals): 7.57\n"
            "Floor Value: 7\nCeiling Value: 8"
        )

    def test_zero_decimals(self):
        assert round_and_format(3.14159, 0) == (
            "Original Value: 3.14159\nRounded (0 decimals): 3.0\n"
            "Floor Value: 3\nCeiling Value: 4"
        )


# ---------------------------------------------------------------------------
# Level 4: Advanced Numeric Problems
# ---------------------------------------------------------------------------

class TestCalculateGcd:
    def test_example_one(self):
        assert calculate_gcd(48, 18) == 6

    def test_coprime(self):
        assert calculate_gcd(17, 5) == 1

    def test_zero_operand(self):
        assert calculate_gcd(0, 5) == 5


class TestCalculateLcm:
    def test_example_one(self):
        assert calculate_lcm(4, 6) == 12

    def test_example_two(self):
        assert calculate_lcm(21, 6) == 42


class TestSolveQuadratic:
    def test_two_real_roots(self):
        assert solve_quadratic(1, -3, 2) == (
            "Discriminant: 1\nRoot 1: 2.0\nRoot 2: 1.0"
        )

    def test_one_repeated_root(self):
        assert solve_quadratic(1, 2, 1) == (
            "Discriminant: 0\nRoot: -1.0 (one repeated real root)"
        )

    def test_no_real_roots(self):
        assert solve_quadratic(1, 0, 1) == (
            "Discriminant: -4\nNo real roots exist."
        )


class TestOrbitalPeriodFromDistance:
    def test_earth(self):
        assert orbital_period_from_distance(1) == (
            "Semi-Major Axis: 1 AU\n"
            "Step 1 (Cube the Distance): 1 ** 3 = 1\n"
            "Step 2 (Square Root): sqrt(1) = 1.0\n"
            "Orbital Period: 1.0 years"
        )

    def test_mars(self):
        assert orbital_period_from_distance(1.524) == (
            "Semi-Major Axis: 1.524 AU\n"
            "Step 1 (Cube the Distance): 1.524 ** 3 = 3.539605824\n"
            "Step 2 (Square Root): sqrt(3.539605824) = 1.88\n"
            "Orbital Period: 1.88 years"
        )

    def test_non_positive_distance(self):
        assert orbital_period_from_distance(0) == (
            "Error: Semi-major axis must be a positive number of AU."
        )


class TestDistanceFromOrbitalPeriod:
    def test_eight_year_period(self):
        assert distance_from_orbital_period(8) == (
            "Orbital Period: 8 years\n"
            "Step 1 (Square the Period): 8 ** 2 = 64\n"
            "Step 2 (Cube Root): 64 ** (1/3) = 4.0\n"
            "Semi-Major Axis: 4.0 AU"
        )

    def test_earth(self):
        assert distance_from_orbital_period(1) == (
            "Orbital Period: 1 years\n"
            "Step 1 (Square the Period): 1 ** 2 = 1\n"
            "Step 2 (Cube Root): 1 ** (1/3) = 1.0\n"
            "Semi-Major Axis: 1.0 AU"
        )

    def test_non_positive_period(self):
        assert distance_from_orbital_period(-2) == (
            "Error: Orbital period must be a positive number of years."
        )
