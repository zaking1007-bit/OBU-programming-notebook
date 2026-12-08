"""CIS 1703 - Testing Tutorial: The Campus Bookstore.

These are the bookstore's functions. Most of them are already written, and
your job is to TEST them: write tests in test_logic.py that check they work,
and that would catch them if they broke.

Two exceptions, which the README walks you through:
  * Part 3: one function here has a bug. Your tests will find it, and then
    you fix it.
  * Part 6: buyback_price() isn't written yet. You write its tests FIRST,
    then the function.
"""

FREE_SHIPPING_AT = 50.00   # orders of this much or more ship free
SHIPPING_FEE = 5.99        # what smaller orders pay for shipping

BUYBACK_RATES = {"good": 0.50, "fair": 0.25}   # share of the price paid back for a used book


# --- Part 1 ---------------------------------------------------------------

def apply_discount(price, percent):
    """Return the price after taking `percent` percent off, rounded to cents.

    Example: apply_discount(20.00, 25) returns 15.0
    """
    return round(price * (1 - percent / 100), 2)


# --- Part 2 ---------------------------------------------------------------

def cart_total(cart):
    """Return the total cost of a cart, rounded to cents.

    A cart is a list of items, and each item is a dictionary with a
    "title", a "price" (for one copy) and a "qty" (how many copies).
    An empty cart costs 0.

    Example: cart_total([{"title": "Notebook", "price": 3.50, "qty": 2},
                         {"title": "Pen", "price": 1.25, "qty": 4}]) returns 12.0
    """
    total = 0
    for item in cart:
        total += item["price"] * item["qty"]
    return round(total, 2)


# --- Part 3 ---------------------------------------------------------------

def shipping_cost(subtotal):
    """Return the shipping cost for an order.

    Orders of FREE_SHIPPING_AT ($50.00) or more ship free. Smaller orders pay
    SHIPPING_FEE ($5.99). An empty order (a subtotal of 0) has nothing to
    ship, so it costs 0.

    Examples: shipping_cost(75.00) returns 0.0
              shipping_cost(20.00) returns 5.99
    """
    if subtotal == 0:
        return 0.0
    if subtotal > FREE_SHIPPING_AT:
        return 0.0
    return SHIPPING_FEE


# --- Part 4 ---------------------------------------------------------------

def average_rating(ratings):
    """Return the average of a list of star ratings (1 to 5).

    A book with no ratings yet averages 0.0.

    Example: average_rating([4, 5, 3]) returns 4.0
    """
    if len(ratings) == 0:
        return 0.0
    return sum(ratings) / len(ratings)


# --- Part 5 ---------------------------------------------------------------

def restock(inventory, title, qty):
    """Return a NEW inventory with `qty` more copies of `title`.

    `inventory` is a dictionary of title -> number of copies on the shelf.
    A title that isn't in the inventory yet is added. The inventory you pass
    in must not change.

    Example: restock({"Dune": 2}, "Dune", 3) returns {"Dune": 5}
    """
    new_inventory = dict(inventory)
    new_inventory[title] = new_inventory.get(title, 0) + qty
    return new_inventory


def low_stock(inventory, limit):
    """Return the titles with fewer than `limit` copies, in alphabetical order.

    Example: low_stock({"Dune": 1, "Emma": 7, "Beloved": 0}, 3) returns ["Beloved", "Dune"]
    """
    titles = []
    for title, count in inventory.items():
        if count < limit:
            titles.append(title)
    return sorted(titles)


# --- Part 6 ---------------------------------------------------------------

def buyback_price(price, condition):
    """TODO 6.2: Return what the bookstore pays for a used book, rounded to cents.

    A book in "good" condition gets 50% of `price` back, and one in "fair"
    condition gets 25% (see BUYBACK_RATES). Any other condition gets 0.0.
    Capital letters don't matter: "Good" and "GOOD" count as "good".

    Example: buyback_price(40.00, "good") returns 20.0

    Write your Part 6 tests in test_logic.py BEFORE you write this function.
    """
    raise NotImplementedError("buyback_price")
