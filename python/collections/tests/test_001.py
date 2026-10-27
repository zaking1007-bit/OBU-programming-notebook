"""Unit tests for the pure logic functions in src/main.py.

Test cases are derived from the Pure Function Examples in PRD.md, plus
checks that no function modifies the collections passed to it.
Every test here is expected to fail with NotImplementedError until each
function is implemented.
"""

import copy

import pytest

from main import (
    list_stats,
    format_record,
    add_item,
    remove_item,
    rotate_list,
    chunk_list,
    word_frequencies,
    compare_rosters,
    student_averages,
    restock_list,
    inventory_value,
    inventory_restock_report,
    transpose,
    group_anagrams,
)


INVENTORY = {
    "pencils": (120, 0.25),
    "notebooks": (8, 2.5),
    "erasers": (3, 0.75),
    "folders": (15, 1.2),
}


# ---------------------------------------------------------------------------
# Level 1: List & Tuple Basics
# ---------------------------------------------------------------------------

class TestListStats:
    def test_integers(self):
        assert list_stats([4, 8, 15, 16, 23, 42]) == (
            "Count: 6\nSum: 108\nMin: 4\nMax: 42\nAverage: 18.0"
        )

    def test_mixed_floats_and_negatives(self):
        assert list_stats([2.5, -1, 3]) == (
            "Count: 3\nSum: 4.5\nMin: -1\nMax: 3\nAverage: 1.5"
        )

    def test_average_rounded(self):
        assert list_stats([10, 20, 25]) == (
            "Count: 3\nSum: 55\nMin: 10\nMax: 25\nAverage: 18.33"
        )

    def test_empty_list(self):
        assert list_stats([]) == "Error: The list is empty."


class TestFormatRecord:
    def test_float_gpa(self):
        assert format_record(("Ada Lovelace", 1001, 3.9)) == (
            "Name: Ada Lovelace\nStudent ID: 1001\nGPA: 3.90"
        )

    def test_int_gpa(self):
        assert format_record(("Grace Hopper", 2002, 4)) == (
            "Name: Grace Hopper\nStudent ID: 2002\nGPA: 4.00"
        )

    def test_wrong_length(self):
        assert format_record(("Alan Turing", 3003)) == (
            "Error: Record must contain exactly 3 values (name, student_id, gpa)."
        )


# ---------------------------------------------------------------------------
# Level 2: List Manipulation & Slicing
# ---------------------------------------------------------------------------

class TestAddItem:
    def test_add_new_item(self):
        assert add_item(["milk", "eggs"], "bread") == ["milk", "eggs", "bread"]

    def test_add_duplicate(self):
        assert add_item(["milk", "eggs"], "milk") == ["milk", "eggs"]

    def test_add_to_empty(self):
        assert add_item([], "apples") == ["apples"]


class TestRemoveItem:
    def test_remove_present(self):
        assert remove_item(["milk", "eggs", "bread"], "eggs") == ["milk", "bread"]

    def test_remove_missing(self):
        assert remove_item(["milk"], "butter") == ["milk"]


class TestRotateList:
    def test_rotate_right(self):
        assert rotate_list([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]

    def test_rotate_left(self):
        assert rotate_list([1, 2, 3, 4, 5], -1) == [2, 3, 4, 5, 1]

    def test_rotate_more_than_length(self):
        assert rotate_list([1, 2, 3], 7) == [3, 1, 2]

    def test_rotate_empty(self):
        assert rotate_list([], 3) == []


class TestChunkList:
    def test_uneven_chunks(self):
        assert chunk_list([1, 2, 3, 4, 5, 6, 7], 3) == [[1, 2, 3], [4, 5, 6], [7]]

    def test_even_chunks(self):
        assert chunk_list(["a", "b", "c", "d"], 2) == [["a", "b"], ["c", "d"]]

    def test_size_larger_than_list(self):
        assert chunk_list([1, 2], 5) == [[1, 2]]

    def test_size_zero(self):
        assert chunk_list([1, 2, 3], 0) == []


# ---------------------------------------------------------------------------
# Level 3: Dictionaries & Sets
# ---------------------------------------------------------------------------

class TestWordFrequencies:
    def test_min_count_one(self):
        assert word_frequencies("The cat and the hat. The end!", 1) == {
            "the": 3, "cat": 1, "and": 1, "hat": 1, "end": 1,
        }

    def test_min_count_two(self):
        assert word_frequencies("The cat and the hat. The end!", 2) == {"the": 3}

    def test_case_and_punctuation(self):
        assert word_frequencies("Go, go, GO! Stop. Wait? Go!", 2) == {"go": 4}

    def test_empty_text(self):
        assert word_frequencies("", 1) == {}


class TestCompareRosters:
    def test_overlapping_rosters(self):
        assert compare_rosters(["ana", "Ben", "cara "], ["Ben", "Dev", "ANA"]) == {
            "both": ["Ana", "Ben"],
            "only_a": ["Cara"],
            "only_b": ["Dev"],
            "all": ["Ana", "Ben", "Cara", "Dev"],
        }

    def test_duplicates_and_no_overlap(self):
        assert compare_rosters(["Eli", "eli", "Fay"], ["Gus"]) == {
            "both": [],
            "only_a": ["Eli", "Fay"],
            "only_b": ["Gus"],
            "all": ["Eli", "Fay", "Gus"],
        }

    def test_blank_name_and_empty_roster(self):
        assert compare_rosters(["Ana", "  "], []) == {
            "both": [],
            "only_a": ["Ana"],
            "only_b": [],
            "all": ["Ana"],
        }


# ---------------------------------------------------------------------------
# Level 4: Nested Collections & Comprehensions
# ---------------------------------------------------------------------------

class TestStudentAverages:
    def test_multiple_students(self):
        assert student_averages(
            {"Ana": [89, 92, 78], "Ben": [100, 95], "Cara": []}
        ) == {"Ana": 86.33, "Ben": 97.5, "Cara": 0.0}

    def test_single_student(self):
        assert student_averages({"Dev": [88, 91, 79, 85]}) == {"Dev": 85.75}

    def test_whole_number_average_is_float(self):
        result = student_averages({"Eli": [90, 90]})
        assert result == {"Eli": 90.0}
        assert isinstance(result["Eli"], float)

    def test_empty_gradebook(self):
        assert student_averages({}) == {}


class TestRestockList:
    def test_items_below_threshold(self):
        assert restock_list(INVENTORY, 10) == ["erasers", "notebooks"]

    def test_nothing_to_restock(self):
        assert restock_list({"pencils": (120, 0.25), "notebooks": (8, 2.5)}, 2) == []


class TestInventoryValue:
    def test_full_inventory(self):
        result = inventory_value(INVENTORY)
        assert isinstance(result, float)
        assert result == pytest.approx(70.25)

    def test_single_item(self):
        assert inventory_value({"markers": (3, 1.99)}) == pytest.approx(5.97)

    def test_empty_inventory(self):
        result = inventory_value({})
        assert isinstance(result, float)
        assert result == 0.0


class TestInventoryRestockReport:
    def test_report_formats_value_and_restock_items(self, monkeypatch, capsys):
        responses = iter([
            "pencils", "120", "0.25",
            "notebooks", "8", "2.50",
            "erasers", "3", "0.75",
            "folders", "15", "1.20",
            "", "10",
        ])
        monkeypatch.setattr("builtins.input", lambda _prompt: next(responses))

        inventory_restock_report()

        assert capsys.readouterr().out.endswith(
            "[Inventory Report]\n"
            "- Total Inventory Value      : $70.25\n"
            "- Items to Restock (qty < 10): erasers, notebooks\n"
        )


class TestTranspose:
    def test_two_by_three(self):
        assert transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]

    def test_square(self):
        assert transpose([[1, 2], [3, 4]]) == [[1, 3], [2, 4]]

    def test_single_row(self):
        assert transpose([[7, 8, 9]]) == [[7], [8], [9]]

    def test_ragged_rows(self):
        assert transpose([[1, 2], [3]]) == []

    def test_empty_matrix(self):
        assert transpose([]) == []


class TestGroupAnagrams:
    def test_one_group(self):
        assert group_anagrams(
            ["listen", "silent", "enlist", "google", "inlets", "banana"]
        ) == {"eilnst": ["listen", "silent", "enlist", "inlets"]}

    def test_mixed_case_groups(self):
        assert group_anagrams(["Tea", "eat", "ate", "tan", "Nat", "bat"]) == {
            "aet": ["Tea", "eat", "ate"],
            "ant": ["tan", "Nat"],
        }

    def test_no_groups(self):
        assert group_anagrams(["one", "two"]) == {}

    def test_empty_list(self):
        assert group_anagrams([]) == {}


# ---------------------------------------------------------------------------
# No Side Effects on Arguments (PRD Section 2, Guideline 2)
# ---------------------------------------------------------------------------

class TestNoMutation:
    def test_add_item_does_not_modify_input(self):
        items = ["milk", "eggs"]
        add_item(items, "bread")
        assert items == ["milk", "eggs"]

    def test_remove_item_does_not_modify_input(self):
        items = ["milk", "eggs", "bread"]
        remove_item(items, "eggs")
        assert items == ["milk", "eggs", "bread"]

    def test_rotate_list_does_not_modify_input(self):
        items = [1, 2, 3, 4, 5]
        rotate_list(items, 2)
        assert items == [1, 2, 3, 4, 5]

    def test_chunk_list_does_not_modify_input(self):
        items = [1, 2, 3, 4, 5, 6, 7]
        chunk_list(items, 3)
        assert items == [1, 2, 3, 4, 5, 6, 7]

    def test_compare_rosters_does_not_modify_input(self):
        roster_a = ["ana", "Ben", "cara "]
        roster_b = ["Ben", "Dev", "ANA"]
        compare_rosters(roster_a, roster_b)
        assert roster_a == ["ana", "Ben", "cara "]
        assert roster_b == ["Ben", "Dev", "ANA"]

    def test_student_averages_does_not_modify_input(self):
        gradebook = {"Ana": [89, 92, 78], "Cara": []}
        original = copy.deepcopy(gradebook)
        student_averages(gradebook)
        assert gradebook == original

    def test_inventory_functions_do_not_modify_input(self):
        inventory = copy.deepcopy(INVENTORY)
        restock_list(inventory, 10)
        inventory_value(inventory)
        assert inventory == INVENTORY

    def test_transpose_does_not_modify_input(self):
        matrix = [[1, 2, 3], [4, 5, 6]]
        transpose(matrix)
        assert matrix == [[1, 2, 3], [4, 5, 6]]

    def test_group_anagrams_does_not_modify_input(self):
        words = ["Tea", "eat", "ate", "tan", "Nat", "bat"]
        group_anagrams(words)
        assert words == ["Tea", "eat", "ate", "tan", "Nat", "bat"]
