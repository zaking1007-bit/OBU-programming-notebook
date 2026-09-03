# Product Requirements Document: Cipher Learning Tool

## Overview
The Cipher Learning Tool is a simple command-line application with a locally running web service that supports Caesar, substitution, and Vigenere cipher encryption and decryption. The product is intended for first-year undergraduate students who are learning Python for the first time. Its primary purpose is educational: students will build the tool while practicing Python lists, iteration, and string handling.

The command-line app will provide the user experience, while the local web service will perform encryption and decryption operations.

## Problem Statement
Beginning Python students often need a small but complete project that is simple enough to finish, yet rich enough to practice core programming concepts. A cipher tool is a good fit because it requires input handling, string manipulation, looping, and basic data transformation without introducing unnecessary complexity.

## Goals
- Help students practice Python lists, iteration, and strings in a realistic application.
- Provide a clear command-line workflow that is easy for beginners to understand.
- Separate the user interface from the cipher logic by using a local web service for encrypt/decrypt operations.
- Keep the feature set intentionally small while still showing how multiple cipher strategies can share one interface.

## Target Users
- First-year undergraduate students learning Python for the first time.
- Instructors or teaching assistants who want a simple project for assignment or lab use.

## Product Scope
### In Scope
- Caesar cipher.
- Substitution cipher.
- Vigenere cipher.
- Menu-driven command-line interface.
- Encrypt text.
- Decrypt text.
- Option to read input text from a local text file.
- Logging.
- Storing results in a JSON file.
- Letters only.
- Local web service used for cipher operations.

### Out of Scope
- Other ciphers beyond Caesar, substitution, and Vigenere.
- Flag-based or advanced CLI workflows.
- Reading non-text file formats (for example PDF, DOCX, images).
- Punctuation, numbers, spaces, and special characters.
- User accounts, persistence, or saved history.
- Remote hosting or cloud deployment.
- Authentication, authorization, or encryption-grade security.

## User Experience
### Primary Flow
1. The user launches the command-line program.
2. The program displays a simple menu with options such as encrypt, decrypt, or exit.
3. The user chooses an action and then selects a cipher type.
4. The program asks for input source: direct typing or local text file.
5. The program reads text from the selected source.
6. The program prompts for the cipher-specific value, such as a shift value for Caesar, a substitution key, or a Vigenere key.
7. The CLI sends the request to the local web service.
8. The service returns the transformed text.
9. The CLI displays the result and returns the user to the menu.

### Beginner-Friendly Expectations
- Prompts should be plain language and short.
- Error messages should explain what the student should fix, not just what went wrong.
- The interface should make it obvious whether the user is encrypting or decrypting.
- The tool should avoid advanced configuration steps.

## Functional Requirements
### CLI Requirements
- FR-CLI-01: Provide a menu-driven interface.
- FR-CLI-02: Allow the user to choose between encrypt, decrypt, and exit.
- FR-CLI-03: Allow the user to choose between Caesar, substitution, and Vigenere.
- FR-CLI-04: Allow the user to provide text either by direct entry or by reading from a local `.txt` file.
- FR-CLI-05: If file input is selected, prompt for file path and read file content safely.
- FR-CLI-06: Show clear, beginner-friendly errors when the file path is invalid, unreadable, or empty.
- FR-CLI-07: Prompt for the cipher-specific value needed for the selected mode.
- FR-CLI-08: Display the result returned by the web service.
- FR-CLI-09: Validate that all input text (typed or file-based) is letters only.
- FR-CLI-10: Reject invalid menu choices with a clear message and reprompt.
- FR-CLI-11: Log key user actions and outcomes.
- FR-CLI-12: Save each cipher result to a JSON file.

### Logging Requirements
- FR-LOG-01: Log destination is a local text file named `cipher.log` in the project root.
- FR-LOG-02: Log format is one line per event with `timestamp | level | event | details`.
- FR-LOG-03: Timestamp format is ISO 8601 local datetime (example: `2026-06-10T14:25:03`).
- FR-LOG-04: Required log levels are `INFO`, `WARNING`, and `ERROR`.
- FR-LOG-05: Required events to log include application startup and shutdown, user-selected action, user-selected cipher mode, input source selected, file read success or failure, input validation failures, service request/response events, result save events, and runtime exceptions or failed service calls.
- FR-LOG-06: Logging should avoid storing full raw input when validation fails; log a short reason instead.
- FR-LOG-07: Log writes should append (not overwrite) across runs.

### JSON Storage Requirements
- FR-JSON-01: Storage destination is a local file named `cipher_results.json` in the project root.
- FR-JSON-02: File structure is a JSON array of result objects.
- FR-JSON-03: The file must be created automatically on first successful result save.
- FR-JSON-04: New entries must be appended while preserving valid JSON structure.
- FR-JSON-05: If the JSON file is missing or empty, initialize it to `[]` before writing.
- FR-JSON-06: If the JSON file is malformed, log an `ERROR` and present a beginner-friendly recovery message.

### JSON Schema (Result Entry)
Each saved result must include the following fields:

| Field | Type | Required | Example | Notes |
| --- | --- | --- | --- | --- |
| timestamp | string | Yes | `2026-06-10T14:30:12` | ISO 8601 local datetime when result is saved. |
| action | string | Yes | `encrypt` | Allowed values: `encrypt`, `decrypt`. |
| cipher | string | Yes | `vigenere` | Allowed values: `caesar`, `substitution`, `vigenere`. |
| input_source | string | Yes | `file` | Allowed values: `typed`, `file`. |
| key | string | Yes | `LEMON` | Store key as entered; for Caesar, store shift as string (example: `3`). |
| input_text | string | Yes | `HELLOWORLD` | Letters only. |
| output_text | string | Yes | `KHOORZRUOG` | Letters only result from selected cipher. |
| status | string | Yes | `success` | Allowed values: `success`, `error`. |

Recommended optional field:

| Field | Type | Required | Example | Notes |
| --- | --- | --- | --- | --- |
| error_message | string | No | `Service unavailable` | Include only when `status` is `error`. |
| source_file | string | No | `inputs/message.txt` | Include when `input_source` is `file`. |

### Acceptance Tests
Use these checks as pass/fail criteria for grading and demo sign-off. Each test references the relevant requirement IDs below for traceability.

| ID | Requirement ID(s) | Requirement Area | Test Procedure | Expected Result |
| --- | --- | --- | --- | --- |
| AT-01 | FR-CLI-01, FR-CLI-02, FR-CLI-03, FR-CLI-10 | CLI menu flow | Start app and navigate encrypt, decrypt, and exit options. | All menu options are reachable; invalid choices reprompt with clear guidance. |
| AT-02 | FR-CIP-01, FR-CIP-04 | Caesar encrypt/decrypt | Encrypt and decrypt a letters-only sample using Caesar with shift `3`. | Output matches known Caesar examples; decrypt reverses encrypt. |
| AT-03 | FR-CIP-02, FR-CIP-04 | Substitution encrypt/decrypt | Run encrypt and decrypt with a valid one-to-one substitution key. | Output is correct and reversible for letters-only input. |
| AT-04 | FR-CIP-03, FR-CIP-04 | Vigenere encrypt/decrypt | Run encrypt and decrypt with key `LEMON` and letters-only input. | Output matches expected Vigenere behavior; decrypt restores original text. |
| AT-05 | FR-CLI-09 | Letters-only validation | Enter input containing non-letter characters (for example `HELLO123`). | Operation is rejected with beginner-friendly message; no crash. |
| AT-05A | FR-CLI-04, FR-CLI-05 | File input success path | Select file input and provide path to a valid `.txt` file with letters-only content. | File content is read successfully and used for cipher operation. |
| AT-05B | FR-CLI-05, FR-CLI-06 | File input error handling | Select file input and provide invalid, unreadable, or empty path/content. | User sees clear error message, operation is safely blocked, and app remains running. |
| AT-06 | FR-SVC-01, FR-SVC-02, FR-SVC-03, FR-SVC-04, FR-SVC-05 | Service integration | Trigger encrypt and decrypt through CLI while local service is running. | CLI sends request and receives response successfully for both actions. |
| AT-07 | FR-SVC-01, FR-SVC-06, FR-LOG-05 | Service failure handling | Stop service, then attempt cipher operation from CLI. | User sees clear failure message; `ERROR` log entry is written. |
| AT-08 | FR-LOG-01, FR-LOG-05 | Log file creation | Run app and perform at least one successful operation. | `cipher.log` is created in project root and contains startup plus operation events. |
| AT-09 | FR-LOG-02, FR-LOG-03, FR-LOG-04 | Log format and levels | Inspect log lines after normal and invalid-input runs. | Lines follow `timestamp | level | event | details` and use `INFO`/`WARNING`/`ERROR` correctly. |
| AT-10 | FR-LOG-07 | Log append behavior | Run app twice and perform operations in both runs. | New log lines append; existing lines are preserved. |
| AT-11 | FR-JSON-01, FR-JSON-02, FR-JSON-03, FR-JSON-05 | JSON file initialization | Delete `cipher_results.json`, run one successful operation. | File is auto-created as JSON array and contains one valid result object. |
| AT-12 | FR-JSON-02, FR-JSON-04 | JSON append behavior | Perform three successful operations across different cipher modes. | File remains valid JSON and includes three appended result entries. |
| AT-13 | FR-JSON-01, FR-JSON-02, FR-JSON-04, FR-JSON-06 | JSON schema compliance | Validate saved entries against required fields and allowed values. | Each entry contains required fields (`timestamp`, `action`, `cipher`, `input_source`, `key`, `input_text`, `output_text`, `status`) with valid values. |
| AT-14 | FR-JSON-06, FR-LOG-05 | Malformed JSON recovery | Corrupt `cipher_results.json`, then run a save operation. | App logs `ERROR`, shows beginner-friendly recovery message, and does not crash. |

### Rubric to Acceptance Test Mapping
Use this mapping to translate pass/fail test evidence into rubric scoring decisions.

| Rubric Criterion | Points | Primary AT IDs | Scoring Guidance |
| --- | --- | --- | --- |
| CLI Usability and Flow | 25 | AT-01, AT-05, AT-05A, AT-05B | Full points require clean navigation, file-input usability, and beginner-friendly validation feedback. Deduct for unclear prompts, broken reprompts, or confusing flow. |
| Cipher Correctness | 25 | AT-02, AT-03, AT-04 | Full points require correct and reversible results for all three ciphers. Deduct when one or more modes are incorrect or partially implemented. |
| Python Lists, Iteration, and Strings | 25 | AT-02, AT-03, AT-04, AT-13 | Award based on code evidence plus passing behavior. Use test results to confirm correctness, then inspect code quality to judge concept usage depth. |
| Local Web Service Integration | 15 | AT-06, AT-07 | Full points require successful request/response flow and graceful failure handling when service is unavailable. |
| Code Clarity and Basic Documentation | 10 | AT-08, AT-09, AT-10, AT-11, AT-12, AT-14 | Use logs and JSON behaviors as observable evidence of implementation quality; combine with README/code readability review for final score. |

Suggested grading workflow:
1. Execute all AT IDs and record pass/fail results.
2. Apply the mapping table to determine provisional points per rubric criterion.
3. Review source clarity and README quality, then finalize scores.

### Instructor Score Sheet Template
Use this table during grading. Mark AT outcomes, assign points, and record concise feedback.

| Criterion | Max Points | Related AT IDs | AT Result Summary (Pass/Fail) | Points Awarded | Feedback Notes |
| --- | --- | --- | --- | --- | --- |
| CLI Usability and Flow | 25 | AT-01, AT-05, AT-05A, AT-05B |  |  |  |
| Cipher Correctness | 25 | AT-02, AT-03, AT-04 |  |  |  |
| Python Lists, Iteration, and Strings | 25 | AT-02, AT-03, AT-04, AT-13 |  |  |  |
| Local Web Service Integration | 15 | AT-06, AT-07 |  |  |  |
| Code Clarity and Basic Documentation | 10 | AT-08, AT-09, AT-10, AT-11, AT-12, AT-14 |  |  |  |
| Total | 100 | All relevant AT IDs |  |  |  |

Optional overall comments:
- Strengths:
- Improvements:
- Final recommendation:

### Web Service Requirements
- Run locally on the same machine as the CLI.
- Expose an endpoint for encryption.
- Expose an endpoint for decryption.
- Accept text plus the cipher type and cipher-specific value as inputs.
- Return transformed text in a simple response format.
- Handle only letter-based input.

### Cipher Rules
- Caesar uses a numeric shift value.
- Substitution uses a one-to-one letter mapping key.
- Vigenere uses a repeating letter key.
- Encryption and decryption should work according to the selected cipher.
- Input is restricted to letters only.
- The product does not need to preserve or process punctuation, spaces, or numbers.

## Non-Functional Requirements
- The app should be simple enough for first-year students to understand and extend.
- The service and CLI should run locally without external dependencies.
- The code should be easy to read and organize into small functions.
- Response time should feel immediate for short text inputs.

## Learning Objectives
The project should reinforce:
- Lists for collecting or processing characters.
- Iteration for traversing input text.
- String handling for reading, transforming, and displaying text.
- Basic client-service separation.
- Input validation and error handling.

## Success Criteria
- A student can run the CLI and successfully encrypt a letters-only message.
- A student can run the CLI and successfully decrypt a previously encrypted message.
- A student can run encryption/decryption using text read from a local `.txt` file.
- A student can choose among Caesar, substitution, and Vigenere modes.
- The local web service handles the cipher transformation correctly.
- The application records useful logs during execution.
- The application stores cipher results in a JSON file.
- The code demonstrates use of lists, loops, and strings in a way suitable for an introductory course.
- A first-year student can complete the assignment without needing advanced Python topics.

## Assumptions
- Students already know how to run Python scripts locally.
- The course environment can run a local web service and a CLI on the same machine.
- Instructors want a small project that can be completed within a limited lab or homework window.

## Risks
- If input validation is too strict or too vague, beginners may get stuck.
- If the CLI-service split is not explained clearly, students may focus on plumbing instead of Python fundamentals.
- Supporting only letters keeps the project simple, but it may feel limited unless the assignment framing explains why.
- Multiple ciphers increase the chance of inconsistent logic unless the interface contract is kept very explicit.

## Open Questions
- None at this stage. The scope includes Caesar, substitution, and Vigenere ciphers with a menu-driven CLI, encrypt/decrypt only, and letters-only input.

## Suggested Deliverables
- CLI application source code.
- Local web service source code.
- Short README with run instructions.
- Example inputs and outputs for encryption and decryption.
- Log output or log file.
- JSON file containing saved cipher results.

## Grading Rubric
Use the following rubric for a 100-point assignment.

## Performance Bands
| Score Range | Performance Band | Description |
| --- | --- | --- |
| 90-100 | Exceeds expectations | The tool is polished, correct, and easy for a beginner to use. |
| 80-89 | Meets expectations well | The tool works reliably with only minor issues. |
| 70-79 | Meets minimum expectations | The tool is functional but has noticeable rough edges. |
| 60-69 | Partially meets expectations | The tool works in limited cases or has significant usability issues. |
| Below 60 | Does not yet meet core requirements | The assignment requirements are not yet met. |

| Criterion | Points | Excellent | Proficient | Developing | Beginning |
| --- | --- | --- | --- | --- | --- |
| CLI Usability and Flow | 25 | Menu-driven flow is clear, consistent, and easy to use. | Flow works with minor prompt or messaging issues. | Flow is usable but awkward or partially confusing. | Menu flow is incomplete or difficult to follow. |
| Cipher Correctness | 25 | Caesar, substitution, and Vigenere encrypt and decrypt correctly for letters-only input. | All cipher modes work with small edge-case issues. | One or more cipher modes work only partially or have visible errors. | Cipher output is frequently incorrect or incomplete. |
| Python Lists, Iteration, and Strings | 25 | Code clearly uses lists, iteration, and string handling in a meaningful way. | Most concepts are present, but one is underused or not well demonstrated. | Concepts are present but weakly connected to the task. | Little evidence of the intended Python learning goals. |
| Local Web Service Integration | 15 | CLI communicates with the local service successfully for both actions. | Integration works but has minor setup or request/response issues. | Partial integration with significant friction. | Service integration does not function. |
| Code Clarity and Basic Documentation | 10 | Code is readable, organized, and accompanied by clear run instructions. | Code and documentation are mostly clear with a few gaps. | Code or documentation is hard to follow. | Little clarity or missing documentation. |

## Contribution Disclaimer
This PRD was developed collaboratively.

Professor Darr contributions ([timothy.darr@okbu.edu](mailto:timothy.darr@okbu.edu)):
- Defined the product intent and educational audience.
- Chose core scope decisions, including menu-driven CLI, cipher coverage, and local web service boundary.
- Requested expansions such as grading rubric, performance bands, logging requirements, JSON storage/schema, acceptance tests, rubric mapping, score sheet, and file-input support.

Assistant contributions (GitHub Copilot):
- Drafted and iteratively edited the PRD content in markdown format.
- Structured requirements into sections, tables, and traceability artifacts.
- Proposed and formatted testable acceptance criteria, scoring guidance, and schema/logging detail based on user direction.

Note:
- Final ownership, approval, and instructional use of this PRD remain with Professor Darr ([timothy.darr@okbu.edu](mailto:timothy.darr@okbu.edu)).
