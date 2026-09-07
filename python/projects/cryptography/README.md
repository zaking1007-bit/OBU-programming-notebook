# Cipher Learning Tool

A beginner-friendly command-line application for learning Python through Caesar, substitution, and Vigenere ciphers. The CLI calls the cipher classes directly; this version does not use a web service.

## Features

- Encrypt and decrypt letters-only text.
- Choose Caesar, substitution, or Vigenere.
- Type text or read it from a local text file.
- Write simple events to `cipher.log`.
- Save results in `cipher_results.json`.

## Project Structure

```text
cipher/
  cli.py                    # Menu and user input
  constants.py              # Shared names and file paths
  ciphers/
    caesar.py              # Caesar cipher
    substitution.py        # Substitution cipher
    vigenere.py            # Vigenere cipher
  utils/
    logger.py              # Text logging
    json_storage.py        # JSON result storage
main.py                    # CLI entry point
tests/                     # Automated tests
cipher-prd.md              # No-service requirements
cipher-service-prd.md      # Optional service-based requirements
cipher-learning-prompts.md # Student learning prompts
```

## Run

Install the small test dependency set:

```bash
pip install -r requirements.txt
```

Start the CLI:

```bash
python main.py
```

Run the tests:

```bash
pytest -q
```

## Input Rules

Input text must contain letters only. Caesar keys are numbers from `0` through `25`. A substitution key must contain all 26 letters exactly once. A Vigenere key must contain one or more letters.

## Suggested Student Work

An instructor can leave any of these pieces as TODOs:

- Menu loops and invalid-choice handling.
- Typed and file input.
- Letters-only validation.
- Caesar wraparound arithmetic.
- Substitution-key validation and reverse lookup.
- Repeating Vigenere keys.
- Log formatting and append behavior.
- JSON initialization, append, and malformed-file recovery.
- Result display and workflow coordination.

See the PRD files for complete requirements and the learning-prompt document for model prompts that teach the concepts without implementing the assignment.

## Git workflow

Clone your student repository once, replacing `<repository-url>` with the URL provided for your repository. Then enter the cryptography folder at `python/cryptography` from the repository root:

```sh
git clone <repository-url>
cd <repository-name>/python/cryptography
```

Before starting work, move to the repository root and pull the latest changes:

```sh
cd ../..
git pull
cd python/cryptography
```

After changing files, run these commands from the repository root to save and upload your work. Replace the commit message with a brief description of your change:

```sh
git status
git add python/cryptography
git commit -m "Describe your change"
git push
```
