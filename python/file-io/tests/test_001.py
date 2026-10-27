"""Unit tests for the pure logic functions in src/main.py.

Test cases are derived from the Pure Function Examples in PRD.md. Each
test writes its own input files into a temporary folder (pytest's
tmp_path fixture), calls your function, and checks both the value it
returns and the contents of any file it writes.
Every test here is expected to fail with NotImplementedError until each
function is implemented.
"""

import csv
import json

from main import (
    inspect_file,
    csv_column_stats,
    load_list,
    save_list,
    add_item_to_file,
    convert_temperature_file,
    load_gradebook,
    save_averages,
    word_frequency_file,
    save_inventory,
    load_inventory,
    records_csv_to_json,
    planet_report,
    compare_roster_files,
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def make_file(tmp_path, name, text):
    """Write text to tmp_path/name and return the full path as a string."""
    path = tmp_path / name
    path.write_text(text, encoding="utf-8")
    return str(path)


def read_csv_rows(path):
    """Return the rows of a CSV file as a list of lists of strings."""
    with open(path, "r", newline="", encoding="utf-8") as f:
        return list(csv.reader(f))


def read_json(path):
    """Return the data stored in a JSON file."""
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


HAIKU = "An old silent pond\nA frog jumps into the pond\nSplash! Silence again.\n"
SCORES = "name,score,quiz\nAna,89,10\nBen,92,\nCara,78,9\nDev,100,8\n"
TEMPS = "city,fahrenheit\nShawnee,98.6\nTulsa,32\nAnchorage,-40\nDenver,unknown\n"
GRADES = "Ana,89,92,78\nBen,100,95\nCara\nDev,88,91,79,85\n"
GRADEBOOK = {
    "Ana": [89.0, 92.0, 78.0],
    "Ben": [100.0, 95.0],
    "Cara": [],
    "Dev": [88.0, 91.0, 79.0, 85.0],
}
STORY = "The cat and the hat. The end!\nGo, go, GO! Stop. Wait? Go!\n"
INVENTORY_JSON = (
    '{\n  "pencils": [120, 0.25],\n  "notebooks": [8, 2.5],\n'
    '  "erasers": [3, 0.75],\n  "folders": [15, 1.2]\n}\n'
)
STUDENTS = (
    "name,student_id,gpa\nAda Lovelace,1001,3.9\nGrace Hopper,2002,4\n"
    "Alan Turing,3003\nKatherine Johnson,4004,3.85\nLinus,abc,3.0\n"
)
PLANETS = (
    "planet,distance_au\nMercury,0.387\nVenus,0.723\nEarth,1\nMars,1.524\n"
    "Jupiter,5.203\nSaturn,9.537\nUranus,19.191\nNeptune,30.069\n"
)
PLANETS_BAD = "planet,distance_au\nEarth,1\nPlanet X,0\nVulcan,unknown\nMars,1.524\n"


# ---------------------------------------------------------------------------
# Level 1: Reading Text & CSV Files
# ---------------------------------------------------------------------------

class TestInspectFile:
    def test_haiku(self, tmp_path):
        path = make_file(tmp_path, "haiku.txt", HAIKU)
        assert inspect_file(path) == (
            "Lines: 3\nWords: 13\nCharacters: 69\nLongest Line: Line 2 (26 characters)"
        )

    def test_empty_file(self, tmp_path):
        path = make_file(tmp_path, "empty.txt", "")
        assert inspect_file(path) == "Lines: 0\nWords: 0\nCharacters: 0\nLongest Line: none"

    def test_blank_lines_only(self, tmp_path):
        path = make_file(tmp_path, "blank_lines.txt", "\n\n")
        assert inspect_file(path) == "Lines: 2\nWords: 0\nCharacters: 2\nLongest Line: none"

    def test_missing_file(self, tmp_path):
        path = str(tmp_path / "missing.txt")
        assert inspect_file(path) == f"Error: File '{path}' not found."


class TestCsvColumnStats:
    def test_score_column(self, tmp_path):
        path = make_file(tmp_path, "scores.csv", SCORES)
        assert csv_column_stats(path, "score") == (
            "Column: score\nCount: 4\nSum: 359.0\nMin: 78.0\nMax: 100.0\nAverage: 89.75"
        )

    def test_blank_values_skipped(self, tmp_path):
        path = make_file(tmp_path, "scores.csv", SCORES)
        assert csv_column_stats(path, "quiz") == (
            "Column: quiz\nCount: 3\nSum: 27.0\nMin: 8.0\nMax: 10.0\nAverage: 9.0"
        )

    def test_unknown_column(self, tmp_path):
        path = make_file(tmp_path, "scores.csv", SCORES)
        assert csv_column_stats(path, "grade") == "Error: Column 'grade' not found."

    def test_invalid_number(self, tmp_path):
        path = make_file(tmp_path, "scores_bad.csv", "name,score\nAna,89\nBen,ninety\n")
        assert csv_column_stats(path, "score") == "Error: Line 3 has an invalid number: 'ninety'."

    def test_empty_file(self, tmp_path):
        path = make_file(tmp_path, "empty.csv", "")
        assert csv_column_stats(path, "score") == "Error: Column 'score' not found."

    def test_missing_file(self, tmp_path):
        path = str(tmp_path / "missing.csv")
        assert csv_column_stats(path, "score") == f"Error: File '{path}' not found."


# ---------------------------------------------------------------------------
# Level 2: Saving Data with JSON & CSV
# ---------------------------------------------------------------------------

class TestShoppingListJson:
    def test_load_list(self, tmp_path):
        path = make_file(tmp_path, "shopping.json", '[\n  "milk",\n  "eggs"\n]\n')
        assert load_list(path) == ["milk", "eggs"]

    def test_load_missing_file(self, tmp_path):
        assert load_list(str(tmp_path / "missing.json")) == []

    def test_save_list(self, tmp_path):
        path = str(tmp_path / "my_list.json")
        assert save_list(path, ["milk", "eggs", "bread"]) == 3
        assert read_json(path) == ["milk", "eggs", "bread"]

    def test_add_new_item(self, tmp_path):
        path = str(tmp_path / "my_list.json")
        save_list(path, ["milk", "eggs", "bread"])
        assert add_item_to_file(path, "butter") is True
        assert read_json(path) == ["milk", "eggs", "bread", "butter"]

    def test_add_duplicate_item(self, tmp_path):
        path = str(tmp_path / "my_list.json")
        save_list(path, ["milk", "eggs", "bread", "butter"])
        assert add_item_to_file(path, "milk") is False
        assert load_list(path) == ["milk", "eggs", "bread", "butter"]

    def test_add_creates_new_file(self, tmp_path):
        path = str(tmp_path / "new_list.json")
        assert add_item_to_file(path, "apples") is True
        assert read_json(path) == ["apples"]


class TestConvertTemperatureFile:
    def test_convert(self, tmp_path):
        in_path = make_file(tmp_path, "temps.csv", TEMPS)
        out_path = str(tmp_path / "temps_celsius.csv")
        assert convert_temperature_file(in_path, out_path) == "Rows Converted: 3\nRows Skipped: 1"
        assert read_csv_rows(out_path) == [
            ["city", "fahrenheit", "celsius"],
            ["Shawnee", "98.6", "37.0"],
            ["Tulsa", "32", "0.0"],
            ["Anchorage", "-40", "-40.0"],
        ]

    def test_missing_file(self, tmp_path):
        in_path = str(tmp_path / "missing.csv")
        out_path = tmp_path / "out.csv"
        assert convert_temperature_file(in_path, str(out_path)) == f"Error: File '{in_path}' not found."
        assert not out_path.exists()


# ---------------------------------------------------------------------------
# Level 3: CSV Reports
# ---------------------------------------------------------------------------

class TestGradebookCsv:
    def test_load_gradebook(self, tmp_path):
        path = make_file(tmp_path, "grades.csv", GRADES)
        assert load_gradebook(path) == GRADEBOOK

    def test_load_missing_file(self, tmp_path):
        assert load_gradebook(str(tmp_path / "missing.csv")) == {}

    def test_save_averages(self, tmp_path):
        path = str(tmp_path / "averages.csv")
        assert save_averages(GRADEBOOK, path) == 4
        assert read_csv_rows(path) == [
            ["name", "average"],
            ["Ana", "86.33"],
            ["Ben", "97.5"],
            ["Cara", "0.0"],
            ["Dev", "85.75"],
        ]

    def test_save_empty_gradebook(self, tmp_path):
        path = str(tmp_path / "no_students.csv")
        assert save_averages({}, path) == 0
        assert read_csv_rows(path) == [["name", "average"]]


class TestWordFrequencyFile:
    def test_min_count_2(self, tmp_path):
        in_path = make_file(tmp_path, "story.txt", STORY)
        out_path = str(tmp_path / "story_counts.csv")
        assert word_frequency_file(in_path, out_path, 2) == (
            "Total Words: 13\nUnique Words: 8\nRows Written: 2"
        )
        assert read_csv_rows(out_path) == [["word", "count"], ["the", "3"], ["go", "4"]]

    def test_min_count_1(self, tmp_path):
        in_path = make_file(tmp_path, "story.txt", STORY)
        out_path = str(tmp_path / "story_counts.csv")
        assert word_frequency_file(in_path, out_path, 1) == (
            "Total Words: 13\nUnique Words: 8\nRows Written: 8"
        )
        assert read_csv_rows(out_path) == [
            ["word", "count"],
            ["the", "3"], ["cat", "1"], ["and", "1"], ["hat", "1"],
            ["end", "1"], ["go", "4"], ["stop", "1"], ["wait", "1"],
        ]

    def test_missing_file(self, tmp_path):
        in_path = str(tmp_path / "missing.txt")
        out_path = str(tmp_path / "counts.csv")
        assert word_frequency_file(in_path, out_path, 1) == f"Error: File '{in_path}' not found."


# ---------------------------------------------------------------------------
# Level 4: JSON & Format Conversion
# ---------------------------------------------------------------------------

class TestInventoryJson:
    def test_load_inventory(self, tmp_path):
        path = make_file(tmp_path, "inventory.json", INVENTORY_JSON)
        assert load_inventory(path) == {
            "pencils": (120, 0.25),
            "notebooks": (8, 2.5),
            "erasers": (3, 0.75),
            "folders": (15, 1.2),
        }

    def test_load_missing_file(self, tmp_path):
        assert load_inventory(str(tmp_path / "missing.json")) == {}

    def test_save_inventory(self, tmp_path):
        path = str(tmp_path / "my_inventory.json")
        assert save_inventory({"markers": (3, 1.99), "tape": (12, 0.5)}, path) == 2
        assert read_json(path) == {"markers": [3, 1.99], "tape": [12, 0.5]}

    def test_round_trip_gives_tuples(self, tmp_path):
        path = str(tmp_path / "my_inventory.json")
        save_inventory({"markers": (3, 1.99), "tape": (12, 0.5)}, path)
        loaded = load_inventory(path)
        assert loaded == {"markers": (3, 1.99), "tape": (12, 0.5)}
        assert all(isinstance(pair, tuple) for pair in loaded.values())


class TestRecordsCsvToJson:
    def test_convert(self, tmp_path):
        in_path = make_file(tmp_path, "students.csv", STUDENTS)
        out_path = str(tmp_path / "students.json")
        assert records_csv_to_json(in_path, out_path) == "Records Converted: 3\nRows Skipped: 2"
        assert read_json(out_path) == [
            {"name": "Ada Lovelace", "student_id": 1001, "gpa": 3.9},
            {"name": "Grace Hopper", "student_id": 2002, "gpa": 4.0},
            {"name": "Katherine Johnson", "student_id": 4004, "gpa": 3.85},
        ]

    def test_missing_file(self, tmp_path):
        in_path = str(tmp_path / "missing.csv")
        out_path = str(tmp_path / "students.json")
        assert records_csv_to_json(in_path, out_path) == f"Error: File '{in_path}' not found."


class TestPlanetReport:
    def test_all_planets(self, tmp_path):
        in_path = make_file(tmp_path, "planets.csv", PLANETS)
        out_path = str(tmp_path / "planets_report.csv")
        assert planet_report(in_path, out_path) == (
            "Planets Written: 8\nRows Skipped: 0\n"
            "Fastest Orbit: Mercury (0.24 years)\nSlowest Orbit: Neptune (164.88 years)"
        )
        assert read_csv_rows(out_path) == [
            ["planet", "distance_au", "period_years"],
            ["Mercury", "0.387", "0.24"],
            ["Venus", "0.723", "0.61"],
            ["Earth", "1", "1.0"],
            ["Mars", "1.524", "1.88"],
            ["Jupiter", "5.203", "11.87"],
            ["Saturn", "9.537", "29.45"],
            ["Uranus", "19.191", "84.07"],
            ["Neptune", "30.069", "164.88"],
        ]

    def test_bad_rows_skipped(self, tmp_path):
        in_path = make_file(tmp_path, "planets_bad.csv", PLANETS_BAD)
        out_path = str(tmp_path / "planets_bad_report.csv")
        assert planet_report(in_path, out_path) == (
            "Planets Written: 2\nRows Skipped: 2\n"
            "Fastest Orbit: Earth (1.0 years)\nSlowest Orbit: Mars (1.88 years)"
        )

    def test_missing_file(self, tmp_path):
        in_path = str(tmp_path / "missing.csv")
        out_path = str(tmp_path / "report.csv")
        assert planet_report(in_path, out_path) == f"Error: File '{in_path}' not found."


class TestCompareRosterFiles:
    def test_compare(self, tmp_path):
        path_a = make_file(tmp_path, "roster_a.json", '["ana", "Ben", "cara "]\n')
        path_b = make_file(tmp_path, "roster_b.json", '["Ben", "Dev", "ANA"]\n')
        out_path = str(tmp_path / "comparison.json")
        assert compare_roster_files(path_a, path_b, out_path) == (
            "In Both: 2\nOnly in A: 1\nOnly in B: 1\nAll Students: 4"
        )
        assert read_json(out_path) == {
            "both": ["Ana", "Ben"],
            "only_a": ["Cara"],
            "only_b": ["Dev"],
            "all": ["Ana", "Ben", "Cara", "Dev"],
        }

    def test_missing_file(self, tmp_path):
        path_a = make_file(tmp_path, "roster_a.json", '["ana", "Ben", "cara "]\n')
        path_b = str(tmp_path / "missing.json")
        out_path = str(tmp_path / "comparison.json")
        assert compare_roster_files(path_a, path_b, out_path) == f"Error: File '{path_b}' not found."
