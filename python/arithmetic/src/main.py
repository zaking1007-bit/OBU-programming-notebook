"""CIS 1713 - Arithmetic Operations Lab.

Pure logic functions (below) must not call input()/print() and must be
fully testable via pytest. Interactive menu functions handle console I/O
and call the pure functions to do the actual work.
"""

import math


# ---------------------------------------------------------------------------
# Level 1: Basic Arithmetic & Formatted Output
# ---------------------------------------------------------------------------

def calculate(num1, num2, operator):
    """Perform a basic arithmetic operation and return a formatted string.

    Args:
        num1 (int | float): The first operand.
        num2 (int | float): The second operand.
        operator (str): One of "+", "-", "*", "/".

    Returns:
        str: A formatted equation and result (e.g. "10 + 5 = 15"), or an
        error message if the operator is invalid or division by zero
        would occur.
    """
    valid_operators = "+","-","*","/"

    if operator not in valid_operators:
        return "Error: Invalid operator. Please use +, -, *, or /."

    if operator == "+":
        return f"{num1} + {num2} = {num1 + num2}" 
    if operator == "-":
        return f"{num1} - {num2} = {num1 - num2}"
    if operator == "*":
        return f"{num1} * {num2} = {num1 * num2}"
    if operator == "/":
        if operator == "/" and num2 == 0:
            return ("Error: Division by zero is not allowed.")
        return f"{num1} / {num2} = {num1 / num2}"

def four_function_calculator_menu():
    print("--- Simple Four-Function Calculator ---")

    num1 = int(input("Enter the first number: "))
    operator = input("Enter an operator (+, -, *, /): ")
    num2 = int(input("Enter the second number: "))

    print("[Result]")
    print (calculate(num1, num2, operator))


def inspect_number(num):
    """Return a multi-line summary of a number's properties.

    Args:
        num (int | float): The number to inspect.

    Returns:
        str: Multi-line string reporting value, sign, parity, absolute
        value, and squared value.
    """
    absolute_value = abs(num)
    square = num * num

    if num < 0:
        sign = "Negative"
    elif num > 0:
        sign = "Positive"
    else:
        sign = "Zero"

    if num % 2 == 0:
        parity = "Even"
    else: 
        parity = "Odd"

    return f"Value: {num}\nSign: {sign}\nParity: {parity}\nAbsolute Value: {absolute_value}\nSquared: {square}"

def number_inspector():
    print("--- Number Inspector ---")

    number = int(input("Enter a number: "))
    result = inspect_number(number)

    print("[Inspection Results]")
    print(result)
    

# ---------------------------------------------------------------------------
# Level 2: Expressions & Precedence
# ---------------------------------------------------------------------------

def evaluate_expression(a, b, c):
    """Evaluate a + b * c ** 2 and show each step of the computation.

    Args:
        a (int | float): First term.
        b (int | float): Coefficient of the squared term.
        c (int | float): Base of the exponent.

    Returns:
        str: Multi-line breakdown of the expression and final result.
    """
    step1 = c ** 2
    step2 = b * step1
    step3 = a + step2

    return(f"Expression: {a} + {b} * {c} ** 2\nStep 1: (Exponent {c}**2)  {step1}\nStep 2: (Multiply {b}*{step1})  {step2}\nStep 3: (Add {a}+{step2})  {step3}\nFinal Result: {step3}")

def order_of_operations_evaluator():
    print("--- Order of Operations Evaluator ---")

    a = int(input("Enter value for a: "))
    b = int(input("Enter value for b: "))
    c = int(input("Enter value for c: "))

    print("[Evaluation Breakdown]")
    print (evaluate_expression(a,b,c))

def fahrenheit_to_celsius(f):
    """Convert a Fahrenheit temperature to Celsius.

    Args:
        f (int | float): Temperature in degrees Fahrenheit.

    Returns:
        float: Temperature in degrees Celsius, rounded to 2 decimals.
    """
    return (round((f - 32) * 5 / 9, 2))


def celsius_to_fahrenheit(c):
    """Convert a Celsius temperature to Fahrenheit.

    Args:
        c (int | float): Temperature in degrees Celsius.

    Returns:
        float: Temperature in degrees Fahrenheit, rounded to 2 decimals.
    """
    return round(c * 9 / 5 + 32, 2)

def temperature_converter():
    print("--- Temperature Converter ---")

    degree_type = input("Convert (F)ahrenheit to Celsius or (C)elsius to Fahrenheit? ")
    if degree_type == "F":
        temp = float(input("Enter the temperature in Fahrenheit: "))
        fahrenheit_to_celsius_result = fahrenheit_to_celsius(temp)
        print("[Conversion Result]")
        print(f"{temp}°F = {fahrenheit_to_celsius_result}°C")
    elif degree_type == "C":
        temp = float(input("Enter the temperature in Celsius: "))
        celsius_to_fahrenheit_result = celsius_to_fahrenheit(temp)
        print("[Conversion Result]")
        print(f"{temp}°C = {celsius_to_fahrenheit_result}°F")
  

# ---------------------------------------------------------------------------
# Level 3: Divisibility, Modulus & Rounding
# ---------------------------------------------------------------------------

def analyze_divisibility(num, divisor):
    """Analyze the quotient, remainder, and divisibility of num / divisor.

    Args:
        num (int): The dividend.
        divisor (int): The divisor.

    Returns:
        str: Multi-line summary of quotient, remainder, and whether num
        is evenly divisible by divisor, or an error message if divisor
        is 0.
    """
    if divisor == 0:
        return ("Error: Cannot divide by zero.")
    
    quotient = num // divisor
    remainder = num % divisor
    evenly_divisible = bool(remainder == 0)

    return (f"Quotient: {quotient}\nRemainder: {remainder}\nEvenly Divisible: {evenly_divisible}")

def divisibility_remainder_analyzer():
    print("\n--- Divisibility & Remainder Analyzer ---")

    num = int(input("Enter a number: "))
    divisor = int(input("Enter a divisor: "))
    results = analyze_divisibility(num, divisor)

    print("\n[Analysis Results]")
    print (results)

def round_and_format(value, decimals):
    """Report a value rounded, floored, and ceiled.

    Args:
        value (float): The value to format.
        decimals (int): Number of decimal places to round to.

    Returns:
        str: Multi-line summary of the original value, rounded value,
        floor value, and ceiling value.
    """
    rounded = round(value, decimals)
    floor_value = math.floor(value)
    ceiling_value = math.ceil(value)

    return (
        f"Original Value: {value}\n"
        f"Rounded ({decimals} decimals): {rounded}\n"
        f"Floor Value: {floor_value}\n"
        f"Ceiling Value: {ceiling_value}"
    )

def rounding_precision_formatter():
    print("--- Rounding & Precision Formatter ---")

    decimal_value = float(input("Enter a decimal value: "))
    decimal_places = int(input("Enter number of decimal places: "))

    print("\n[Formatting Results]")
    print(round_and_format(decimal_value,decimal_places))

# ---------------------------------------------------------------------------
# Level 4: Advanced Numeric Problems
# ---------------------------------------------------------------------------

def calculate_gcd(a, b):
    """Compute the greatest common divisor of a and b using Euclid's algorithm.

    Args:
        a (int): First integer.
        b (int): Second integer.

    Returns:
        int: The greatest common divisor of a and b.
    """
    while b != 0:
        a, b = b, a % b 

    return int(a)

def gcd_calculator():
    print("\n--- GCD Calculator ---")
    a = int(input("Enter the first integer: "))
    b = int(input("Enter the second integer: "))

    print("\n[Result]")
    print(f"GCD of {a} and {b} is {calculate_gcd(a,b)}")


def calculate_lcm(a, b):
    """Compute the least common multiple of a and b.

    Args:
        a (int): First integer.
        b (int): Second integer.

    Returns:
        int: The least common multiple of a and b.
    """
    # TODO: implement per PRD Feature 4.2
    raise NotImplementedError


def solve_quadratic(a, b, c):
    """Solve the quadratic equation a*x**2 + b*x + c = 0.

    Args:
        a (float): Quadratic coefficient (nonzero).
        b (float): Linear coefficient.
        c (float): Constant term.

    Returns:
        str: The discriminant and the resulting root(s), or a message
        stating that no real roots exist.
    """
    # TODO: implement per PRD Feature 4.3
    raise NotImplementedError


def orbital_period_from_distance(semi_major_axis_au):
    """Compute a planet's orbital period from its distance using Kepler's Third Law.

    Args:
        semi_major_axis_au (int | float): Average distance from the Sun,
            in Astronomical Units (AU). Must be positive.

    Returns:
        str: Multi-line breakdown of T = sqrt(a ** 3) and the final
        orbital period in Earth years, or an error message if the
        distance is not positive.
    """
    # TODO: implement per PRD Feature 4.4
    raise NotImplementedError


def distance_from_orbital_period(orbital_period_years):
    """Compute a planet's distance from its orbital period using Kepler's Third Law.

    Args:
        orbital_period_years (int | float): Orbital period, in Earth
            years. Must be positive.

    Returns:
        str: Multi-line breakdown of a = (T ** 2) ** (1/3) and the final
        semi-major axis in AU, or an error message if the period is not
        positive.
    """
    # TODO: implement per PRD Feature 4.4
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Interactive Menu Functions (console I/O; not unit tested directly)
# ---------------------------------------------------------------------------

def level_1_menu():
    """Display and drive the Level 1 submenu until the user returns."""
    while True:
        print("----------------------------------------")
        print("   LEVEL 1: Basic Arithmetic & Formatting")
        print("----------------------------------------")

        print("1. Simple Four-Function Calculator")
        print("2. Number Inspector")
        print("3. Return to Main Menu")

        print("----------------------------------------")
        menu_choice = input("Enter choice (1-3): ")

        if menu_choice == "1":
            four_function_calculator_menu()
        elif menu_choice == "2":
            number_inspector()
        elif menu_choice == "3":
            print("Returning to Main Menu...")
            return  # Exits the loop and returns to main_menu()
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

def level_2_menu():
    """Display and drive the Level 2 submenu until the user returns."""
    while True:
        print("----------------------------------------")
        print("   LEVEL 2: Expressions & Precedence")
        print("----------------------------------------")

        print("1. Order of Operations Evaluator")
        print("2. Temperature Converter")
        print("3. Return to Main Menu")

        print("----------------------------------------")
        menu_choice = input("Enter choice (1-3): ")

        if menu_choice == "1":
            order_of_operations_evaluator()
        elif menu_choice == "2":
            temperature_converter()
        if menu_choice == "3":
            return
        else:
            print("Invalid selection. Please select a number 1-3.")

def level_3_menu():
    """Display and drive the Level 3 submenu until the user returns."""
    print("\n----------------------------------------")
    print("   LEVEL 3: Divisibility, Modulus & Rounding")
    print("----------------------------------------")

    print("1. Divisibility & Remainder Analyzer")
    print("2. Rounding & Precision Formatter")
    print("3. Return to Main Menu")
    print("----------------------------------------")

    menu_choice = input("Enter choice (1-3): ")

    if menu_choice == "1":
        divisibility_remainder_analyzer()
    if menu_choice == "2":
        rounding_precision_formatter()
    if menu_choice == "3":
        print("Returning to Main Menu")
        return 

def level_4_menu():
    """Display and drive the Level 4 submenu until the user returns."""
    print("\n----------------------------------------")
    print("   LEVEL 4: Advanced Numeric Problems")
    print("----------------------------------------")

    print("1. GCD Calculator")
    print("2. LCM Calculator")
    print("3. Quadratic Equation Solver")
    print("4. Kepler's Third Law: Planetary Motion Calculator")
    print("5. Return to Main Menu")
    print("----------------------------------------")

    menu_choice = input("Enter choice (1-5): ")

    if menu_choice == "1":
        gcd_calculator()
    if menu_choice == "2":
        pass
    if menu_choice == "3":
        pass
    if menu_choice == "4":
        pass
    if menu_choice == "5":
        print("Returning to Main Menu")
        return 


def main_menu():
    """Display the main menu and drive navigation to each level's submenu."""
    while True:
        print("\n========================================")
        print("  CIS 1713 - Arithmetic Operations Lab")
        print("========================================")
        print("1. Basic Arithmetic & Formatted Output (Level 1)")
        print("2. Expressions & Precedence (Level 2)")
        print("3. Divisibility, Modulus & Rounding (Level 3)")
        print("4. Advanced Numeric Problems (Level 4)")
        print("5. Exit Application")
        print("========================================")
        
        menu_choice = input("Enter menu choice (1-5): ").strip()

        if menu_choice == "1":
            level_1_menu()
        elif menu_choice == "2":
            level_2_menu()
        elif menu_choice == "3":
            level_3_menu()
        elif menu_choice == "4":
            level_4_menu()
        elif menu_choice == "5":
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid selection. Please choose a number from 1 to 5.")



def main() -> None:
    """Application entry point."""
    main_menu()


if __name__ == "__main__":
    main()
