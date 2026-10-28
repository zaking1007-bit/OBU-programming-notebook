# AI Build Brief: \<App Name\>

**Team:** \<names\>
**Date:** \<date\>

> Hand this entire document to an AI coding assistant. It is written to be read literally by someone who can't ask you questions.

---

## §1 Project & Users *(Week 1)*
**Purpose:** This program helps \<who\> \<do what\>.

**Example user:** \<Name, a … who wants to …\>

**Out of scope** (the program will NOT):
- \<…\>
- \<…\>
- \<…\>

## §2 Features & "Done" Checks *(Week 1)*
| ID | Feature (plain English) | Done check (yes/no, testable at the keyboard) |
|----|-------------------------|-----------------------------------------------|
| F1 | | |
| F2 | | |
| F3 | | |
| F4 | | |

## §3 Context & Tech Stack *(Week 2)*
- **Audience for the code:** \<e.g., first-year students who know Python and will read it\>
- **Tech stack:** \<e.g., Python 3.10+, one `.py` file, standard library only (nothing installed with pip, no internet); data saved in a JSON file in the same folder\>
- **Constraints:** \<e.g., runs with `python <file name>.py`; creates the data file if it's missing; never crashes on bad input\>
- **Conventions:** \<e.g., descriptive snake_case names; a one-line comment above each function\>

## §4 Data & Screens *(Week 2)*
**Data: \<Entity name\>**
| Field | Type | Required? | Allowed values / rules | Example |
|-------|------|-----------|------------------------|---------|
| | | | | |

A "screen" in a terminal program is what it prints and what it asks for.

**Screen: \<Name, e.g., Main menu\>**
- Prints: …
- Choices / questions: \<choice or question\> → \<what happens next\>
- Bad input: …
- When there's no data: …

## §5 Examples *(Week 2)*
At least 2 concrete examples, including one edge case.
| Situation / input | Expected result |
|-------------------|-----------------|
| | |
| | |

## §6 Rules for the AI *(Week 2)*
- Build only the features in §2. Do not add others.
- Use only the tech stack in §3: Python's standard library, nothing installed with pip, no internet.
- Use exactly the fields and allowed values in §4.
- Every done check in §2 and every example in §5 must work.
- If anything is unclear, choose the simplest option and **list every assumption** at the end of your response.
- Put all code in one `.py` file with brief comments a beginner can follow.
- \<project-specific rule\>
- \<project-specific rule\>

## §7 Verification Plan *(Week 3)*
**Keyboard tests** (run the program and try each one)
- [ ] \<from F1\>
- [ ] \<from F2\>
- [ ] \<edge case from §5\>

**Code review checklist**
- [ ] Only standard-library imports (no pip packages)
- [ ] No passwords, keys, or personal data in the code
- [ ] \<…\>

## §8 Iteration Log *(Week 3)*
For each failure, record the **cause**: a *spec gap* (the brief left it out or said it unclearly) or an *AI mistake* (the brief was clear and the AI still got it wrong).

| Round | What we asked / changed | What happened | Cause | Fix |
|-------|-------------------------|---------------|-------|-----|
| 1 | Pasted full brief | | | |
| 2 | | | | |

## §9 AI Use Statement & Retrospective *(Week 3)*
- **AI tools used, and for what:**
- **What the AI did well:**
- **Where it failed, and why (spec gap or AI mistake?):**
- **What we'd put in the brief next time:**
