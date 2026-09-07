# Product Requirements Document: Cipher Learning Tool (No Service Endpoint)

## Overview
The Cipher Learning Tool is a beginner-friendly command-line application for Caesar, substitution, and Vigenere encryption and decryption. It is designed for first-year students practicing Python lists, iteration, strings, input validation, logging, and JSON storage.

The CLI and cipher logic run in the same local Python application. There is no web service or network request.

## Scope
### In Scope
- Caesar, substitution, and Vigenere ciphers.
- Menu-driven CLI with encrypt, decrypt, and exit choices.
- Typed input and local `.txt` file input.
- Letters-only input.
- Logging to `cipher.log`.
- Results stored in `cipher_results.json`.

### Out of Scope
- Other ciphers, advanced CLI flags, and non-text file formats.
- Punctuation, numbers, spaces, and special characters.
- User accounts, saved history, remote hosting, authentication, authorization, and encryption-grade security.
- A web service or client-service communication.

## User Flow
1. Launch the CLI.
2. Choose encrypt, decrypt, or exit.
3. Choose Caesar, substitution, or Vigenere.
4. Choose typed input or a local text file.
5. Read and validate the letters-only text.
6. Enter the cipher-specific value.
7. Perform the cipher operation in the local application.
8. Display the result, log the outcome, and save the result to JSON.
9. Return to the menu.

## Functional Requirements
### CLI Requirements
- FR-CLI-01: Provide a menu-driven interface that repeatedly displays available actions until the user chooses to exit.
- FR-CLI-02: Allow the user to choose between encrypt, decrypt, and exit, and make the current action clear.
- FR-CLI-03: Allow the user to choose Caesar, substitution, or Vigenere before entering the cipher-specific value.
- FR-CLI-04: Allow direct text entry or text read from a local `.txt` file.
- FR-CLI-05: When file input is selected, prompt for a path and read its content safely.
- FR-CLI-06: Show clear, beginner-friendly errors for invalid, unreadable, or empty files.
- FR-CLI-07: Prompt for the value required by the selected cipher, such as a shift or key.
- FR-CLI-08: Display the selected cipher's result and return the user to the menu.
- FR-CLI-09: Validate typed and file-based input as letters only before processing it.
- FR-CLI-10: Reject invalid menu choices with a clear message and reprompt without crashing.
- FR-CLI-11: Log important user actions, validation failures, outcomes, and runtime failures.
- FR-CLI-12: Save each completed cipher result to the JSON results file.

### Logging Requirements
- FR-LOG-01: Store logs in a local text file named `cipher.log` in the project root.
- FR-LOG-02: Write one event per line using `timestamp | level | event | details`.
- FR-LOG-03: Format timestamps as ISO 8601 local datetimes with seconds.
- FR-LOG-04: Use `INFO`, `WARNING`, and `ERROR` consistently.
- FR-LOG-05: Record startup and shutdown, selected action and cipher, input source, file-read results, validation failures, cipher operations, result saves, runtime exceptions, and failed operations.
- FR-LOG-06: Record a short reason rather than full raw input when validation fails.
- FR-LOG-07: Append new log events so earlier runs are preserved.

### JSON Storage Requirements
- FR-JSON-01: Store results in a local file named `cipher_results.json` in the project root.
- FR-JSON-02: Keep the file as a JSON array of result objects.
- FR-JSON-03: Create the file automatically on the first successful save.
- FR-JSON-04: Add entries while preserving valid JSON structure.
- FR-JSON-05: Initialize a missing or empty file to `[]` before writing.
- FR-JSON-06: For malformed JSON, log an `ERROR`, show a beginner-friendly recovery message, and avoid crashing.

### Cipher Requirements
- FR-CIP-01: Caesar must shift each letter by a numeric value and use the inverse shift for decryption.
- FR-CIP-02: Substitution must use a valid one-to-one mapping of the 26 letters and reverse that mapping for decryption.
- FR-CIP-03: Vigenere must use a repeating letter key for encryption and decryption.
- FR-CIP-04: All three cipher types must be reversible for valid letters-only input.

## JSON Result Schema
Each saved result must include:

| Field | Type | Required | Allowed values or example |
| --- | --- | --- | --- |
| timestamp | string | Yes | ISO 8601 local datetime |
| action | string | Yes | `encrypt`, `decrypt` |
| cipher | string | Yes | `caesar`, `substitution`, `vigenere` |
| input_source | string | Yes | `typed`, `file` |
| key | string | Yes | Caesar shifts are stored as strings |
| input_text | string | Yes | Letters only |
| output_text | string | Yes | Letters-only result |
| status | string | Yes | `success`, `error` |

Optional fields are `error_message` for an error entry and `source_file` for file input.

## Acceptance Tests
| ID | Requirements | Test | Expected result |
| --- | --- | --- | --- |
| AT-01 | FR-CLI-01, FR-CLI-02, FR-CLI-03, FR-CLI-10 | Navigate all menu choices, including an invalid choice. | Choices are reachable; invalid input reprompts clearly. |
| AT-02 | FR-CIP-01, FR-CIP-04 | Encrypt and decrypt a letters-only sample with Caesar shift `3`. | Output is correct and decryption restores the input. |
| AT-03 | FR-CIP-02, FR-CIP-04 | Encrypt and decrypt with a valid one-to-one substitution key. | Output is correct and reversible. |
| AT-04 | FR-CIP-03, FR-CIP-04 | Encrypt and decrypt with Vigenere key `LEMON`. | Output is correct and reversible. |
| AT-05 | FR-CLI-09 | Enter text containing digits or other non-letters. | Operation is rejected without a crash. |
| AT-06 | FR-CLI-04, FR-CLI-05, FR-CLI-06 | Use a valid file, missing file, and empty file. | Valid content is read; invalid cases show clear errors. |
| AT-07 | FR-LOG-01 through FR-LOG-07 | Run successful and invalid operations across two runs. | Log format, levels, events, timestamps, and append behavior are correct. |
| AT-08 | FR-JSON-01 through FR-JSON-06 | Save results with missing, empty, valid, and malformed JSON files. | Results remain valid JSON; malformed input is reported without crashing. |

## Learning Objectives
Students should practice lists, iteration, string handling, input validation, error handling, file operations, logging, JSON, and reversible transformations.

## Assignment Decomposition Suggestions
The following pieces can be intentionally left incomplete so students implement them:

1. Menu loop and invalid-choice reprompting.
2. Typed input and file-input branches.
3. Letters-only validation and beginner-friendly messages.
4. Caesar character shifting and wraparound.
5. Substitution-key validation and reverse lookup.
6. Vigenere key repetition and encryption/decryption arithmetic.
7. Log-line formatting and append behavior.
8. JSON initialization, append, schema construction, and malformed-file handling.
9. Result display and orchestration of the complete workflow.

Instructors can provide the project entry point, constants, and tests while leaving one or more of these functions as TODOs. A staged assignment can begin with Caesar, add validation and file input, then add substitution, Vigenere, logging, and JSON storage.

## Deliverables
- CLI application source code.
- README with local run instructions.
- Example input and output.
- `cipher.log` sample.
- `cipher_results.json` sample.
