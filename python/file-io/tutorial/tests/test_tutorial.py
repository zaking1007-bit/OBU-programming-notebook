"""Self-check tests for the File Input/Output Tutorial.

Run them with `pytest`, or one part at a time with `pytest -k part1`
(part2, part3, ...). Each test writes its files into a temporary folder,
so your data/ and output/ folders are never touched.
"""

import csv
import json

from tutorial import (
    read_whole_file,
    read_menu,
    write_menu,
    add_to_menu,
    safe_read_menu,
    read_order_rows,
    total_sales,
    drink_counts_to_csv,
    save_favorites,
    load_favorites,
    orders_to_json,
)


MENU = "Latte\nMocha  \n\nChai\nCold Brew\n"
ORDERS = (
    "customer,drink,size,price\n"
    "Ana,Latte,M,4.25\nBen,Mocha,L,4.75\nCara,Latte,S,3.50\n"
    "Dev,Chai,M,3.95\nEli,Latte,L,4.75\n"
)


def make_file(tmp_path, name, text):
    path = tmp_path / name
    path.write_text(text, encoding="utf-8")
    return str(path)


def test_part1_read_whole_file(tmp_path):
    assert read_whole_file(make_file(tmp_path, "menu.txt", MENU)) == MENU


def test_part1_read_menu(tmp_path):
    assert read_menu(make_file(tmp_path, "menu.txt", MENU)) == ["Latte", "Mocha", "Chai", "Cold Brew"]


def test_part2_write_menu(tmp_path):
    path = tmp_path / "new_menu.txt"
    assert write_menu(str(path), ["Espresso", "Cold Brew"]) == 2
    assert path.read_text(encoding="utf-8") == "Espresso\nCold Brew\n"


def test_part2_write_menu_replaces_old_contents(tmp_path):
    path = tmp_path / "new_menu.txt"
    write_menu(str(path), ["Espresso", "Cold Brew"])
    write_menu(str(path), ["Tea"])
    assert path.read_text(encoding="utf-8") == "Tea\n"


def test_part2_add_to_menu_keeps_old_contents(tmp_path):
    path = tmp_path / "new_menu.txt"
    write_menu(str(path), ["Espresso"])
    add_to_menu(str(path), "Matcha Latte")
    add_to_menu(str(path), "Chai")
    assert path.read_text(encoding="utf-8") == "Espresso\nMatcha Latte\nChai\n"


def test_part3_safe_read_menu_missing_file(tmp_path):
    assert safe_read_menu(str(tmp_path / "no_such_menu.txt")) == []


def test_part3_safe_read_menu_existing_file(tmp_path):
    assert safe_read_menu(make_file(tmp_path, "menu.txt", MENU)) == ["Latte", "Mocha", "Chai", "Cold Brew"]


def test_part4_read_order_rows(tmp_path):
    rows = read_order_rows(make_file(tmp_path, "orders.csv", ORDERS))
    assert rows[0] == ["customer", "drink", "size", "price"]
    assert rows[1] == ["Ana", "Latte", "M", "4.25"]
    assert len(rows) == 6


def test_part4_total_sales(tmp_path):
    assert total_sales(make_file(tmp_path, "orders.csv", ORDERS)) == 21.2


def test_part4_drink_counts_to_csv(tmp_path):
    in_path = make_file(tmp_path, "orders.csv", ORDERS)
    out_path = tmp_path / "drink_counts.csv"
    assert drink_counts_to_csv(in_path, str(out_path)) == 3
    with open(out_path, "r", newline="", encoding="utf-8") as f:
        assert list(csv.reader(f)) == [["drink", "count"], ["Latte", "3"], ["Mocha", "1"], ["Chai", "1"]]


def test_part5_save_and_load_favorites(tmp_path):
    path = str(tmp_path / "favorites.json")
    save_favorites(path, {"Ana": "Latte", "Ben": "Mocha"})
    with open(path, "r", encoding="utf-8") as f:
        assert json.load(f) == {"Ana": "Latte", "Ben": "Mocha"}
    assert load_favorites(path) == {"Ana": "Latte", "Ben": "Mocha"}


def test_part5_load_favorites_missing_file(tmp_path):
    assert load_favorites(str(tmp_path / "missing.json")) == {}


def test_part5_orders_to_json(tmp_path):
    in_path = make_file(tmp_path, "orders.csv", ORDERS)
    out_path = str(tmp_path / "orders.json")
    assert orders_to_json(in_path, out_path) == 5
    with open(out_path, "r", encoding="utf-8") as f:
        orders = json.load(f)
    assert orders[0] == {"customer": "Ana", "drink": "Latte", "size": "M", "price": 4.25}
    assert orders[2]["price"] == 3.5
    assert len(orders) == 5
