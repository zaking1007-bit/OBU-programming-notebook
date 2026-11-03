# Monte Carlo Probability Lab: code-reading worksheet

Answer these by reading `main.py`, `logic.py` and `test_logic.py`, and by running the program.
Short answers are fine. Give a function name or line number where a question asks *where*. Write
each answer on the **Answer:** line below its question.

**Name:**

## Running it

**1.** Run `main.py` and choose option 1. What happens? Why doesn't the program crash, even though
`estimate_pi` isn't written yet?

**Answer:** Because in `main.py` experiments are written so that the funcitons still run as an experiement with set values, rather than it running with my code where any code will work. 

**2.** Run the tests with pytest. How many tests are there, and how many fail? What error do the
failures show, and why?

**Answer:** There are 30 tests, and one passes. The Errors all show `NotImplementedError` because all of the methods in `logic.py` have `raise NotImplementedError` when I have not written the code yet. 

## The menu

**3.** Find `MENU` in `main.py`. What three things does each entry hold? How does `main()` use it to
decide which function to run when you type `4`? 

**Answer:** `MENU` holds the input number (1, 2, 3, 4...), the text that the `MENU` prints, and then lastly the method that the menu calls if the user selects the number. When the user typess `4`, the `MENU ` will then run `monty_hall_experiment`.

**4.** Read `ask_int`. What happens if you just press Enter? What happens if you type `abc`? Which
lines handle each case?

**Answer:** If the user presses enter while in `ask_int`, the function will just return `default` from the method. 

**5.** Read `set_seed`. What does setting a seed do, and why might a scientist want their random
experiment to be repeatable?

**Answer:** Setting a "seed" makes an experiment keep the same number to be repeatable. A scientist might want a random experiment to be repeatable because if an experiment is not repeatable, then the results from one test cannot be verified or proven. 

## Your functions

**6.** Read `average_distance` at the bottom of `logic.py`. Which of your functions does it call, how
many times, and what does it work out?

**Answer:** `average_distance` calls `random_walks` 4 times per trial in the loop in the method. 

**7.** Read the docstring for `estimate_pi`. Why does the function return 4 × (darts inside) / n,
rather than just (darts inside) / n?

**Answer:** Because the function only looks for the darts in a quarter square, but he dart board has 4 quarter squares rather than just one. 

**8.** Menu option 3 calls three of your functions. Which three, and which one calls another?

**Answer:** Menu option 3 calls all of the birthday functions (`has_shared_birthday`, `birthday_sim`, and `birthday_exact`). `birthday_exact` calls the other birthday funcitons. 

## The tests

**9.** Find `test_estimate_pi_scripted` in `test_logic.py`. For each of the four darts it scripts,
show the arithmetic that decides whether it lands inside the quarter circle.

**Answer:**

**10.** A test can't check that `estimate_pi(1000)` equals some exact number, because the darts are
random. Describe the two ways the tests get around this.

**Answer:**
