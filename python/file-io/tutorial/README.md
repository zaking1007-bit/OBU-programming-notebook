# File Input/Output Tutorial: The Campus Coffee Cart

So far, every program you have written forgets everything the moment it ends. In this in-class
tutorial you will teach a small coffee cart program to **read** its menu and orders from files and
**save** its results to new files, the skills you need for the File Input/Output Lab.

You will work through five short parts. Each part explains one idea, gives you a quick experiment
to try, and then has one to three TODOs to complete in `tutorial.py`.

## Files

| File | What it is | Do you edit it? |
|---|---|---|
| `tutorial.py` | Your code. Complete the numbered TODOs. | **Yes** |
| `data/menu.txt` | A plain text file: one drink per line | No (read it!) |
| `data/orders.csv` | A CSV file of five coffee orders | No (read it!) |
| `output/` | An empty folder. Files your code writes land here. | No |
| `tests/test_tutorial.py` | Self-check tests for every TODO | No |

## How to work

1. Open a terminal **in this folder** (the one that contains `tutorial.py`). File names like
   `data/menu.txt` are **relative paths**: Python looks for them starting from the folder your
   terminal is in. If you run from somewhere else, you will get `FileNotFoundError`.
2. Use the same environment as your labs (`conda activate file-io`, or your `.venv`). If you
   need a new one, `python -m pip install -r requirements.txt` installs pytest.
3. After each TODO:
   - run `python tutorial.py` to see your functions work on the real files, and
   - run `pytest -k part1` (or `part2`, `part3`, ...) to check that part.
4. Open the files in `data/` and `output/` in your editor whenever you want to see what is
   really inside them.

For the experiments, start an interactive Python session by typing `python` in the same terminal.
Type `exit()` to leave it.

---

## Part 1: Reading text files

A **file** is a named sequence of characters (or bytes) saved on disk. To use one, you **open** it,
read or write it, and **close** it. Python's `with` statement closes the file for you, even if
something goes wrong:

```python
with open("data/menu.txt", "r", encoding="utf-8") as f:
    text = f.read()
# the file is closed here, but text is still yours to use
```

- `"r"` is the **mode**: read. (It is the default, but writing it makes your intent clear.)
- `encoding="utf-8"` tells Python how the characters are stored. Always include it; without it,
  the same program can behave differently on Windows and on a Mac.
- `f` is a **file object**. `f.read()` returns the whole file as one string.

A file object is also **iterable**: `for line in f:` hands you one line at a time. Each line
still ends with the newline character `"\n"`, which is why you will use `.strip()` constantly.

**Experiment:**

```python
with open("data/menu.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(repr(line))
```

`repr()` shows the hidden characters. Which line has extra spaces? Which line is blank? What
does a blank line look like?

- [ ] **TODO 1.1**: `read_whole_file(path)` returns the entire file as one string.
- [ ] **TODO 1.2**: `read_menu(path)` returns a list of drink names. Strip each line and skip
      blank ones. For `data/menu.txt` the result is `['Latte', 'Mocha', 'Chai', 'Cold Brew']`.

**Check yourself:** Why does `print(line)` inside the loop leave a blank line between drinks, but
`print(line.strip())` does not?

---

## Part 2: Writing and appending text

To create a file, open it in a **write** mode. The three modes you need:

| Mode | Meaning | If the file exists | If the file does not exist |
|---|---|---|---|
| `"r"` | read | read from the start | `FileNotFoundError` |
| `"w"` | write | **erase it**, then write | create it |
| `"a"` | append | keep it and write at the **end** | create it |

`f.write(text)` writes a string. Unlike `print()`, it does **not** add a newline, so you add
`"\n"` yourself.

**Experiment:**

```python
with open("output/test.txt", "w", encoding="utf-8") as f:
    f.write("first")
    f.write("second\n")
```

Open `output/test.txt` in your editor. Is it what you expected? Now run the same code again with
`"a"` instead of `"w"`, and look again. Then run it once more with `"w"`.

- [ ] **TODO 2.1**: `write_menu(path, drinks)` writes each drink on its own line, replacing
      whatever the file held, and returns how many drinks it wrote.
- [ ] **TODO 2.2**: `add_to_menu(path, drink)` adds one drink to the end of the file without
      erasing the drinks already there.

Run `python tutorial.py`. Part 2 writes two drinks, appends a third, and reads the file back.

**Check yourself:** A program saves a high-score list by opening `scores.txt` in `"w"` mode, but
it should have used `"a"`. What does the player lose? When would `"w"` be the right choice?

---

## Part 3: When files go missing

Opening a file that does not exist in `"r"` mode raises `FileNotFoundError`. A misspelled name,
a file the user deleted, or running from the wrong folder all cause it, so real programs plan
for it with `try`/`except`, just as you already do for `int(input(...))`:

```python
try:
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
except FileNotFoundError:
    text = ""
```

**Experiment:** In the Python session, run `import tutorial` and then
`tutorial.read_menu("data/menus.txt")` (note the typo). Read the last line of the traceback. What
type of error is it, and which file name does it mention?

- [ ] **TODO 3.1**: `safe_read_menu(path)` works like `read_menu`, but returns `[]` if the file
      does not exist. Reuse `read_menu`; don't copy it.

**Check yourself:** Why is it better to catch `FileNotFoundError` than to write a bare
`except:` that catches every error?

---

## Part 4: CSV files

A **CSV** (Comma-Separated Values) file stores a table as text. Each line is a row, commas
separate the columns, and the first line is usually a **header** that names the columns. Open
`data/orders.csv` in your editor:

```text
customer,drink,size,price
Ana,Latte,M,4.25
Ben,Mocha,L,4.75
...
```

You *could* split each line on `","` yourself, but real CSV files contain surprises, such as a
value with a comma inside it, written in quotes (`"Smith, Jr."`). Python's built-in `csv` module
handles all of that. Two rules when opening CSV files:

- Always add `newline=""`, as the `csv` documentation requires:
  `open(path, "r", newline="", encoding="utf-8")`. (Without it, Windows puts a blank line between
  every row you write.)
- Every value you read comes back as a **string**, even `4.25`. Convert numbers yourself.

The `csv` module gives you two ways to read and two ways to write:

| Tool | What you get or give |
|---|---|
| `csv.reader(f)` | each row as a **list**: `['Ana', 'Latte', 'M', '4.25']` (the header is just the first row) |
| `csv.DictReader(f)` | each row as a **dictionary** keyed by the header: `row["price"]` is `'4.25'` (the header row is used up for you) |
| `csv.writer(f)` | `writer.writerow(["Latte", 3])` writes one row from a list |
| `csv.DictWriter(f, fieldnames=[...])` | `writer.writeheader()`, then `writer.writerow({...})` writes a row from a dictionary |

**Experiment:**

```python
import csv
with open("data/orders.csv", "r", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        print(row)
```

Now change `DictReader` to `reader` and run it again. What changed? Which one would you rather
use to add up the prices?

- [ ] **TODO 4.1**: `read_order_rows(path)` returns every row, header included, as a list of
      lists (use `csv.reader`).
- [ ] **TODO 4.2**: `total_sales(path)` adds up the price column with `csv.DictReader` and
      returns it rounded to 2 places (`21.2` for the sample file).
- [ ] **TODO 4.3**: `drink_counts_to_csv(in_path, out_path)` counts how many orders each drink
      has, then writes a report with `csv.writer`:

      ```text
      drink,count
      Latte,3
      Mocha,1
      Chai,1
      ```

      Return the number of drink rows (3). Open `output/drink_counts.csv` afterwards to see it.

**Check yourself:** After `drink_counts_to_csv` runs, `count` was an `int` in your dictionary.
What type is it when you read the report back with `csv.reader`? Why?

---

## Part 5: JSON files

CSV is great for flat tables, but what about a dictionary, or a list of dictionaries? **JSON**
(JavaScript Object Notation) is a text format that looks almost exactly like Python's lists and
dictionaries, and it is the most common way programs and web services exchange data. The `json`
module does all the work:

```python
import json

with open("output/data.json", "w", encoding="utf-8") as f:
    json.dump({"Ana": "Latte"}, f, indent=2)      # Python -> JSON file

with open("output/data.json", "r", encoding="utf-8") as f:
    data = json.load(f)                            # JSON file -> Python
```

`indent=2` makes the file readable by people. Unlike CSV, JSON keeps numbers as numbers and
`true`/`false` as booleans, and it can nest lists and dictionaries inside each other.

**Experiment:**

```python
import json
print(json.dumps({"name": "Ana", "cups": 3, "member": True, "sizes": ("M", "L")}, indent=2))
```

(`json.dumps` with an **s** returns a string instead of writing a file, handy for experiments.)
Compare the output with the Python dictionary. What happened to `True`? To the tuple?

- [ ] **TODO 5.1**: `save_favorites(path, favorites)` saves a dictionary such as
      `{"Ana": "Latte", "Ben": "Mocha"}` as JSON.
- [ ] **TODO 5.2**: `load_favorites(path)` loads it back, or returns `{}` if the file is missing.
- [ ] **TODO 5.3**: `orders_to_json(in_path, out_path)` converts `data/orders.csv` into a JSON
      list of dictionaries, with each price converted to a `float`, and returns the number of
      orders (5). Open `output/orders.json` and compare it with the CSV file.

**Check yourself:** In `output/orders.json`, the price `3.50` became `3.5`. Why? If you had
skipped the `float()` conversion, what would the JSON file show instead?

---

## Wrap-up: from the tutorial to the lab

Run `pytest` one last time; all 13 tests should pass. Every skill you just practiced shows up in
the File Input/Output Lab:

| Tutorial | Lab feature |
|---|---|
| Part 1: `f.read()`, `.splitlines()`, looping over lines | 1.1 Text File Inspector |
| Part 3: `try`/`except FileNotFoundError` | every feature |
| Part 4: `csv.DictReader` and converting strings to numbers | 1.2 CSV Column Statistics, 2.2 Temperature CSV Converter, 4.3 Planet Data Report |
| Part 4: `csv.reader` and `csv.writer` reports | 3.1 Gradebook CSV Report, 3.2 Word Frequency CSV Report |
| Part 5: `json.dump` / `json.load` | 2.1 Shopping List JSON Editor, 4.1 Inventory JSON Save & Load, 4.4 Roster Comparer |
| Part 5: CSV to JSON conversion | 4.2 Student Records CSV to JSON Converter |

**Before you leave, make sure you can answer:**
1. Why should every `open()` be inside a `with` statement?
2. Which mode erases a file, and which one adds to the end?
3. What two keyword arguments do you pass when opening a CSV file?
4. Why does every value from `csv.reader` need converting before you do math with it?
5. Name one thing JSON can store that a CSV file cannot.
