"""Monte Carlo Probability Lab: the menu, the printed results and the charts.

Run it with:
    python3 main.py        (Mac)
    py main.py             (Windows)

You don't need to change this file to finish the project. Read it to see how the functions
you write in logic.py are used. All the EXPERIMENTS live in logic.py; this file only asks the
user what to run, calls those functions, and shows the results.

Charts: if the matplotlib package is installed, the program offers to draw a chart after each
experiment. Without it, you still get the tables and the text charts.
"""
import math
import random

import logic

try:
    import matplotlib.pyplot as plt
except ImportError:
    plt = None

BAR_WIDTH = 50          # the longest bar in a text chart is this many characters


# ---------------------------------------------------------------------------
# Calling logic.py
# ---------------------------------------------------------------------------

def call_logic(func, *args):
    """Call one of your logic.py functions and return its result.

    If that function, or one it uses, isn't written yet (it raises NotImplementedError), print
    which one and return None, so the program goes back to the menu instead of crashing.
    """
    try:
        return func(*args)
    except NotImplementedError as err:
        # Each unwritten function raises NotImplementedError("its_name").
        print(f"\n  {err}() isn't written yet in logic.py.")
        print("  Run the tests to see what's left:  python3 -m pytest   (Windows: py -m pytest)")
        return None


# ---------------------------------------------------------------------------
# Asking questions and showing results
# ---------------------------------------------------------------------------

def ask_int(prompt, default, smallest=1, largest=None):
    """Ask for a whole number. Pressing Enter accepts the default."""
    while True:
        text = input(f"  {prompt} [{default:,}]: ").strip().replace(",", "").replace("_", "")
        if text == "":
            return default
        try:
            value = int(text)
        except ValueError:
            print("  Please type a whole number.")
            continue
        if value < smallest or (largest is not None and value > largest):
            limit = f"from {smallest:,} to {largest:,}" if largest is not None else f"at least {smallest:,}"
            print(f"  Please choose a number {limit}.")
            continue
        return value


def text_bars(rows):
    """Print a text bar chart. rows is a list of (label, value) pairs."""
    biggest = max((value for _, value in rows), default=0)
    width = max(len(str(label)) for label, _ in rows)
    for label, value in rows:
        length = round(BAR_WIDTH * value / biggest) if biggest > 0 else 0
        print(f"  {str(label):>{width}} | {'#' * length} {value:,}")


def want_chart():
    """Return True if matplotlib is installed and the user wants a chart."""
    if plt is None:
        return False
    return input("  Show a chart? (y/n) [n]: ").strip().lower().startswith("y")


# ---------------------------------------------------------------------------
# The experiments
# ---------------------------------------------------------------------------

def pi_experiment():
    print("\nThrow random darts at a square with a quarter circle drawn in it.")
    print("The fraction that land inside the circle is about pi/4.\n")
    n = ask_int("How many darts", 100_000)
    estimate = call_logic(logic.estimate_pi, n)
    if estimate is None:
        return
    print(f"\n  Estimate of pi: {estimate:.6f}")
    print(f"  True value:     {math.pi:.6f}")
    print(f"  Error:          {abs(estimate - math.pi):.6f}")


def convergence_experiment():
    print("\nHow much better does the estimate of pi get with more darts?")
    print("Each size is run 50 times, and the errors are averaged.\n")
    sizes = [10, 100, 1_000, 10_000, 100_000]
    errors = []
    print(f"  {'darts':>9}   {'average error':>13}   {'error x sqrt(darts)':>19}")
    for n in sizes:
        error = call_logic(logic.average_pi_error, n, 50)
        if error is None:
            return
        errors.append(error)
        print(f"  {n:>9,}   {error:>13.5f}   {error * math.sqrt(n):>19.3f}")
    print("\n  Each row has 10 times more darts, but the error shrinks by only about 3 times")
    print("  (the square root of 10). That's why the last column stays about the same:")
    print("  100 times more darts makes the estimate only about 10 times more accurate.")
    if want_chart():
        plt.figure()
        plt.loglog(sizes, errors, "o-", label="average error")
        plt.loglog(sizes, [errors[0] * math.sqrt(sizes[0] / n) for n in sizes], "--",
                   label="shrinking like 1 / sqrt(darts)")
        plt.xlabel("number of darts")
        plt.ylabel("average error")
        plt.title("Estimating pi: error vs. number of darts")
        plt.legend()
        plt.show()


def birthday_experiment():
    print("\nIn a room of people, how likely is it that two share a birthday?\n")
    people = ask_int("How many people", 23, smallest=1, largest=400)
    trials = ask_int("How many rooms to simulate", 10_000)
    exact = call_logic(logic.birthday_exact, people)
    if exact is None:
        return
    print(f"\n  Exact:     {exact:.4f}")
    # The exact answer works on its own, so it shows even before birthday_sim is written.
    simulated = call_logic(logic.birthday_sim, people, trials)
    if simulated is not None:
        print(f"  Simulated: {simulated:.4f}")

    sizes = [5, 10, 20, 23, 30, 40, 50, 60]
    exacts, sims = [], []
    if simulated is None:
        print("\n  For other room sizes:\n")
        print(f"  {'people':>6}   {'exact':>6}")
    else:
        print("\n  For other room sizes (2,000 rooms each):\n")
        print(f"  {'people':>6}   {'exact':>6}   {'simulated':>9}")
    for size in sizes:
        exacts.append(logic.birthday_exact(size))
        if simulated is None:
            print(f"  {size:>6}   {exacts[-1]:>6.3f}")
        else:
            sims.append(logic.birthday_sim(size, 2_000))
            print(f"  {size:>6}   {exacts[-1]:>6.3f}   {sims[-1]:>9.3f}")
    if want_chart():
        plt.figure()
        plt.plot(sizes, exacts, "-", label="exact")
        if sims:
            plt.plot(sizes, sims, "o", label="simulated")
        plt.axhline(0.5, color="gray", linestyle=":")
        plt.xlabel("people in the room")
        plt.ylabel("chance two share a birthday")
        plt.title("The birthday problem")
        plt.legend()
        plt.show()


def monty_hall_experiment():
    print("\nThree doors: a car behind one, goats behind the others. You pick a door, the host")
    print("opens a different door with a goat, and offers to let you switch.\n")
    trials = ask_int("How many games", 10_000)
    stay = call_logic(logic.monty_hall, trials, False)
    if stay is None:
        return
    switch = call_logic(logic.monty_hall, trials, True)
    if switch is None:
        return
    print(f"\n  Stay:   won {stay:.4f} of games   (exact: 1/3 = {1 / 3:.4f})")
    print(f"  Switch: won {switch:.4f} of games   (exact: 2/3 = {2 / 3:.4f})\n")
    text_bars([("stay", round(stay * trials)), ("switch", round(switch * trials))])
    if want_chart():
        plt.figure()
        plt.bar(["stay", "switch"], [stay, switch])
        plt.ylabel("fraction of games won")
        plt.title(f"Monty Hall: {trials:,} games each")
        plt.show()


def walk_experiment():
    print("\nA walker takes random steps north, east, south or west.")
    print("How far from the start do they end up, on average?\n")
    trials = ask_int("How many walks for each length", 500)
    lengths = [10, 100, 1_000]
    averages = []
    print(f"\n  {'steps':>6}   {'average distance':>16}   {'sqrt(steps)':>11}   {'ratio':>5}")
    for steps in lengths:
        average = call_logic(logic.average_distance, steps, trials)
        if average is None:
            return
        averages.append(average)
        root = math.sqrt(steps)
        print(f"  {steps:>6,}   {average:>16.2f}   {root:>11.2f}   {average / root:>5.2f}")
    print("\n  Each row has 10 times more steps, but the walker ends up only about 3 times")
    print("  farther (the square root of 10). From the first row to the last, 100 times more")
    print("  steps takes the walker only about 10 times farther: the distance grows like")
    print("  sqrt(steps). The ratio column stays roughly the same, close to 0.89, though any")
    print("  one run can wander a few hundredths either way.")
    if want_chart():
        plt.figure()
        plt.plot(lengths, averages, "o-", label="average distance")
        plt.plot(lengths, [0.886 * math.sqrt(n) for n in lengths], "--", label="0.886 x sqrt(steps)")
        plt.xscale("log")
        plt.yscale("log")
        plt.xlabel("steps")
        plt.ylabel("distance from start")
        plt.title("Random walks")
        plt.legend()
        plt.show()


def dice_experiment():
    print("\nRoll some dice many times and count how often each total comes up.\n")
    num_dice = ask_int("How many dice", 2, smallest=1, largest=10)
    trials = ask_int("How many rolls", 10_000)
    counts = call_logic(logic.dice_sums, num_dice, trials)
    if counts is None:
        return
    print()
    text_bars(sorted(counts.items()))
    if want_chart():
        plt.figure()
        totals = sorted(counts)
        plt.bar(totals, [counts[t] for t in totals])
        plt.xlabel("total")
        plt.ylabel("how often")
        plt.title(f"Totals of {num_dice} dice, {trials:,} rolls")
        plt.show()


def set_seed(settings):
    print("\nWith a seed, every experiment starts from the same 'random' numbers, so running")
    print("the same experiment with the same answers gives exactly the same result again.")
    print("That makes results repeatable. Leave it blank to get different numbers each time.\n")
    text = input("  Seed (a whole number, or blank for none): ").strip()
    if text == "":
        settings["seed"] = None
    else:
        try:
            settings["seed"] = int(text)
        except ValueError:
            print("  That isn't a whole number; the seed is unchanged.")
            return
    print(f"  Seed is now: {settings['seed']}")


# ---------------------------------------------------------------------------
# Main menu
# ---------------------------------------------------------------------------

MENU = [
    ("1", "Estimate pi with darts", pi_experiment),
    ("2", "How fast does the estimate of pi improve?", convergence_experiment),
    ("3", "The birthday problem", birthday_experiment),
    ("4", "The Monty Hall problem", monty_hall_experiment),
    ("5", "Random walks", walk_experiment),
    ("6", "Dice totals", dice_experiment),
]


def main():
    settings = {"seed": None}
    while True:
        print("\n=== Monte Carlo Probability Lab ===")
        for key, title, _ in MENU:
            print(f"  {key}  {title}")
        print(f"  s  Set the random seed (now: {settings['seed']})")
        print("  q  Quit")
        try:
            choice = input("Choose: ").strip().lower()
        except EOFError:
            break
        if choice == "q":
            break
        try:
            if choice == "s":
                set_seed(settings)
                continue
            for key, _, experiment in MENU:
                if choice == key:
                    # Restart the random numbers from the seed, so the same experiment with
                    # the same answers repeats exactly. With no seed, use fresh numbers.
                    random.seed(settings["seed"])
                    experiment()
                    break
            else:
                print("  Please choose one of the options above.")
        except EOFError:          # Ctrl-D (Mac) or Ctrl-Z, Enter (Windows) at a prompt
            break


if __name__ == "__main__":
    main()
