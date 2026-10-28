# Week 2 (3-Week Version): Prompting for Code

**Goal:** Students learn the parts of an effective coding prompt and write the context, data, examples, and rules for their brief. Together, those sections make the brief one long, well-built prompt.

**Brief sections completed today:** §3 Context & Tech Stack, §4 Data & Screens, §5 Examples, §6 Rules for the AI

## Timing (50 min)
| Time | Activity |
|------|----------|
| 0:00–0:01 | Rotate roles |
| 0:01–0:06 | Demo: vague prompt vs. specific prompt |
| 0:06–0:14 | Mini-lecture: the anatomy of a good prompt |
| 0:14–0:20 | Hands-on: fix the bad prompt |
| 0:20–0:46 | Team work: §3, §4, §5, §6 |
| 0:46–0:50 | Exit ticket |

## 0:01 – Demo: Vague vs. Specific (5 min)
Run the tip calculator demo from the 4-week Week 2: "Make a tip calculator" vs. the detailed prompt. Have the class list the decisions the AI made on its own in the vague version.

## 0:06 – Anatomy of a Good Prompt (8 min)
Use the 4-week Week 2 talking points:
- The six parts: role/audience, context, task, constraints, examples, output format
- Edge cases, "ask it to ask," iterating in small steps, and pasting the exact error
- Context files (`AGENTS.md` / `CLAUDE.md`): **the brief is that file for your project**

Add one point that sets up today's §6: **guardrails are constraints too.** Telling the AI what *not* to do ("no external libraries," "don't add features") and how to report ("list your assumptions") is as important as telling it what to build.

## 0:14 – Fix the Bad Prompt (6 min)
Teams rewrite *"Make a grade calculator"* using all six parts (4 min). Then the instructor runs the original and one team's rewrite on the projector (2 min). *(This saves time compared to having every team run its own.)*

## 0:20 – Team Work (26 min)
Show example-brief.md §3–6 as a model (1 min).

**§3 Context & Tech Stack (4 min):** audience for the code, tech stack (one `.py` file with Streamlit and the standard library, no HTML/CSS/JavaScript, data in a JSON file), constraints, conventions.

**§4 Data & Screens (10 min):**
- Data: each entity's fields, types, and **allowed values**
- Screens: what each page shows, its boxes and buttons and what happens when each is used, bad input, and the empty state

**§5 Examples (6 min):** at least 2 concrete input → output examples, including one edge case.

**§6 Rules for the AI (5 min):** start from the template's default rules and add 2 project-specific ones. For example: "Use the exact labels and messages in quotation marks," or "Never show a Python error on the page: show a plain message instead."

## 0:46 – Exit Ticket (4 min)
1. Name 4 of the 6 parts of a good prompt.
2. Rewrite this to be better: *"Write a function that sorts names."*
3. Why should a prompt tell the AI to list its assumptions?

**Scribe check:** the instructor initials §3–6.

**Preview:** "Next week the AI builds your app, and you find out whether it's right."
