# Cipher Learning Prompts

These prompts are companion material for [cipher-prd.md](cipher-prd.md) and [cipher-service-prd.md](cipher-service-prd.md). Students may submit them to a model for explanations and guided questions. The model should not write the assignment implementation or provide drop-in project files.

## CLI Requirements

### FR-CLI-01: Menu-driven interface

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Teach me how a `while` loop can repeatedly display choices and stop when a user selects an exit option. Use this unrelated example:
>
> ```python
> colors = ["red", "green", "blue"]
> for number, color in enumerate(colors, start=1):
>     print(number, color)
> ```
>
> Explain the loop and ask me to write pseudocode for my own menu. Do not implement my cipher menu.

### FR-CLI-02: Encrypt, decrypt, or exit

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain how `if` and `elif` can handle three text choices. Use `start`, `pause`, and `quit` as unrelated choices. Help me design tests for valid and invalid choices without writing my action menu.

### FR-CLI-03: Cipher selection

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Teach me how a dictionary can map a choice to a category. Use this unrelated example: `categories = {"1": "fruit", "2": "grain"}`. Ask me to design validation rules for three modes, but do not name or implement my cipher choices.

### FR-CLI-04: Typed or file input

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain how a program can choose between a value typed by a user and a value read from a file. Use a library-note example, then ask me to draw the data flow for my program without implementing it.

### FR-CLI-05: Safe text-file reading

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain `with open(path, "r", encoding="utf-8")` and why a context manager closes a file. Use a greeting file as the example. Do not write my project file-reading code.

### FR-CLI-06: File errors and empty content

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Teach me how `try`/`except` can handle a missing or unreadable file and how an empty string differs from a missing file. Use a non-file-related conversion example, then ask me to create an error table for my application.

### FR-CLI-07: Cipher-specific value

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain how a program can ask for a different kind of value after a user chooses a category. Use temperature units and label types as unrelated examples. Help me create a decision table without writing cipher-key code.

### FR-CLI-08: Display the result

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain how one function can return a value that another part of a program displays. Use `get_temperature()` returning `21`. Help me design a result display step without implementing my cipher operation.

### FR-CLI-09: Letters-only validation

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Teach me how to inspect a string one character at a time and compare `isalpha()` with an empty-string check. Use the word `Book` and ask me to predict results for digits and mixed input. Do not write my validation function.

### FR-CLI-10: Invalid choices and reprompting

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain how a loop can keep asking until a value is in an allowed list. Use sizes `small` and `large`. Help me write pseudocode and tests without implementing my CLI.

### FR-CLI-11: Log actions and outcomes

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain how to identify important workflow events and classify them as information, warning, or error. Use a notebook-opening example. Do not write logging calls for my project.

### FR-CLI-12: Save each result

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain the difference between producing a result and handing it to a storage function. Use a score-list example with `append`. Help me draw my workflow without writing JSON storage code.

## Logging Requirements

### FR-LOG-01: Log destination

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain how a relative `Path` is interpreted from the current working directory. Use `Path("reports") / "weekly.txt"`. Help me plan how to verify a project-root destination without configuring my logger.

### FR-LOG-02: One-line log format

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Teach me how an f-string can combine fields with a separator. Use `student=Alex | points=12`. Help me design a four-field format and consider newline characters without writing my logger.

### FR-LOG-03: ISO timestamp

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain date, time, and datetime, then use a fixed `datetime(2026, 1, 2, 9, 5, 7)` to demonstrate `isoformat(timespec="seconds")`. Do not write my logging implementation.

### FR-LOG-04: Log levels

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain the difference between information, warning, and error using a library checkout example. Help me classify events without creating my project constants.

### FR-LOG-05: Required events

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Show me how to turn a workflow into an event checklist with event name, level, and details. Use opening, editing, exporting, and export failure for a document. Do not fill it with cipher events.

### FR-LOG-06: Avoid raw invalid input

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain data minimization using an email-validation failure example. Help me write safe reason messages that do not repeat the original input. Do not write my validator or logger.

### FR-LOG-07: Append behavior

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain file append mode using `open("visits.txt", "a")` and a line of text. Ask me what happens after two runs and how to test preservation of old lines. Do not write my logger.

## JSON Storage Requirements

### FR-JSON-01: Storage destination

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain how `Path("data") / "cache.txt"` represents a project-relative file. Help me decide where a result file belongs and how to test that decision without writing my storage code.

### FR-JSON-02: JSON array of objects

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Teach me the difference between a Python list, dictionary, and their JSON forms using a list of book records. Ask me to describe the shape of my records without supplying my fields or implementation.

### FR-JSON-03: Create on first save

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain how `Path.exists()` can help distinguish first use from later use. Help me design first-save and second-save tests without implementing JSON saving.

### FR-JSON-04: Append valid JSON

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain why concatenating two serialized JSON arrays is invalid. Use `json.dumps([1, 2])`, then ask me to describe a read, modify, and write cycle without writing cipher-result code.

### FR-JSON-05: Missing or empty file

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Help me distinguish a missing file, a zero-byte file, and valid JSON `[]`. Use small unrelated examples and ask me to make a case table. Do not provide initialization code for my project.

### FR-JSON-06: Malformed JSON recovery

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain what `json.JSONDecodeError` means and how a program can report a recovery action without crashing. Use a broken settings string and help me design a beginner-friendly message.

## Cipher Requirements

### FR-CIP-01: Caesar cipher

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Teach me shifting positions in a circular list using weekdays:
>
> ```python
> days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
> position = 3
> shift = 2
> print(days[(position + shift) % len(days)])
> ```
>
> Explain indexes, modulo, and wraparound. Ask me to work through alphabet examples by hand, but do not write Caesar code.

### FR-CIP-02: Substitution cipher

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain lookup tables using `{"ny": "New York", "ca": "California"}`. Help me reason about one-to-one mappings, duplicate values, and missing keys. Do not create a substitution key or implementation.

### FR-CIP-03: Vigenere cipher

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Teach me how a short sequence repeats across a longer sequence:
>
> ```python
> pattern = ["A", "B", "C"]
> items = ["x", "y", "z", "p", "q"]
> for index, item in enumerate(items):
>     print(item, pattern[index % len(pattern)])
> ```
>
> Ask me to make a key-alignment table, but do not provide Vigenere formulas or code.

### FR-CIP-04: Reversibility

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain inverse operations using `add_one(value)` and `subtract_one(value)`. Help me state a round-trip property and design tests for it. Do not implement a cipher.

## Service Requirements

### FR-SVC-01: Local service boundary

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain a client and local service using a library-card lookup example. Help me draw request and response steps for a generic text operation without designing my endpoint.

### FR-SVC-02: Encryption endpoint

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain what makes an endpoint accept a request and return a response. Use a generic weather lookup example. Help me list behaviors to test without writing my encryption route.

### FR-SVC-03: Decryption endpoint

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain how two related operations can have separate interfaces. Use `add_tax` and `remove_tax` as unrelated examples. Do not write decryption routes.

### FR-SVC-04: Service inputs

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain how a dictionary groups request values, using `{"city": "Tulsa", "units": "metric"}`. Help me identify fields for a generic service contract without producing my cipher schema.

### FR-SVC-05: Predictable response

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain why a response shape such as `{"ok": True, "message": "Saved"}` helps a client. Help me design success and failure cases without implementing my service response.

### FR-SVC-06: Letter-based service validation

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain where validation can happen in a client-service system using a positive-number example. Help me decide what an invalid-text response should communicate without writing my validation.

### FR-SVC-07: Failed operation response

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Teach me to distinguish invalid input from an operation failure. Use a generic calculation example and help me create a response table without writing project error handling.

### FR-SVC-08: Beginner-friendly interface

> Context: I am learning Python for the first time and probably do not know any programming languages. Explain beginner terms before using them.

> Explain how a small documented interface is easier to learn than a large one. Ask me to identify the minimum requests and responses for a generic text service without designing my cipher API.
