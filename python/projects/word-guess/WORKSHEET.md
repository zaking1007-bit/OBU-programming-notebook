# Word Guess: code-reading worksheet

Answer these by reading `main.py` and `logic.py`, and by running the program. Short answers are
fine. Give a function name or line number where a question asks *where*. Write each answer on
the **Answer:** line below its question.

**Name:**

## Running it

**1.** Run `main.py` before you've written anything. What does it print, and why does it stop
there?

**Answer:**

**2.** Run the tests with `python3 -m pytest test_logic.py` (Windows: `py -m pytest test_logic.py`).
How many tests are there, and what error do the failures show?

**Answer:**

## The game loop

**3.** Where does `main.py` choose the secret word? Which module and function does it use?

**Answer:**

**4.** In `play_round`, what happens to the player's typing before it's passed to
`is_valid_guess`? Why does that mean your functions only ever see lowercase words?

**Answer:**

**5.** How does `play_round` decide the player has won? Does it look at the colors from
`score_guess`, or something else?

**Answer:**

**6.** Read `call_logic`. If `update_keyboard` isn't written yet, what happens, and which parts of
the game keep working? Why does it print each note only once?

**Answer:**

## The rules file

**7.** Score the guess `geese` against the answer `those` by hand, following the two passes in the
`score_guess` docstring. Why are the first two `e`s gray?

**Answer:**

**8.** Look at the statistics dict described at the top of `logic.py`. After a player wins on
their 4th guess, which number in `guess_counts` goes up?

**Answer:**

**9.** The `record_game` docstring warns that `dict(stats)` still shares the `guess_counts` list.
In your own words, why would that be a problem?

**Answer:**

**10.** Where is the statistics file stored? What should `load_stats` return the very first time
someone plays, and why?

**Answer:**
