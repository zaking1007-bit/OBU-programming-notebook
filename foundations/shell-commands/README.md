# 🏴‍☠️ Terminal Treasure Hunt

A scavenger-hunt style activity that teaches first-year students basic shell
commands (Windows PowerShell/Command Prompt **and** Mac Terminal) by having
them navigate a real folder structure, uncover hidden clues, and finish by
committing their proof-of-completion to GitHub.

## What's in this folder

| File | Purpose |
|---|---|
| [INSTRUCTOR_GUIDE.md](INSTRUCTOR_GUIDE.md) | Setup instructions, timing, teaching tips, answer key, grading rubric |
| [STUDENT_GUIDE.md](STUDENT_GUIDE.md) | The scavenger hunt itself — hand this to students |
| [CHEAT_SHEET.md](CHEAT_SHEET.md) | Side-by-side Windows vs. Mac command reference |
| [GITHUB_CHECKIN.md](GITHUB_CHECKIN.md) | Step-by-step guide for the final GitHub submission |
| [setup/setup_mac.sh](setup/setup_mac.sh) | Script that generates the hunt folder structure on macOS/Linux |
| [setup/setup_windows.ps1](setup/setup_windows.ps1) | Script that generates the hunt folder structure on Windows |
| [ANSWER_KEY.md](ANSWER_KEY.md) | Instructor-only: full solution walkthrough and secret phrase |

## Quick start (instructor)

1. Read [INSTRUCTOR_GUIDE.md](INSTRUCTOR_GUIDE.md).
2. Run the setup script on each student machine (or have students run it
   themselves as "Station 0" — it's simple enough to be part of the lesson).
3. Hand out [STUDENT_GUIDE.md](STUDENT_GUIDE.md) and [CHEAT_SHEET.md](CHEAT_SHEET.md).
4. Students work through 8 stations + a final GitHub check-in.
5. Use [ANSWER_KEY.md](ANSWER_KEY.md) to verify the secret phrase and grade submissions.

## Learning goals

By the end of the activity, students will be able to:
- Explain what a shell/terminal is and open one on Windows and Mac
- Navigate directories (`pwd`/`cd`, `cd`)
- List files, including hidden ones (`ls`, `ls -a` / `dir`, `dir /a`)
- Create directories and files (`mkdir`, `touch` / `mkdir`, `echo >`)
- View file contents (`cat` / `type`)
- Copy and move files (`cp`, `mv` / `copy`, `move`)
- Search inside files (`grep` / `findstr`)
- Delete files safely (`rm` / `del`)
- Initialize a git repo, commit, and push work to GitHub
