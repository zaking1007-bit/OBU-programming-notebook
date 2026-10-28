# Week 3 (3-Week Version): Architecture, Deployment & the AI Handoff

**Goal:** Students choose a simple architecture, define their data and screens, learn how software is tested and delivered, and hand their spec to an AI. Every student runs the result on their own laptop and tests it.

**Spec sections completed today:** §5 Architecture & Constraints, §6 Data Model, §7 Screens, §8 Retrospective

**Instructor prep:** Do a dry run with example-spec.md (generate, save, `streamlit run`) so you know how long a build takes, and share that generated file as a backup. Check that every student finished the Week 1 [laptop check](../streamlit-setup.md). Each team needs one laptop with an AI chat tool.

## Timing (50 min)
| Time | Activity |
|------|----------|
| 0:00–0:01 | Rotate roles |
| 0:01–0:10 | Mini-lecture: software architecture |
| 0:10–0:15 | Mini-lecture: testing, CI/CD, deployment |
| 0:15–0:33 | Team work: §5, §6, §7 |
| 0:33–0:46 | Sprint Review: each team's AI build, run and tested on every laptop |
| 0:46–0:50 | §8 Retrospective and exit ticket |

## 0:01 – Software Architecture (9 min)
**Architecture** is the high-level structure: the major parts, what each is responsible for, and how they talk. It's the floor plan, not the furniture, and it's the hardest thing to change later.

**Layered (three-tier):**
```
┌─────────────────────────┐
│  Presentation (UI)      │  pages, boxes, buttons, tables
├─────────────────────────┤
│  Business Logic         │  the rules ("10 stamps = free drink")
├─────────────────────────┤
│  Data                   │  where information is stored
└─────────────────────────┘
```
Each layer can change without breaking the others. This is called **separation of concerns**.

**Client–server:** the client (browser or phone app) sends requests to a server, which stores data in a database. Example: Instagram.

**Monolith vs. microservices** (one sentence each): a monolith is one program that does everything and is where most projects start. Microservices are many small programs, used by big companies like Netflix so that many teams can work independently.

**Our choice: a Streamlit web app, with a JSON file.** Streamlit is a Python library that turns one `.py` file into a web page: presentation is the `st.` lines (`st.text_input`, `st.button`, `st.table`), business logic is your functions, and data is a JSON file saved with the `json` module. No HTML, CSS, or JavaScript. `streamlit run app.py` starts a small server on your laptop, and your browser is the client, so it's a real client–server system. One new idea: **every click reruns the whole file**, so anything that must survive a click goes in the file or in `st.session_state`. **Trade-off:** a JSON file is simple, but it isn't a database; on a hosted copy it starts over when the app restarts. Saying the trade-off out loud *is* architecture thinking.

## 0:10 – Testing, CI/CD, Deployment (5 min)
```
 commit → push → [CI: build + run tests] → pass? → ready to release → release
                                         → fail? → fix it          (by a person: delivery;
                                                                     automatically: deployment)
```
- **Version control (Git/GitHub):** every change is saved as a commit, and teams merge their work together.
- **Testing:** unit tests check small pieces, and acceptance tests check user stories. **Your §3 acceptance criteria are your acceptance tests.**
- **CI:** every push automatically builds the code and runs the tests. **Continuous delivery:** passing changes are kept ready, and a person decides when to release. **Continuous deployment:** passing changes go to users automatically. These checks *support* releasing small changes often and safely.
- **Our deployment:** put the `.py` file, a `requirements.txt` (`streamlit`), and a README in a GitHub repository, and connect it to [Streamlit Community Cloud](https://streamlit.io/cloud). Every push redeploys the app automatically: continuous deployment.

## 0:15 – Team Work (18 min)
Show example-spec.md §5–7 as a model (1 min).

**§5 Architecture & Constraints (5 min)**
- Fill in the browser-and-app diagram for your app.
- Tech stack, and one trade-off sentence ("We chose X, which means Y").
- At least 3 **measurable** constraints, such as "data is still there after stopping and restarting the app," "nothing a user types or clicks shows a Python error on the page," or "the list appears within 1 second with 200 items."

**§6 Data Model (6 min)**
Circle the nouns in your Must stories. For each entity, list its fields, type, whether it's required, the **allowed values**, and an example.

**§7 Screens (6 min)**
A screen is one page of the app. For each MVP page, write what it shows, its boxes and buttons and what happens when each is used, and the message for bad input or no data. Write it out in words; a wireframe sketch is optional.

## 0:33 – Sprint Review: The AI Builds It, You Test It (13 min)
Every team builds from its own spec, and every student runs and tests the result on their own laptop.
1. **Build (3 min):** The Scribe pastes the whole spec, including the "Instructions for the AI" section, into the team's AI chat. Meanwhile, the team predicts which acceptance criteria will fail.
2. **Run (2 min):** Everyone copies the code into a file with the name the spec gives and starts it: `python3 -m streamlit run <file name>.py` (Windows: `py -m streamlit run …`).
3. **Test (5 min):** The Scrum Master splits the **Must stories' acceptance criteria** among the team. Each student runs theirs on their own laptop and marks pass or fail. For each failure: **spec gap or AI mistake?** A spec gap means the spec left something out or said it unclearly, so the AI guessed; trace it to the line. An AI mistake means the spec was clear and the AI still got it wrong.
4. **Debrief (3 min, whole class):** two teams each share one failure and its cause. **Changing the words changes the software.** But a clear spec doesn't prevent AI mistakes; it makes them easy to catch, because a test fails.

> Fallback if teams don't have AI access: before class, generate code from the example spec (and from team specs, if you can) and share the files. Students download them, run them on their laptops, and test.
>
> If a student's laptop can't run Streamlit, they test alongside a teammate.

## 0:46 – Retrospective and Exit Ticket (4 min)
**§8 Retrospective (2 min, in the spec):** What went well? What would we do differently? One thing to try next time.

**Exit ticket (2 min):**
1. Name the three layers of a layered architecture.
2. What is the difference between continuous delivery and continuous deployment?
3. In one sentence: what did today's build teach you about writing requirements?

**Collect:** the final Product Spec from each team ([rubric](README.md#final-product-spec-rubric-32-pts)).
