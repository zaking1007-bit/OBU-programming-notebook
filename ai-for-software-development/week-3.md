# Week 3 (3-Week Version): Verifying, Agents, Responsible Use & the Live Build

**Goal:** Students learn how coding agents work, practice catching problems in AI code, consider responsible use, and test a live AI build against their own verification plan.

**Brief sections completed today:** §7 Verification Plan, §8 Iteration Log, §9 AI Use Statement

**Bring:** printed copies of the student part of spot-the-bug.md.

**Instructor prep:** An AI coding assistant open on the projector. Do a dry run with example-brief.md.

## Timing (50 min)
| Time | Activity |
|------|----------|
| 0:00–0:01 | Rotate roles |
| 0:01–0:09 | Mini-lecture: kinds of AI coding tools; how to verify AI code |
| 0:09–0:17 | Activity: Spot the Bug |
| 0:17–0:23 | Lightning discussion: using AI responsibly |
| 0:23–0:29 | Team work: §7 Verification Plan |
| 0:29–0:45 | Live build, verify, iterate (1 team) |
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
Hand out spot-the-bug.md. Teams get 5 minutes to name the problem in each snippet in one sentence. Spend 3 minutes on the key, asking: *which verification step catches each one?* End with: only one of the four snippets crashes.

## 0:17 – Using AI Responsibly (6 min)
Three scenarios from the 4-week Week 4, about 2 minutes each (pairs talk, take one answer, give the key point):
1. **Academic integrity:** a "no AI" lab, used "just to check." *Know each course's policy, and disclose AI use when it's allowed.*
2. **Privacy:** pasting a file with a database password into a free chatbot. *Never paste secrets or other people's data.*
3. **Your own learning:** letting AI write all your code this semester. *You can't verify code you can't read. Use AI as a tutor.*

Close with: **"If the code ships with a bug, it's your bug, not the AI's."**

## 0:23 – §7 Verification Plan (6 min)
Show example-brief.md §7 as a model.
- **Keyboard tests:** one checkbox per done check in §2, plus at least 2 edge cases from §5.
- **Code review checklist:** 3–5 items, such as only standard-library imports, no secrets, data saved with the `json` module, bad input can't crash it, and assumptions listed.

## 0:29 – Live Build, Verify, Iterate (16 min)
Choose one team's brief, either a volunteer or the most complete one.
1. **Build (4 min):** Paste the whole brief into the AI, save the code as the `.py` file named in the brief, and run it in a terminal on the projector. Have the class predict which tests will fail.
2. **Verify (5 min):** The team's Skeptic runs the §7 keyboard tests live, then checks the code quickly against the review checklist. Did the AI list its assumptions?
3. **Iterate (5 min):** Pick one failure and decide its cause. **Spec gap** (the brief was missing or unclear): fix the brief and regenerate. **AI mistake** (the brief was clear): send a focused follow-up prompt. Run it and re-test.
4. **Log (2 min):** Every team fills in §8 Iteration Log. The demo team records what actually happened. Other teams record which of *their* tests they predict would fail, and why.

**Takeaway:** **changing the words changes the software**, but a clear brief doesn't stop the AI from making mistakes. It makes them easy to catch, because a test fails. That's why the verification plan matters even when the brief is good.

> Fallback if there's no live AI access: run the example brief and a deliberately vague brief before class, and test the saved outputs live.

## 0:45 – Wrap-Up (5 min)
**§9 AI Use Statement & Retrospective (2 min):** which tools we used and for what, where the AI did well, where it failed and why, and what we'd change in the brief.

**Exit ticket (3 min):**
1. What can a coding agent do that a chat assistant can't?
2. Name one thing you should never paste into an AI tool.
3. Your AI-written code runs without errors. Name two more things you'd check.

**Collect:** the final AI Build Brief from each team (rubric).
