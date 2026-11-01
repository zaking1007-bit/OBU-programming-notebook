# Monte Carlo Probability Lab: code-reading worksheet

Answer these by reading `main.py`, `logic.py` and `test_logic.py`, and by running the program.
Short answers are fine. Give a function name or line number where a question asks *where*. Write
each answer on the **Answer:** line below its question.

**Name:**

## Running it

**1.** Run `main.py` and choose option 1. What happens? Why doesn't the program crash, even though
`estimate_pi` isn't written yet?

**Answer:**

**2.** Run the tests with pytest. How many tests are there, and how many fail? What error do the
failures show, and why?

**Answer:**

## The menu

**3.** Find `MENU` in `main.py`. What three things does each entry hold? How does `main()` use it to
decide which function to run when you type `4`?

**Answer:**

**4.** Read `ask_int`. What happens if you just press Enter? What happens if you type `abc`? Which
lines handle each case?

**Answer:**

**5.** Read `set_seed`. What does setting a seed do, and why might a scientist want their random
experiment to be repeatable?

**Answer:**

## Your functions

**6.** Read `average_distance` at the bottom of `logic.py`. Which of your functions does it call, how
many times, and what does it work out?

**Answer:**

**7.** Read the docstring for `estimate_pi`. Why does the function return 4 × (darts inside) / n,
rather than just (darts inside) / n?

**Answer:**

**8.** Menu option 3 calls three of your functions. Which three, and which one calls another?

**Answer:**

## The tests

**9.** Find `test_estimate_pi_scripted` in `test_logic.py`. For each of the four darts it scripts,
show the arithmetic that decides whether it lands inside the quarter circle.

**Answer:**

**10.** A test can't check that `estimate_pi(1000)` equals some exact number, because the darts are
random. Describe the two ways the tests get around this.

**Answer:**
