"""CIS 1703 - File Input/Output Tutorial: The Campus Coffee Cart.

Complete the numbered TODOs in order, following README.md. After each
part, run this file to see your functions work on the files in data/:

    python tutorial.py

and run the self-check tests:

    pytest

Files your code writes go in the output/ folder, so the files in data/
never change.
"""

import csv
import json


# ---------------------------------------------------------------------------
# Part 1: Reading text files
# ---------------------------------------------------------------------------

def read_whole_file(path):
    """TODO 1.1: Return the entire contents of a text file as one string."""
    # Hint: with open(path, "r", encoding="utf-8") as f:
    #           return f.read()
    with open(path, "r", encoding="utf-8") as f:
        return f.read()
    

def read_menu(path):
    """TODO 1.2: Return a list of drink names, one per line of the file.

    Strip whitespace (including the newline) from each line and skip
    lines that are blank.
    """
    # Hint: a file object is iterable. `for line in f:` gives you one
    # line at a time, and each line still ends with "\n".
    drinks = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            cleaned = line.strip()
            if cleaned:  # skips empty lines
                drinks.append(cleaned)
    return drinks  


# ---------------------------------------------------------------------------
# Part 2: Writing and appending text
# ---------------------------------------------------------------------------

def write_menu(path, drinks):
    """TODO 2.1: Write each drink on its own line, replacing the file.

    Returns the number of drinks written.
    """
    # Hint: open the file in "w" mode. f.write() does NOT add a newline
    # for you, so write drink + "\n".
    with open(path, "w", encoding="utf-8") as f:
        for drink in drinks:
            f.write(drink + "\n")
    return len(drinks) 
#The function changes something out in the world — the disk — and that change is invisible 
# from inside your program. Without a return value, the caller is flying blind


def add_to_menu(path, drink):
    """TODO 2.2: Add one drink to the end of the file without erasing it."""
    # Hint: which mode adds to the end of a file instead of replacing it?
    with open(path, "a", encoding="utf-8") as f:
        f.write(drink + "\n")


# ---------------------------------------------------------------------------
# Part 3: When files go missing
# ---------------------------------------------------------------------------

def safe_read_menu(path):
    """TODO 3.1: Like read_menu, but return [] if the file does not exist."""
    # Hint: call read_menu(path) inside try, and catch FileNotFoundError.

    try:
        get_file = read_menu(path)
        return get_file
    except FileNotFoundError:
        return [] 


# ---------------------------------------------------------------------------
# Part 4: CSV files
# ---------------------------------------------------------------------------

def read_order_rows(path):
    """TODO 4.1: Return every row of a CSV file (header included) as a list of lists."""
    # Hint: open CSV files with newline="" as well as encoding="utf-8".
    # csv.reader(f) gives one list of strings per row; list() collects them.
    with open(path, "r", newline="", encoding="utf-8") as f:
        return list(csv.reader(f))


def total_sales(path):
    """TODO 4.2: Return the sum of the price column, rounded to 2 places."""
    # Hint: csv.DictReader(f) skips the header for you and gives each row
    # as a dictionary, so row["price"] is the price, as a string.
    total_price = 0.0
    with open(path, "r", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            total_price = total_price + float(row["price"]) # gets the price from the row in the reader, and then adds it to the total price
        return round(total_price, 2)
    

def drink_counts_to_csv(in_path, out_path):
    """TODO 4.3: Count orders per drink and save them as a CSV report.

    The report has the header drink,count and one row per drink, in the
    order each drink first appears. Returns the number of drink rows.
    """
    # Hint: step 1 reads in_path and builds a counts dictionary with
    # counts.get(drink, 0) + 1. Step 2 opens out_path in "w" mode,
    # makes writer = csv.writer(f), and calls writer.writerow([...])
    # once for the header and once per drink.
    counts = {}

    with open(in_path, "r", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            drink = row["drink"]
            counts[drink] = counts.get(drink, 0) + 1

    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["drink", "count"])
        for drink, count in counts.items():
            writer.writerow([drink, count])
            
    return len(counts)

# ---------------------------------------------------------------------------
# Part 5: JSON files
# ---------------------------------------------------------------------------

def save_favorites(path, favorites):
    """TODO 5.1: Save a dictionary of customer -> favorite drink as JSON."""
    # Hint: json.dump(favorites, f, indent=2)
    with open(path, "w", encoding="utf -8") as f:
        json.dump(favorites, f, indent=2)


def load_favorites(path):
    """TODO 5.2: Load the favorites dictionary, or return {} if the file is missing."""
    # Hint: json.load(f) inside a try block.
    try:
        with open(path, "r", encoding="utf -8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def orders_to_json(in_path, out_path):
    """TODO 5.3: Convert the orders CSV to a JSON list of dictionaries.

    Each dictionary has the keys customer, drink, size, and price, with
    price converted to a float. Returns the number of orders written.
    """
    # Hint: each DictReader row is already a dictionary. Fix its price
    # with float(), append it to a list, then json.dump the whole list.
    orders = [] 
    with open(in_path, "r", encoding="utf -8") as f:
        for row in csv.DictReader(f):
            row["price"] = float(row["price"])
            orders.append(row)

    with open(out_path, "w", encoding="utf -8") as f:
        json.dump(orders, f, indent=2)

    return len(orders)


# ---------------------------------------------------------------------------
# Demo: run each part on the sample files (you do not need to edit this)
# ---------------------------------------------------------------------------

def show(label, func, *args):
    """Call func(*args) and print the result, or a reminder if it is not done yet."""
    try:
        result = func(*args)
    except NotImplementedError as error:
        print(f"{label}: ({error} is not finished yet)")
        return
    except Exception as error:
        print(f"{label}: raised {type(error).__name__}: {error}")
        return
    print(f"{label}: {result!r}")


def main():
    print("=== Part 1: Reading text files ===")
    show("read_whole_file", read_whole_file, "data/menu.txt")
    show("read_menu", read_menu, "data/menu.txt")

    print("\n=== Part 2: Writing and appending text ===")
    show("write_menu", write_menu, "output/new_menu.txt", ["Espresso", "Cold Brew"])
    show("add_to_menu", add_to_menu, "output/new_menu.txt", "Matcha Latte")
    show("output/new_menu.txt now holds", read_menu, "output/new_menu.txt")

    print("\n=== Part 3: When files go missing ===")
    show("safe_read_menu (missing file)", safe_read_menu, "data/no_such_menu.txt")

    print("\n=== Part 4: CSV files ===")
    show("read_order_rows", read_order_rows, "data/orders.csv")
    show("total_sales", total_sales, "data/orders.csv")
    show("drink_counts_to_csv", drink_counts_to_csv, "data/orders.csv", "output/drink_counts.csv")

    print("\n=== Part 5: JSON files ===")
    show("save_favorites", save_favorites, "output/favorites.json", {"Ana": "Latte", "Ben": "Mocha"})
    show("load_favorites", load_favorites, "output/favorites.json")
    show("orders_to_json", orders_to_json, "data/orders.csv", "output/orders.json")


if __name__ == "__main__":
    main()
