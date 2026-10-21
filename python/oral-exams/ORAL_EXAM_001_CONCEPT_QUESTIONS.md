# CIS 1703 Oral Exam: Concept Question Pool

Every concept question on your oral exam comes from this list. If you can answer all of them and explain *why*, you are ready for the concept part.

## How the oral exam works

The oral exam is a 20-minute conversation with me, one on one. It has two parts.

| Part | About how long | What you'll do |
| --- | --- | --- |
| Concept | 7 minutes | Answer 3 questions from this list: one "explain it," one "trace the code," and one "find the bug" |
| Demonstration | 11 minutes | Work with your own midterm code: explain a piece of it, change it to do something new, and write a short new function from scratch |

The concept questions cover the **Arithmetic Operations Lab**, the **String Operations Lab**, and the skills listed in the midterm prep guide. You will get at least one arithmetic question and at least one strings question, but you won't know which ones ahead of time.

Every student gets the same three kinds of concept question, though the topics differ. You won't get two questions that test the same idea.

After each answer I'll ask one follow-up question, usually the one printed under it in this list. Some are like "Why?", "What if the number were negative?", or "How would you fix it?" The follow-up matters as much as the first answer.

## How you'll be graded

Each of the six tasks (three concept questions, three demonstration tasks) gets a score from 1 to 4. You're graded on how well you reason, not only on whether the final answer is right.

| Score | What it looks like |
| --- | --- |
| 4 | Correct and clearly explained without hints, and you answer the follow-up question without help |
| 3 | Mostly correct with small gaps, and you recover with a small hint |
| 2 | Partly correct, but you need a lot of hints or have a misunderstanding |
| 1 | You can't explain your reasoning or fix your mistakes |

I listen for four things:

- **Correct:** Is the answer right?
- **Why:** Can you explain why it works, not just what it does?
- **Flexible:** Can you handle a changed question, such as a new input or an edge case?
- **Clear:** Can you explain it in words someone else can follow?

Correct counts most. A right answer explained a little awkwardly scores higher than a smooth explanation of a wrong one.

Thinking out loud helps you. If you get stuck partway, say what you know and what you'd try next. A correct plan explained well can still earn a 3.

## Arithmetic: Explain it

Explain what each operator or function does and why. Give an example of your own if it helps. The follow-up under each question is one you might hear next.

**A1.** What's the difference between `/`, `//`, and `%`? What do `17 / 5`, `17 // 5`, and `17 % 5` give?

- Follow-up: What do `-7 // 2` and `-7 % 2` give, and why?

**A2.** What's the difference between an `int` and a `float`? What do `7 + 2.0` and `int("42") + 1` give?

- Follow-up: What happens with `int("3.5")`, and how could you get `3` from the string `"3.5"`?

**A3.** `input()` always returns a string. Why does that matter when you want to do arithmetic? What do `"5" + "3"` and `"5" * 3` give?

- Follow-up: What happens with `float("abc")`, and how can a program keep from crashing on it?

**A4.** What happens when you run `10 / 0`? What about `10 % 0`? How do you protect a function from this?

- Follow-up: Does the check have to come before the division? Why?

## Arithmetic: Trace the code

Work out the result without running the code, and say each step out loud as you go.

**A5.** What do `10 - 2 * 3 ** 2` and `-2 ** 2` give?

- Follow-up: How would you write "negative 2, squared"?

**A6.** What is `total` at the end?

```python
total = 0
for n in range(1, 11):
    if n % 3 == 0:
        total += n
```

- Follow-up: What if the condition were `n % 3 == 1`?

**A7.** What does `round((100 - 32) * 5 / 9, 2)` give? What would it give without the parentheses around `100 - 32`?

- Follow-up: Write the formula that converts Celsius to Fahrenheit.

**A8.** What is `total` at the end?

```python
n = 472
total = 0
while n > 0:
    total += n % 10
    n = n // 10
```

- Follow-up: What if `n` starts at `0`? What if the last line used `/` instead of `//`?

## Arithmetic: Find the bug

Each function has at least one bug. Say what it actually returns, explain why, and say how you'd fix it.

**A9.** `average(3, 3, 3)` should return `3.0`.

```python
def average(a, b, c):
    return a + b + c / 3
```

- Follow-up: Why is the answer a float even when all three inputs are ints?

**A10.** `score_line(87)` should return `"Score: 87%"`.

```python
def score_line(score):
    return "Score: " + score + "%"
```

- Follow-up: How would you show `87.456` with one decimal place?

**A11.** `analyze(10, 0)` should return the error message, not crash.

```python
def analyze(num, divisor):
    quotient = num // divisor
    if divisor == 0:
        return "Error: Cannot divide by zero."
    return f"Quotient: {quotient}"
```

- Follow-up: Which line actually crashes, and what is the error called?

**A12.** `sign(0)` should return `"Zero"`.

```python
def sign(num):
    if num >= 0:
        return "Positive"
    elif num == 0:
        return "Zero"
    else:
        return "Negative"
```

- Follow-up: Fix it two different ways.

## Strings: Explain it

**S1.** What's the difference between `.find()`, `.count()`, and the `in` operator? What does each return?

- Follow-up: What do `"banana".count("ana")` and `"banana".find("na")` give?

**S2.** For `text = "Hello"`, what are `text[0]`, `text[-1]`, and `len(text)`? What happens with `text[5]`?

- Follow-up: What would `text[0]` do if `text` were the empty string `""`, and how should a function handle that?

**S3.** What do `.strip()`, `.lower()`, `.upper()`, `.capitalize()`, and `.title()` do? What do `"  hELLO wORLD ".strip().capitalize()` and `"  hELLO wORLD ".strip().title()` give?

- Follow-up: Does `.strip()` remove the spaces in the middle of `"a  b"`?

**S4.** What do `.isalpha()`, `.isdigit()`, `.isalnum()`, and `.isspace()` each check? What does each return for `"abc123"`?

- Follow-up: What does `"-5".isdigit()` return? What does that mean if you use it to check for a number?

## Strings: Trace the code

**S5.** For `word = "Python"`, what do `word[1:4]`, `word[-2:]`, and `word[::-1]` give?

- Follow-up: What is the difference between `word[10]` and `word[2:10]`?

**S6.** What is `result` at the end?

```python
result = ""
for ch in "a1b2c3":
    if ch.isdigit():
        result = ch + result
```

- Follow-up: What if the last line were `result = result + ch`?

**S7.** For `s = "the cat and the hat"`, what do `s.count("the")`, `s.find("at")`, and `s.replace("the", "a")` give?

- Follow-up: What is `s` after the `replace`? Why?

**S8.** What is `cleaned` for `text = "Race car!"`, and is the text a palindrome?

```python
cleaned = ""
for ch in text.lower():
    if ch.isalnum():
        cleaned += ch
print(cleaned == cleaned[::-1])
```

- Follow-up: What would change for `"A1b 1a"` if the check were `ch.isalpha()` instead of `ch.isalnum()`?

## Strings: Find the bug

**S9.** `count_vowels("apple")` should return `2`. Why doesn't it?

```python
def count_vowels(text):
    count = 0
    for ch in text:
        if ch in "aeiou":
            count += 1
        return count
```

- Follow-up: What does it return for the empty string `""`, and why?

**S10.** `clean_name("  sam ")` should return `"Sam"`.

```python
def clean_name(name):
    name.strip()
    name.capitalize()
    return name
```

- Follow-up: Fix it in a single line.

**S11.** For an empty string, `inspect("")` should return two lines, `First:` and `Last:`, with nothing after either colon. Instead it crashes.

```python
def inspect(text):
    first = text[0]
    last = text[-1]
    return f"First: {first}\nLast: {last}"
```

- Follow-up: Where should the check for an empty string go?

**S12.** `wants_more(" Yes")` should return `True`.

```python
def wants_more(answer):
    return answer == "yes"
```

- Follow-up: Which string methods fix it, and does the order you call them in matter?

## How to prepare

**For the concept part:**

1. Answer each question out loud, as if you were explaining it to a classmate. Writing an answer down is not the same as saying it.
2. Then check yourself by running the code in Python. If you were wrong, figure out *why* before you move on.
3. Answer the follow-up too. Then make up a follow-up of your own: change a number, try a negative or an empty string, or ask "what if this line were missing?"
4. Practice with a partner. Take turns asking questions from this list and pushing each other with "Why?"

**For the demonstration part:**

1. Reread your own midterm code, `python/midterm/src/main.py`. Be ready to explain any line: what it does, why it's there, and what would break without it.
2. Pick a function and change it. For example, add a parameter, change the output, or handle a new edge case. Then test your change.
3. Practice writing a short new function from scratch in about 4 minutes, using the same skills as the labs: arithmetic with `//` and `%`, string methods, slicing, and loops that build a result.
4. Talk while you code. Explain your plan before you start typing.
