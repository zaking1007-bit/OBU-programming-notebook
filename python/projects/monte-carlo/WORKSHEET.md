# Monte Carlo Probability Lab: code-reading worksheet

Answer these by reading `main.py`, `logic.py` and `test_logic.py`, and by running the program.
Short answers are fine. Give a function name or line number where a question asks *where*. Write
each answer on the **Answer:** line below its question.

**Name:**

## Running it

**1.** Run `main.py` and choose option 1. What happens? Why doesn't the program crash, even though
`estimate_pi` isn't written yet?

**Answer:** Option 1 calls pi_experiment(), which tries to run estimate_pi through a helper called call_logic(). estimate_pi just raises a NotImplementedError, but call_logic catches it in a try/except. It prints which function is missing and returns None. When pi_experiment gets None back, it stops and sends me back to the main menu, so nothing crashes.

**2.** Run the tests with pytest. How many tests are there, and how many fail? What error do the
failures show, and why?

**Answer:** There are 30 tests, and one passes. The Errors all show `NotImplementedError` because all of the methods in `logic.py` have `raise NotImplementedError` when I have not written the code yet. 

## The menu

**3.** Find `MENU` in `main.py`. What three things does each entry hold? How does `main()` use it to
decide which function to run when you type `4`? 

**Answer:** Each entry in MENU is a tuple with three things:

the choice string the user types (“1”, “2”, etc.)
the title that gets printed on the menu
the experiment function to run

When I type 4, main() loops through MENU until it finds the entry where choice == “4”. Then it runs monty_hall_experiment()

**4.** Read `ask_int`. What happens if you just press Enter? What happens if you type `abc`? Which
lines handle each case?

**Answer:** If I type abc, int(text) can’t convert it and raises a ValueError. The except ValueError: block catches it and prints “Please type a whole number.” Then the while True: loop starts over so I can try again. That’s lines 50–54.

**5.** Read `set_seed`. What does setting a seed do, and why might a scientist want their random
experiment to be repeatable?

**Answer:** Setting a "seed" makes an experiment keep the same number to be repeatable. A scientist might want a random experiment to be repeatable because if an experiment is not repeatable, then the results from one test cannot be verified or proven. 

## Your functions

**6.** Read `average_distance` at the bottom of `logic.py`. Which of your functions does it call, how
many times, and what does it work out?

**Answer:** `average_distance` calls `random_walks` 4 times per trial in the loop in the method. 

**7.** Read the docstring for `estimate_pi`. Why does the function return 4 × (darts inside) / n,
rather than just (darts inside) / n?

**Answer:** It comes down to area. The darts land in a 1×1 square, which has an area of 1. The quarter circle inside it only has an area of π/4. So (darts inside) / n estimates π/4, not π. Multiplying by 4 turns that into an estimate of π.

**8.** Menu option 3 calls three of your functions. Which three, and which one calls another?

**Answer:** Option 3 (birthday_experiment) uses has_shared_birthday, birthday_sim, and birthday_exact. birthday_sim is the one that calls another function. It calls has_shared_birthday to check each room for a repeated birthday. birthday_exact doesn’t call either of the others. It just works out the answer straight from the math formula.

## The tests

**9.** Find `test_estimate_pi_scripted` in `test_logic.py`. For each of the four darts it scripts,
show the arithmetic that decides whether it lands inside the quarter circle.

**Answer:** 
Dart 1: (0.1, 0.2)
0.12+0.22=0.01+0.04=0.05
0.05 ≤1 → inside

Dart 2: (0.9, 0.9)
0.92+0.92=0.81+0.81=1.62
1.62 >1 → outside

Dart 3: (0.5, 0.5)
0.52+0.52=0.25+0.25=0.5
0.5 ≤1 → inside

Dart 4: (0.99, 0.1)
0.992+0.12=0.9801+0.01=0.9901
0.9901 ≤1 → inside

**10.** A test can't check that `estimate_pi(1000)` equals some exact number, because the darts are
random. Describe the two ways the tests get around this.

**Answer:** Seeded test (test_estimate_pi_seeded_close): It sets a fixed seed so the same random numbers come out every time. Then it checks that the result is close to π, within a small tolerance.

Scripted test (test_estimate_pi_scripted): It swaps out the random module for a fake one that gives back darts the test already chose (like the four above). Since the test knows exactly where every dart lands, it can check for an exact answer. Here that’s 3.0, because 3 of the 4 darts land inside.
