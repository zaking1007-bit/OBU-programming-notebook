"""Monte Carlo Probability Lab: the experiments.

Each experiment answers a probability question by running it many times and counting what
happens. Nothing in this file prints, asks for input or draws a chart; main.py does that and
calls these functions. That is what makes every function here testable with test_logic.py.

Using randomness in this file
-----------------------------
Always call the random module exactly as each docstring says: for example random.random()
or random.randint(1, 6). The tests swap in a "scripted" random module that hands out chosen
numbers in order, so they can check your answer exactly. If you call a different random
function, pass different arguments, or call it more or fewer times than the docstring
describes, the test tells you what it expected.

Use the random module that's already imported at the top of this file (write random.randint,
not "from random import randint"). A test checks this too.
"""
import math
import random

DAYS_IN_YEAR = 365
DOORS = [1, 2, 3]
DIRECTIONS = [(0, 1), (1, 0), (0, -1), (-1, 0)]   


# ---------------------------------------------------------------------------
# Your functions: replace each TODO with working code
# ---------------------------------------------------------------------------

def estimate_pi(n):
    """Estimate pi by throwing n random darts at a square. Return the estimate.

    Picture the square from (0, 0) to (1, 1), with a quarter of a circle of radius 1 drawn
    from the corner at (0, 0). The quarter circle covers pi/4 of the square, so the fraction
    of darts that land inside it is about pi/4.

    For each of the n darts:
      * x = random.random(), then y = random.random()   (in that order)
      * the dart is inside the quarter circle if x*x + y*y <= 1
    Return 4 * (number of darts inside) / n.

    Example: if 3 of 4 darts land inside, estimate_pi(4) returns 4 * 3 / 4 = 3.0.
    With n = 1,000,000 the answer is usually within about 0.002 of pi.
    """
    darts_inside = 0  # Start the counter at zero before any dart has landed inside the circle.

    for dart in range(n):  # Repeat the dart-throw step exactly n times.
        x = random.random()  # Generate a random x-position from 0 to 1.
        y = random.random()  # Generate a random y-position from 0 to 1.
        if x * x + y * y <= 1:  # Check whether the dart falls inside the quarter-circle.
            darts_inside = darts_inside + 1  # Count this dart as a successful hit inside the circle.

    return 4 * darts_inside / n  # Scale the inside fraction to estimate pi using the circle-to-square ratio.


def has_shared_birthday(birthdays):
    """Return True if any two people in the list share a birthday, otherwise False.

    birthdays is a list of day numbers, one per person, such as [12, 200, 12].
    No randomness here.

    Examples:
        has_shared_birthday([12, 200, 12])  returns True
        has_shared_birthday([1, 2, 3])      returns False
        has_shared_birthday([])             returns False

    Hint: a set keeps only one copy of each value.
    """
    seen_birthdays = []  # Keep track of birthdays already encountered in this list.

    for birthday in birthdays:  # Look at each birthday one person at a time.
        if birthday in seen_birthdays:  # If this birthday already appeared, two people share it.
            return True  # Stop immediately because a match has been found.
        seen_birthdays.append(birthday)  # Add this new birthday to the list of seen dates.
    return False  # No duplicate birthday was found after checking every entry.


def birthday_sim(people, trials):
    """Simulate the birthday problem. Return the fraction of trials with a shared birthday.

    For each of the trials:
      * give each of the `people` a birthday with random.randint(1, DAYS_IN_YEAR),
        one person after another
      * use has_shared_birthday to check whether any two match
    Return (trials with a shared birthday) / trials.

    Example: with 23 people the answer is close to 0.507, so it's slightly more likely than
    not that two people in a room of 23 share a birthday.
    """
    shared_count = 0  # Track how many simulated groups contain at least one matching birthday.

    for _ in range(trials):  # Run the simulation for the requested number of trials.
        birthdays = []  # Create a new group of birthdays for this trial.
        for _ in range(people):  # Assign one birthday to each person in the group.
            birthdays.append(random.randint(1, DAYS_IN_YEAR))  # Randomly choose a day in the year.

        if has_shared_birthday(birthdays):  # Check whether this group contains any duplicate birthdays.
            shared_count += 1  # Count this trial as a shared-birthday success.

    return shared_count / trials  # Return the fraction of successful trials.


def birthday_exact(people):
    """Return the exact probability that at least two of `people` share a birthday.

    No randomness here. It's easier to work out the chance that everyone's birthday is
    DIFFERENT, then subtract that from 1:
      * the first person can have any birthday:        365/365
      * the second must avoid the first one's:         364/365
      * the third must avoid both of those:            363/365
      * ... and so on, one fraction per person.
    Multiply those fractions together to get P(all different), and return 1 - P(all different).

    Use DAYS_IN_YEAR rather than typing 365. With more than DAYS_IN_YEAR people, a shared
    birthday is certain (the fractions reach 0 on their own).

    Examples:
        birthday_exact(1)   returns 0.0
        birthday_exact(2)   returns 1/365, about 0.00274
        birthday_exact(23)  returns about 0.5073
    """
    all_different = 1.0  # Start with the probability of everyone being unique before multiplying fractions.

    for k in range(people):  # Multiply in the chance that each new person avoids all previous birthdays.
        all_different *= (DAYS_IN_YEAR - k) / DAYS_IN_YEAR  # Update the probability that all birthdays stay distinct.

    return 1 - all_different  # Subtract the "all different" probability from 1 to get the shared-birthday probability.


def monty_hall_once(switch):
    """Play one round of the Monty Hall game. Return True if the player wins the car.

    There are three doors, numbered 1, 2 and 3. A car is behind one; goats are behind the others.
      1. car = random.randint(1, 3)      (where the car is)
      2. pick = random.randint(1, 3)     (the player's first choice; call randint in this order)
      3. The host opens a door that is NOT the player's pick and does NOT hide the car. If two
         doors qualify, open the lower-numbered one. (Which goat the host shows doesn't change
         who wins, so no randomness is needed here.)
      4. If switch is True, the player changes to the one door that is neither their pick nor
         the opened door. If switch is False, they keep their pick.
    The player wins if their final door is the car's door.

    Example: car = 2 and pick = 1. The host opens door 3. Switching moves the player to door 2,
    so monty_hall_once(True) wins and monty_hall_once(False) loses.
    """
    car = random.randint(1, 3)  # Place the car behind a random door.
    pick = random.randint(1, 3)  # The player chooses a random starting door.

    opened = min(door for door in DOORS if door != pick and door != car)  # Host reveals the lowest-numbered goat door that is not the player's pick or the car.

    if switch:  # If the player switches, they take the only remaining unchosen, unopened door.
        final = 6 - pick - opened  # Calculate the remaining unopened door using the sum of all door numbers.
    else:  # If the player does not switch, they keep their original choice.
        final = pick

    return final == car  # Return True only if the player's final selected door is the car's door.


def monty_hall(trials, switch):
    """Play monty_hall_once(switch) `trials` times. Return the fraction of games won.

    Example: monty_hall(10000, True) is close to 2/3, and monty_hall(10000, False) is close
    to 1/3. Switching really does win twice as often.
    """
    wins = 0  # Count how many rounds are won in the full simulation.

    for _ in range(trials):  # Play the chosen number of independent Monty Hall rounds.
        if monty_hall_once(switch):  # Count a win when the round ends with the car.
            wins += 1  # Add one to the total number of wins.

    return wins / trials  # Return the proportion of wins across all trials.


def random_walk(steps):
    """Take `steps` random steps on a grid, starting at (0, 0). Return the final (x, y).

    For each step, choose a direction with random.choice(DIRECTIONS). Each direction is an
    (dx, dy) pair, such as (1, 0) for east; add dx to x and dy to y.

    Example: if the three directions chosen are (0, 1), (1, 0) and (0, 1), then
    random_walk(3) returns (1, 2).
    random_walk(0) returns (0, 0).
    """
    x = 0  # Start the walk at the horizontal coordinate 0.
    y = 0  # Start the walk at the vertical coordinate 0.

    for _ in range(steps):  # Move once for each step requested.
        dx, dy = random.choice(DIRECTIONS)  # Choose a direction as a (dx, dy) pair.
        x = x + dx  # Shift the x-coordinate by the chosen horizontal movement.
        y = y + dy  # Shift the y-coordinate by the chosen vertical movement.
    return x, y  # Return the final location after all steps have been taken.


def dice_sums(num_dice, trials):
    """Roll `num_dice` dice, `trials` times. Return a dict counting how often each total came up.

    For each trial, roll each die with random.randint(1, 6) and add them up.
    The dict has a key for EVERY possible total, from num_dice (all 1s) to 6 * num_dice
    (all 6s), even totals that never came up (their count is 0).

    Example: rolling 2 dice 3 times and getting (1, 1), (6, 6) and (3, 4) returns
        {2: 1, 3: 0, 4: 0, 5: 0, 6: 0, 7: 1, 8: 0, 9: 0, 10: 0, 11: 0, 12: 1}
    """
    counts = {}  # Create a dictionary to hold the frequency of each total.
    for total in range(num_dice, 6 * num_dice + 1):  # Add every possible total from the minimum roll to the maximum roll.
        counts[total] = 0  # Initialize each total with a count of zero.

    for trial in range(trials):  # Repeat the dice experiment for the requested number of trials.
        roll_total = 0  # Start each trial's sum at zero before rolling the dice.

        for die in range(num_dice):  # Roll each die in the set for this trial.
            roll_total += random.randint(1, 6)  # Add the die's value to the running total.

        counts[roll_total] += 1  # Record one more outcome for the total that just appeared.
    return counts  # Return the frequency map for every possible sum.

# ---------------------------------------------------------------------------
# Provided: experiments built from your functions (read these; you don't need to change them)
# ---------------------------------------------------------------------------

def average_distance(steps, trials):
    """Return the average straight-line distance from the start after `steps` random steps,
    averaged over `trials` separate walks."""
    total = 0.0  
    for _ in range(trials):  
        x, y = random_walk(steps)  
        total += math.sqrt(x * x + y * y)  
    return total / trials  


def average_pi_error(n, repeats):
    """Run estimate_pi(n) `repeats` times. Return the average size of the error, |estimate - pi|."""
    total = 0.0  
    for _ in range(repeats):  
        total += abs(estimate_pi(n) - math.pi)  
    return total / repeats  
