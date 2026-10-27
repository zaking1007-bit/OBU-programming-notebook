# CIS 1703 - File Input/Output Lab

This repository contains the starter code and project specifications for the CIS 1703 File Input/Output assignment.

For complete requirements and feature details, review [PRD.md](PRD.md).

## Assignment Overview

Students will build an interactive CLI application in Python to practice:
- Reading text files with `open()`, `with`, `.read()`, and `.splitlines()`
- Handling missing files and bad data with `try`/`except`
- Reading and writing CSV files with `csv.reader`, `csv.writer`, `csv.DictReader`, and `csv.DictWriter`
- Saving and loading JSON files with `json.dump()` and `json.load()`
- Converting data from one file format to another
- Modular Function Design & Testing with `pytest`

Every feature extends a task from the Arithmetic, Strings, or Collections lab. Sample input files are in the `data/` folder.

All core logic functions must be implemented in `src/main.py` and unit tested in `tests/`.

## Create the Conda environment

```sh
conda env create -f environment.yml
conda activate file-io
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

Every test fails with `NotImplementedError` until you implement the matching function. Work through the levels in order and watch the failures turn into passes.

## Run the application

Always run the program from the repository root, so file names like `data/haiku.txt` point at the `data/` folder:

```sh
python src/main.py
```

The menu functions (`main_menu()`, `level_1_menu()`, ...) are empty stubs, so the program does nothing until you implement them per PRD Sections 3 and 5.

## Where to work

- Put all application code in `src/main.py`. Each required function already has a stub with a docstring and a `# TODO` comment pointing to its PRD feature.
- Replace each `raise NotImplementedError(...)` line with your implementation.
- Do not rename functions or change their parameters; the automated tests call them by name.
- You may add your own tests to `tests/`; pytest discovers files named `test_*.py`.
- Run tests from the repository root.
- The tests never touch `data/`. Each test writes its own small input files into a temporary folder, so your functions must use the file names passed to them and never a hard-coded name.
- Features that write files will create new files in `data/` when you try them from the menu (for example, `data/temps_celsius.csv`), and Git will list them as new files. That is expected; do not commit them unless your instructor asks.
- The Shopping List JSON Editor saves into whichever list file you name. Use a new name such as `data/groceries.json` (as the PRD's session does). If you name `data/shopping.json`, your items are saved into that sample file. To put any sample file back the way it was, run `git checkout -- data/<file name>`, or compare it with the contents shown in `PRD.md`.

## Typical workflow

1. Read the feature's section in `PRD.md`, including its Detailed Logic and examples.
2. Implement the stub in `src/main.py`.
3. Run just that function's tests with `pytest -k <TestClassName>` (for example, `pytest -k TestInspectFile`) and use failures to guide the implementation.
4. Once the pure functions pass, build the matching menu option so it calls them.
