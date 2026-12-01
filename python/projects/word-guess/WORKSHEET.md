# Word Guess: code-reading worksheet

Answer these by reading `main.py` and `logic.py`, and by running the program. Short answers are
fine. Give a function name or line number where a question asks *where*. Write each answer on
the **Answer:** line below its question.

**Name:**

## Running it

**1.** Run `main.py` before you've written anything. What does it print, and why does it stop
there?

**Answer:** `main.py` prints the wordle menu, but says that it is not playable. It stops there because the menu will still run from main.py, but there is nothing in `logic.py` which is the backbone of the code.

**2.** Run the tests with `python3 -m pytest test_logic.py` (Windows: `py -m pytest test_logic.py`).
How many tests are there, and what error do the failures show?

**Answer:** There are 36 tests and they all show `NotImplementedErrors` because the code in `logic.py` has not been implemented by myself yet.

## The game loop

**3.** Where does `main.py` choose the secret word? Which module and function does it use?

**Answer:** It comes from the `main()` loop. The answers list comes from `logic.load_words(...)` earlier in the same file, and then `random.choice(answers)` selects one secret word from that list.

**4.** In `play_round`, what happens to the player's typing before it's passed to
`is_valid_guess`? Why does that mean your functions only ever see lowercase words?

**Answer:** The input text gets stripped and lowered. It makes sure that lower case and uppercase letters are not different strings, but rather seen as the same string. It also makes the next guess go to the next row. 

**5.** How does `play_round` decide the player has won? Does it look at the colors from
`score_guess`, or something else?

**Answer:** It decides if the player won based off of the text, not the color. Inside of `play_round` it visually shows the color, but it checks if the `text == answer` rather than seeing if there are 6 green blocks. 

**6.** Read `call_logic`. If `update_keyboard` isn't written yet, what happens, and which parts of
the game keep working? Why does it print each note only once?

**Answer:** If `update_keyboard` is not written, then `play_round` will print a note and catch the `NotImplementError` and return the dictionary. The game keeps working for the parts that are implemented, The board and scoring still work, The player can still guess and play, but the keyboard display is skipped or left at its previous state.

## The rules file

**7.** Score the guess `geese` against the answer `those` by hand, following the two passes in the
`score_guess` docstring. Why are the first two `e`s gray?

**Answer:** The first two e's are gray because the first pass, the e and s match exactly, so the e would not be yellow, it would just be green. If another e was guessed, then that e would be yellow. 

**8.** Look at the statistics dict described at the top of `logic.py`. After a player wins on
their 4th guess, which number in `guess_counts` goes up?

**Answer:** `3` goes up beause it is the 4th guess because python starts its index from `0` rather than from `1`

**9.** The `record_game` docstring warns that `dict(stats)` still shares the `guess_counts` list.
In your own words, why would that be a problem?

**Answer:** If the new stats dictionary shares the old dict’s list, updating the new game’s count list also changes the original stats. Making a separate list keeps the original list unchanged which is what we want.

**10.** Where is the statistics file stored? What should `load_stats` return the very first time
someone plays, and why?

**Answer:** The statistics are stored in `stats.json`. On the first play, load_stats should return new_stats() so the game can start even though no file exists yet.
