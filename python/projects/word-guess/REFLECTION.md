# Word Guess: reflection

**Name:** Zachary King

**Repeated letters.** How did you get `score_guess` to handle repeated letters? Which test case
convinced you your first approach was wrong (if one did)?

`leftover[answer[index]] = leftover.get(answer[index], 0) + 1 `

This part is what checked if there were duplicate letters. It basically look at the "value" of the letter and makes sure that Green outweighs yellow, but yellow outweighs gray. 

**What was hard?** Which function or idea took you the longest, and why?

`score_guess` was the hardest for me. The duplicate letter section took me a long time, because it was hard to connect the count of the letter, to the index, and then to the color. This section was very hard. 

**A bug you fixed.** What did you see go wrong (a failing test, something odd in the game), how did
you track down the cause, and what did you change?

In `record_games`, I was using `list(stats)` instead of `dict(stats)`. This bug took me a while to figure out because we are getting the items from the dictionary with `[]` and that kept making me think that I was working with a list rather than a dictionary. It was silly, but it was a bug that I had to work through.

**Your extension** (required for a second project, optional for a first): which one did you choose,
and how did you test it?

I chose to do the Word of the Day extension. I tested this by testing three things:
1. The current date
2. A later date
3. If the code wraps around 

I used the start date the Wordle started with, and then the later date, I used the same code, but just adjusted the date to the next day. I used three words in the "answers" so that I would not have to loop through all of the words in the word list. 