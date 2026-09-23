# CIS 1713 - String Operations Lab

This repository contains the starter code and project specifications for the CIS 1713 String Operations assignment.

For complete requirements and feature details, review [PRD.md](PRD.md).

## Assignment Overview

Students will build an interactive CLI application in Python to practice:
- User Input & Output (`input()`, `print()`, f-strings)
- String Methods (`.strip()`, `.lower()`, `.upper()`, `.split()`, `.count()`, `.find()`, `.isdigit()`, etc.)
- String Indexing and Slicing (`[start:end:step]`)
- Character Traversal & Encoding (Run-Length Encoding, Pig Latin, Palindrome checks)
- Modular Function Design & Testing with `pytest`

All core logic functions must be implemented in `src/main.py` and unit tested in `tests/`.

## Create the Conda environment

```sh
conda env create -f environment.yml
conda activate pytest-template
```

When dependencies change, update the environment:

```sh
conda env update -f environment.yml --prune
```

## Create a Python virtual environment

If you do not have Conda, use Python's built-in `venv` module. From the repository root, create the environment and install the project dependencies:

On macOS or Linux:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

On Windows PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

On Windows Command Prompt:

```bat
py -m venv .venv
.venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Activate the `.venv` environment each time you open a new terminal. Run `deactivate` when you are finished.

## Run the tests

```sh
pytest
```

Use `pytest -q` for concise output, or `pytest -v` to see each test name.

## Run the example script

From the repository root, run the included example script:

```sh
python src/main.py
```

The script prints the available options from `main_menu()`.

## Where to work

- Put application code in `src/`.
- Put test files in `tests/`; pytest discovers files named `test_*.py`.
- Run tests from the repository root.

The included `main_menu()` function and its test are examples. Replace or extend them for an assignment.

## Typical workflow

1. Write a small function in `src/`.
2. Add an expected-behavior test in `tests/`.
3. Run `pytest` and use failures to guide the implementation.