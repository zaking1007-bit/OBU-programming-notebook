# Python + pytest Starter

This repository is a starting point for writing Python programs and testing them with pytest.

## Create the Conda environment

```sh
conda env create -f environment.yml
conda activate pytest-template
```

When dependencies change, update the environment:

```sh
conda env update -f environment.yml --prune
```

## Run the tests

```sh
pytest
```

Use `pytest -q` for concise output, or `pytest -v` to see each test name.

## Run the sandbox script

From the repository root, run the included example script:

```sh
python src/sandbox/main.py
```

Use this file for quick experiments while keeping assignment code and tests in the same package.

## Where to work

- Put application code in `src/sandbox/`.
- Put test files in `tests/`; pytest discovers files named `test_*.py`.
- Run tests from the repository root.

The included `add` function and its tests are examples. Replace or extend them for an assignment.

## Typical workflow

1. Write a small function in `src/sandbox/`.
2. Add an expected-behavior test in `tests/`.
3. Run `pytest` and use failures to guide the implementation.