# Week 3 (3-Week Version): Verifying, Agents, Responsible Use & the Live Build

**Goal:** Students learn how coding agents work, practice catching problems in AI code, consider responsible use, and build their app with an AI. Every student runs it on their own laptop and tests it against the team's verification plan.

**Brief sections completed today:** §7 Verification Plan, §8 Iteration Log, §9 AI Use Statement

**Bring:** printed copies of the student part of spot-the-bug.md.

**Instructor prep:** Do a dry run with example-brief.md (generate, save, `streamlit run`) and share that file as a backup. Check that every student finished the Week 1 [laptop check](../streamlit-setup.md). Each team needs one laptop with an AI chat tool.

## Timing (50 min)
| Time | Activity |
|------|----------|
| 0:00–0:01 | Rotate roles |
| 0:01–0:09 | Mini-lecture: kinds of AI coding tools; how to verify AI code |
| 0:09–0:17 | Activity: Spot the Bug |
| 0:17–0:23 | Lightning discussion: using AI responsibly |
| 0:23–0:29 | Team work: §7 Verification Plan |
| 0:29–0:45 | Team build: run, verify, and iterate on every laptop |
| 0:45–0:50 | §9 AI Use Statement and exit ticket |

## 0:01 – Tools and Verification (8 min)
**Kinds of tools (3 min):**
- **Chat assistant:** you ask and copy code in and out.
- **Autocomplete:** suggests code in your editor as you type.
- **Coding agent:** works in a loop. It reads files, edits code, runs tests, sees the results, and repeats. Draw the agent loop from the 4-week Week 3. It's powerful because it can check its own work, and risky because it acts quickly. **The human stays in the loop.**

**How to verify (5 min):** the six steps from the 4-week Week 3:
1. Run it.
2. Test it against the requirements, including edge cases.
3. Read it.
4. Check that everything it uses exists. Hallucinated packages can be malicious.
5. Check security: no secrets in code, and don't paste secrets into AI tools.
6. Check that it matches the spec, not just that it runs.

## 0:09 – Spot the Bug (8 min)
Hand out spot-the-bug.md. Teams get 5 minutes to name the problem in each snippet in one sentence. Spend 3 minutes on the key, asking: *which verification step catches each one?* End with: only one of the five snippets crashes, and Snippet 5 (the Streamlit rerun) is the bug most likely to show up in their own app today.

## 0:17 – Using AI Responsibly (6 min)
Three scenarios from the 4-week Week 4, about 2 minutes each (pairs talk, take one answer, give the key point):
1. **Academic integrity:** a "no AI" lab, used "just to check." *Know each course's policy, and disclose AI use when it's allowed.*
2. **Privacy:** pasting a file with a database password into a free chatbot. *Never paste secrets or other people's data.*
3. **Your own learning:** letting AI write all your code this semester. *You can't verify code you can't read. Use AI as a tutor.*

Close with: **"If the code ships with a bug, it's your bug, not the AI's."**

## 0:23 – §7 Verification Plan (6 min)
Show example-brief.md §7 as a model.
- **Browser tests:** one checkbox per done check in §2, plus at least 2 edge cases from §5. Every teammate will run some of these on their own laptop.
- **Code review checklist:** 3–5 items, such as only `streamlit` and standard-library imports, no HTML/CSS/JavaScript, no secrets, data saved with the `json` module, values that must survive a click in `st.session_state`, and assumptions listed.

## 0:29 – Team Build: Run, Verify, Iterate (16 min)
Every team builds from its own brief, and every student runs and tests the result on their own laptop.
1. **Build (3 min):** The Prompter pastes the whole brief into the team's AI chat. Everyone copies the code into a file with the name the brief gives and starts it: `python3 -m streamlit run <file name>.py` (Windows: `py -m streamlit run …`). The team predicts which tests will fail.
2. **Verify (5 min):** The Lead splits the §7 browser tests among the team, and each student runs theirs on their own laptop. The Skeptic checks the code against the review checklist. Did the AI list its assumptions?
3. **Iterate (5 min):** Pick one failure and decide its cause. **Spec gap** (the brief was missing or unclear): fix the brief and regenerate. **AI mistake** (the brief was clear): send a focused follow-up prompt. Everyone reruns and re-tests.
4. **Log (2 min):** the Scribe fills in §8 Iteration Log: the prompt, what happened, the cause, and the fix.
5. **Debrief (1 min):** one team shares a failure and its cause.

**Takeaway:** **changing the words changes the software**, but a clear brief doesn't stop the AI from making mistakes. It makes them easy to catch, because a test fails. That's why the verification plan matters even when the brief is good.

> Fallback if teams don't have AI access: before class, generate code from the example brief and a deliberately vague brief, and share the files. Students download them, run them on their laptops, and test.
>
> If a student's laptop can't run Streamlit, they test alongside a teammate.

## 0:45 – Wrap-Up (5 min)
**§9 AI Use Statement & Retrospective (2 min):** which tools we used and for what, where the AI did well, where it failed and why, and what we'd change in the brief.

**Exit ticket (3 min):**
1. What can a coding agent do that a chat assistant can't?
2. Name one thing you should never paste into an AI tool.
3. Your AI-written code runs without errors. Name two more things you'd check.

**Collect:** the final AI Build Brief from each team (rubric).
