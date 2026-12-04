# Resume Project Coach: Student Guide

## What the coach does

The Resume Project Coach is an AI assistant that interviews you about a class project so you can write a strong resume description yourself. It asks questions, reads your PRD and code if you share them, and gives you organized notes. **It will not write your description or bullets for you**, even if you ask.

That is on purpose:

- Anything on your resume can come up in an interview. If you wrote the line, you can explain it.
- Recruiters see a lot of generic, AI-written bullets. Specific details in your own words stand out.
- Explaining your own work clearly is a skill you will use in every interview. This is practice.

A session takes about 20–40 minutes. At the end you have a **Project Fact Sheet** to write from, and the coach will review your drafts.

## Before you start

Gather what you have. None of it is required, but each item means fewer questions you have to answer from memory.

- [ ] **Your project folder**, opened in VS Code (File → Open Folder). This lets the coach read your code and Git history.
- [ ] **The PRD** or assignment spec. Copy it into your project folder if it isn't already there.
- [ ] **Your README**, written analysis or report, and any slides.
- [ ] **Results files** such as `benchmark_results.csv`, `tournament_results.csv`, `performance_log.csv` or test output.
- [ ] **The kind of job you're applying for**, for example a backend, full-stack or ML internship. It changes what you should emphasize.

If you worked on a team, have a rough idea of who built which parts. The coach will ask.

## Where it is in your repo

The coach is already in your repo, so there is nothing to install. It lives at `.github/skills/resume-project-coach/SKILL.md`. VS Code's GitHub Copilot Chat finds it automatically when you open your repo in VS Code.

1. Make sure you have the GitHub Copilot Chat extension installed and are signed in to GitHub. The free Copilot plan works, and students can get Copilot Pro free through the GitHub Student Developer Pack.
2. Open your **whole repo folder** in VS Code (File → Open Folder → `obu-programming-notebook`), not just your project subfolder. Copilot looks for skills in the `.github` folder at the top of the folder you open.
3. Open Copilot Chat and type `/`. You should see **resume-project-coach** in the list.

**Using it in other projects:** copy the `resume-project-coach` folder to your personal skills folder, `~/.copilot/skills/` (Windows: `C:\Users\<you>\.copilot\skills\`). It then works in every folder you open.

## Run a session

1. Open your project folder in VS Code and open Copilot Chat. Choose **Agent** mode if your chat has a mode picker, so the coach can read your files.
2. Start the coach with the slash command and a little context, for example:

   ```text
   /resume-project-coach My CIS 2623 class project. The PRD is in my project folder. Applying for full-stack internships.
   ```

3. Answer its questions. It asks one to three at a time. Short answers are fine, and "I'm not sure, let me check" is a good answer. Open the file and look.
4. Expect follow-up questions. When you say "I worked on the backend" or "it was fast," it will ask what exactly, and how you know. Those details are what make a resume line strong.
5. Be honest about team work and numbers. Say which parts were yours. Don't guess at numbers; if you don't have one, the coach will suggest something you can measure.
6. When you're done, ask for your **Project Fact Sheet**. Save it somewhere, such as a file in your project folder.
7. Write your description yourself from the fact sheet: a title line plus 2–4 bullets.
8. Paste your draft back into the chat. The coach points out what's vague, missing or overstated, as questions. Revise and repeat until you're happy.

You can stop and come back later. Paste your fact sheet into a new chat to pick up where you left off.

## Using it without Copilot

The coach is a standard skill file, so it also works in other AI tools.

| Tool | Install | Start a session |
| --- | --- | --- |
| Claude Code (terminal or VS Code extension) | Copy the folder to `~/.claude/skills/resume-project-coach/` | Type `/resume-project-coach` |
| Claude on the web (claude.ai) | Zip the folder, then upload it in Settings → Capabilities → Skills | Ask for help putting your project on your resume |
| Any other chatbot | Nothing to install | Open `SKILL.md`, paste its full text as your first message, then say "Let's start" |

Web chatbots can't see the files on your computer, so upload or paste your PRD, README and the most important code files when the coach asks for them.

## Troubleshooting

| Problem | What to try |
| --- | --- |
| `/resume-project-coach` doesn't appear when you type `/` | Check that the file is named exactly `SKILL.md` and sits at `.github/skills/resume-project-coach/SKILL.md` in the folder you opened. If you opened only a subfolder, open the whole repo instead. Then restart VS Code. |
| The coach says it can't see your files | Make sure you opened the project *folder*, not a single file, and that you're in Agent mode. Or attach files with `#file` in the chat, or paste them in. |
| A private GitHub repo link doesn't work | The coach can't log in to GitHub. Open the cloned folder locally, or paste the relevant files. |
| The coach writes bullets for you anyway | Some AI models follow the instructions less reliably. Tell it "Don't write it for me, just ask me questions," and don't copy what it wrote. Your description needs to be your own work. |
| The answers feel generic or repetitive | Share your PRD and code so it has specifics to ask about, or try a different model in the model picker. |
| You don't have time for a full session | Say so. Ask it to focus on your personal contribution and one measurable result; those matter most. |
