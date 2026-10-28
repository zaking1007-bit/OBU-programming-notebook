# Week 3 (3-Week Version): Architecture, Deployment & the AI Handoff

**Goal:** Students choose a simple architecture, define their data and screens, learn how software is tested and delivered, and watch an AI build one team's spec.

**Spec sections completed today:** §5 Architecture & Constraints, §6 Data Model, §7 Screens, §8 Retrospective

**Instructor prep:** An AI coding assistant open on the projector. Do a dry run with example-spec.md so you know how long a build takes.

## Timing (50 min)
| Time | Activity |
|------|----------|
| 0:00–0:01 | Rotate roles |
| 0:01–0:10 | Mini-lecture: software architecture |
| 0:10–0:15 | Mini-lecture: testing, CI/CD, deployment |
| 0:15–0:33 | Team work: §5, §6, §7 |
| 0:33–0:46 | Sprint Review: the AI builds one team's spec |
| 0:46–0:50 | §8 Retrospective and exit ticket |

## 0:01 – Software Architecture (9 min)
**Architecture** is the high-level structure: the major parts, what each is responsible for, and how they talk. It's the floor plan, not the furniture, and it's the hardest thing to change later.

**Layered (three-tier):**
```
┌─────────────────────────┐
│  Presentation (UI)      │  menus, prompts, printed output
├─────────────────────────┤
│  Business Logic         │  the rules ("10 stamps = free drink")
├─────────────────────────┤
│  Data                   │  where information is stored
└─────────────────────────┘
```
Each layer can change without breaking the others. This is called **separation of concerns**.

**Client–server:** the client (browser or phone app) sends requests to a shared server, which stores data in a database. Example: Instagram.

**Monolith vs. microservices** (one sentence each): a monolith is one program that does everything and is where most projects start. Microservices are many small programs, used by big companies like Netflix so that many teams can work independently.

**Our choice: a Python program in the terminal, with a JSON file.** Presentation is `input()` and `print()`, business logic is your functions, and data is a JSON file saved with the `json` module. It uses only the standard library, runs with `python <file name>.py`, and needs no server or internet. **Trade-off:** the data stays on that one computer, and one person uses it at a time. Saying the trade-off out loud *is* architecture thinking.

## 0:10 – Testing, CI/CD, Deployment (5 min)
```
 commit → push → [CI: build + run tests] → pass? → ready to release → release
                                         → fail? → fix it          (by a person: delivery;
                                                                     automatically: deployment)
```
- **Version control (Git/GitHub):** every change is saved as a commit, and teams merge their work together.
- **Testing:** unit tests check small pieces, and acceptance tests check user stories. **Your §3 acceptance criteria are your acceptance tests.**
- **CI:** every push automatically builds the code and runs the tests. **Continuous delivery:** passing changes are kept ready, and a person decides when to release. **Continuous deployment:** passing changes go to users automatically. These checks *support* releasing small changes often and safely.
- **Our deployment:** put the `.py` file in a GitHub repository with a README that says how to run it, then copy it to the computer that will use it.

## 0:15 – Team Work (18 min)
Show example-spec.md §5–7 as a model (1 min).

**§5 Architecture & Constraints (5 min)**
- Fill in the 3-layer diagram for your program.
- Tech stack, and one trade-off sentence ("We chose X, which means Y").
- At least 3 **measurable** constraints, such as "data is still there after quitting and restarting," "typing letters where a number belongs never crashes it," or "runs with Python 3.10 or newer."

**§6 Data Model (6 min)**
Circle the nouns in your Must stories. For each entity, list its fields, type, whether it's required, the **allowed values**, and an example.

**§7 Screens (6 min)**
A terminal program's screens are what it prints and asks for. For each MVP screen, write what it prints, what choices it offers and what happens after each, and what it prints for bad input or no data. Write it out in words; a sketch of a sample run is optional.

## 0:33 – Sprint Review: The AI Builds It (13 min)
Choose one team's spec, either a volunteer or the most complete one.
1. **(3 min)** Paste the whole spec, including the "Instructions for the AI" section, into the AI tool. While it generates, have the class predict which acceptance criteria will fail.
2. **(5 min)** Save the code as the `.py` file named in the spec and run it in a terminal on the projector. The team's Product Owner tries each **Must story's acceptance criteria** live, and the class calls pass or fail.
3. **(5 min)** Discuss:
   - For each failure: **spec gap or AI mistake?** A spec gap means the spec left something out or said it unclearly, so the AI guessed; trace it to the line. An AI mistake means the spec was clear and the AI still got it wrong.
   - If there's time: fix one vague line, regenerate, and show the difference. **Changing the words changes the software.** But a clear spec doesn't prevent AI mistakes; it makes them easy to catch, because a test fails.

> Fallback if there's no live AI access: run the example spec before class and demo the saved output.

## 0:46 – Retrospective and Exit Ticket (4 min)
**§8 Retrospective (2 min, in the spec):** What went well? What would we do differently? One thing to try next time.

**Exit ticket (2 min):**
1. Name the three layers of a layered architecture.
2. What is the difference between continuous delivery and continuous deployment?
3. In one sentence: what did today's demo teach you about writing requirements?

**Collect:** the final Product Spec from each team ([rubric](README.md#final-product-spec-rubric-32-pts)).
