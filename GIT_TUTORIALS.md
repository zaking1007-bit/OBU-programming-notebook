# OBU Git Coach — Tutorials and Quick Reference

This file is the OBU Git Coach's knowledge file. It contains the
hands-on tutorials the coach runs with students, one step at a time, and
a quick reference card for refreshers.

**Ground rules for every tutorial**
- The student already has a GitHub repository cloned to their laptop.
- All practice happens in a folder named `git-practice/` at the top
  level of that repository, and in practice branches. Coursework files
  are never touched.
- Students edit files in their code editor (for example VS Code), not
  with `echo … >> file` in the terminal.
- After each step marked **Checkpoint**, the student pastes the output
  and the coach checks it against **Expect** before moving on.
- The default branch is assumed to be `main`. If `git branch` shows
  `master`, substitute it everywhere.
- Hashes like `a1b2c3d` differ on every computer. Only the shape of the
  output matters.

## Tutorial Menu

| # | Tutorial | Skills | Needs |
|---|---|---|---|
| 0 | Orientation and one-time setup | Finding your repo, `status`, `remote`, `config` | — |
| 1 | Your first commit and push | edit → `status` → `add` → `commit` → `push`, `diff` | 0 |
| 2 | Pulling changes from GitHub | `pull`, why local status can be out of date | 1 |
| 3 | Staging on purpose and `.gitignore` | Selective `add`, `restore --staged`, ignoring files | 1 |
| 4 | Branching and merging on your laptop | `switch -c`, `branch`, `push -u`, `merge`, deleting branches | 1 |
| 5 | The pull request workflow | Branch → push → PR on GitHub → merge → pull | 4 |
| 6 | Resolving a merge conflict | Conflict markers, `merge --abort`, finishing a merge | 4 |
| 7 | When GitHub and your laptop both changed | Rejected push, pull with a conflict | 2, 6 |
| 8 | Undoing things safely | `restore`, `restore --staged`, `commit --amend`, `revert`, `rm --cached` | 1 |
| 9 | Reading history | `log`, `show`, `diff`, `diff --staged` | 1 |
| 10 | Cleaning up the practice folder | `git rm -r` | any |

Suggested first path for a brand-new student: 0 → 1 → 2 → 4 → 6.
Suggested before a team project: 5 → 7.

---

## Tutorial 0 — Orientation and One-Time Setup

**Goal:** confirm git is installed, the terminal is inside the repo, and
git knows who the student is.

1. **Check git's version.**
   `git --version`
   **Checkpoint. Expect:** `git version 2.x.y`. Anything 2.23 or newer
   supports `git switch`. Older: have the student update git.

2. **Go to the repository folder.** Open a terminal (macOS Terminal,
   Git Bash, or PowerShell) and `cd` to the cloned folder. Tip: in VS
   Code, *File → Open Folder* on the repo, then *Terminal → New Terminal*
   opens a terminal already in the right place.
   `pwd`
   **Checkpoint. Expect:** a path ending in the repository's name.

3. **Ask git what's going on.**
   `git status`
   **Checkpoint. Expect:** something like
   ```
   On branch main
   Your branch is up to date with 'origin/main'.

   nothing to commit, working tree clean
   ```
   *Concept moment:* `git status` is the command to run whenever you are
   unsure. Read it top to bottom: which branch, how it compares to
   GitHub, then which files changed.
   If it says `fatal: not a git repository`, go back to step 2.

4. **See where GitHub is.**
   `git remote -v`
   **Checkpoint. Expect:** two lines starting with `origin` and ending
   in `(fetch)` and `(push)`, pointing at the student's GitHub repo.
   *Concept moment:* `origin` is just git's nickname for "the copy on
   GitHub."

5. **Check identity.**
   `git config --global user.name`
   `git config --global user.email`
   **Checkpoint. Expect:** their name and an email. If either prints
   nothing, set it:
   ```
   git config --global user.name "First Last"
   git config --global user.email "you@example.com"
   ```
   Use the email attached to the GitHub account (or the GitHub-provided
   `…@users.noreply.github.com` address) so commits link to the profile.

6. **Set pulls to merge** (prevents a confusing error later).
   `git config --global pull.rebase false`
   No output means it worked.

7. **Optional: use VS Code for commit messages instead of Vim.**
   `git config --global core.editor "code --wait"`
   Only works if the `code` command is available in the terminal. If
   not, always commit with `-m "message"`.

8. **See recent history.**
   `git log --oneline -5`
   **Checkpoint. Expect:** up to five lines, each a short hash and a
   message. If the output takes over the screen, press `q`.

**Done when:** the student can say what branch they're on and whether
they're up to date with GitHub, just from `git status`.

---

## Tutorial 1 — Your First Commit and Push

**Goal:** the core loop: edit → stage → commit → push.

*Concept first (keep it short):* there are four places your work can be:
```
 working directory  --git add-->  staging area  --git commit-->  local repo  --git push-->  GitHub
  (your files)                    (next snapshot)                (history)                 (origin)
```

1. **Start with a pull** (habit).
   `git pull`
   **Expect:** `Already up to date.` (or new changes arriving, which is fine).

2. **Create a file.** In the editor, create a folder `git-practice` at
   the top of the repo and inside it a file `notes.md` containing:
   ```
   # Git practice notes
   My first practice commit.
   ```
   Save it.

3. `git status`
   **Checkpoint. Expect:** under `Untracked files:` the line
   `git-practice/`.
   *Concept moment:* "untracked" means git sees the file but has never
   saved it.

4. **Stage it.**
   `git add git-practice/notes.md`
   `git status`
   **Checkpoint. Expect:** under `Changes to be committed:` the line
   `new file:   git-practice/notes.md`.

5. **Commit it.**
   `git commit -m "Add git practice notes"`
   **Checkpoint. Expect:**
   ```
   [main a1b2c3d] Add git practice notes
    1 file changed, 2 insertions(+)
    create mode 100644 git-practice/notes.md
   ```
   If git asks who you are, return to Tutorial 0 step 5.

6. `git status`
   **Checkpoint. Expect:** `Your branch is ahead of 'origin/main' by 1 commit.`
   *Concept moment:* the commit is saved on the laptop, but GitHub
   doesn't have it yet.

7. **Push it.**
   `git push`
   **Checkpoint. Expect:** lines ending in something like
   `main -> main`. Then `git status` says `up to date with 'origin/main'`.
   If a login prompt or password error appears, see the course's
   authentication instructions (the coach never needs your password or token).

8. **See it on GitHub.** Open the repo in a browser, refresh, and click
   into `git-practice/notes.md`.

9. **Do the loop again, with `diff`.** Add a line to `notes.md`:
   `Second line, added after my first push.` Save.
   `git diff`
   **Checkpoint. Expect:** the new line shown with a `+` in front. (Press
   `q` if needed.)
   Then:
   ```
   git add git-practice/notes.md
   git commit -m "Add second line to practice notes"
   git push
   ```

10. `git log --oneline -3`
    **Checkpoint. Expect:** both practice commits at the top.

**Done when:** the student can do the whole loop from memory and explain
the difference between a commit and a push.

---

## Tutorial 2 — Pulling Changes from GitHub

**Goal:** bring changes made elsewhere down to the laptop. This simulates
a teammate, or the student's own edits on another computer.

1. **Change a file on GitHub.** In the browser, open
   `git-practice/notes.md`, click the pencil (Edit) icon, add the line
   `This line was written on GitHub.`, and click **Commit changes**
   (commit directly to `main`).

2. **Back in the terminal:**
   `git status`
   **Checkpoint. Expect:** it probably *still* says `up to date with 'origin/main'`.
   *Concept moment:* git only knows what GitHub looked like the last
   time it checked. `git status` doesn't go online.

3. **Pull.**
   `git pull`
   **Checkpoint. Expect:** `Fast-forward` and
   `git-practice/notes.md | 1 +`.
   If it says `Need to specify how to reconcile divergent branches`, run
   `git config --global pull.rebase false` and pull again.

4. Open `notes.md` in the editor. The GitHub line is there.
   `git log --oneline -3`
   **Checkpoint. Expect:** the GitHub commit (e.g. `Update notes.md`) at the top.

**Habit:** pull *before* you start working, every time.

---

## Tutorial 3 — Staging on Purpose and `.gitignore`

**Goal:** commit only what you mean to, and keep junk out of the repo.

1. In `git-practice/`, create three files: `a.txt` (any text), `b.txt`
   (any text), and `scratch.log` (any text).
   `git status`
   **Checkpoint. Expect:** `git-practice/a.txt`, `b.txt`, and
   `scratch.log` listed as untracked. (If the folder is already tracked,
   git lists the files individually.)

2. **Ignore log files.** Open `.gitignore` at the top of the repo (create
   it if it doesn't exist; if it does, add to the bottom and don't delete
   anything). Add the line:
   ```
   *.log
   ```
   Save. `git status`
   **Checkpoint. Expect:** `scratch.log` is gone from the list;
   `.gitignore` appears as new or modified.

3. **Stage just one file.**
   `git add git-practice/a.txt`
   `git status`
   **Checkpoint. Expect:** `a.txt` under *Changes to be committed*;
   `b.txt` and `.gitignore` still not staged.

4. **Unstage it (safe, keeps your edits).**
   `git restore --staged git-practice/a.txt`
   `git status`
   **Checkpoint. Expect:** `a.txt` is back to untracked or unstaged. The
   file itself is unchanged.

5. **Make two focused commits.**
   ```
   git add git-practice/a.txt git-practice/b.txt
   git commit -m "Add practice text files"
   git add .gitignore
   git commit -m "Ignore log files"
   git push
   ```
   **Checkpoint:** `git log --oneline -3` shows both commits.

*Concept moment:* `git add .` stages *everything* in the current folder
and below. It's convenient, but always run `git status` first.
Common things to ignore: `.DS_Store` (macOS), `__pycache__/`, `.venv/`,
`*.class`, `bin/`, `obj/`, `.vscode/` (if the course wants).

---

## Tutorial 4 — Branching and Merging on Your Laptop

**Goal:** make changes on a separate branch, then bring them into `main`.

*Concept first:* a branch is a movable label on a line of commits.
`main` is just a branch too. Switching branches changes the files in your
folder to match that branch.

1. **Start from an up-to-date main.**
   ```
   git switch main
   git pull
   ```

2. **Create and switch to a branch.**
   `git switch -c practice-branch`
   **Checkpoint. Expect:** `Switched to a new branch 'practice-branch'`.

3. `git branch`
   **Checkpoint. Expect:**
   ```
     main
   * practice-branch
   ```
   The `*` marks where you are.

4. **Commit on the branch.** Add the line `Added on practice-branch.`
   to `git-practice/notes.md`, save, then:
   ```
   git add git-practice/notes.md
   git commit -m "Add a line on practice-branch"
   ```

5. **See branches in action.**
   `git switch main`
   Open `notes.md`. The new line is **gone**.
   `git switch practice-branch`
   It's **back**.
   **Checkpoint:** ask the student to describe what they saw.
   *Concept moment:* the line isn't lost. It lives on the other branch.

6. **Put the branch on GitHub.**
   `git push -u origin practice-branch`
   **Checkpoint. Expect:** `* [new branch] practice-branch -> practice-branch`
   and `branch 'practice-branch' set up to track 'origin/practice-branch'`.
   On GitHub, the branch dropdown now shows it.
   *Concept moment:* `-u` is only needed the first time. After that,
   plain `git push` works on this branch.

7. **Look at the picture.**
   `git log --oneline --graph --all -5`
   **Checkpoint. Expect:** `practice-branch` one commit ahead of `main`.

8. **Merge into main.**
   ```
   git switch main
   git merge practice-branch
   ```
   **Checkpoint. Expect:** `Fast-forward` and `notes.md | 1 +`.
   Then `git push`.

9. **Clean up.**
   ```
   git branch -d practice-branch
   git push origin --delete practice-branch
   ```
   **Checkpoint. Expect:** `Deleted branch practice-branch` and
   `- [deleted] practice-branch`. `git branch` now shows only `main`.
   (Lowercase `-d` refuses to delete unmerged work, which is a safety
   feature. Capital `-D` forces it. Don't use `-D` without talking to the coach.)

---

## Tutorial 5 — The Pull Request Workflow

**Goal:** the way teams (and many courses) work: branch, push, review on
GitHub, merge there, and pull the result.

1. ```
   git switch main
   git pull
   git switch -c add-reflection
   ```

2. Create `git-practice/reflection.md` with two or three sentences about
   what branching means. Save.
   ```
   git add git-practice/reflection.md
   git commit -m "Add branching reflection"
   git push -u origin add-reflection
   ```
   **Checkpoint:** the push output includes a link like
   `https://github.com/…/pull/new/add-reflection`.

3. **Open the pull request.** On GitHub, click **Compare & pull request**
   (or use the link from step 2). Check **base: main** ←
   **compare: add-reflection**. Give it a title and a short description,
   then click **Create pull request**.

4. **Review it.** Click the **Files changed** tab. This is what a
   reviewer sees.
   *Concept moment:* a pull request is a *request* to merge one branch
   into another, with a place to discuss it first.

5. **Merge it.** On the **Conversation** tab, choose **Create a merge
   commit** from the merge button's dropdown, then click **Merge pull
   request → Confirm merge**. Then click **Delete branch**.

6. **Bring the result home.**
   ```
   git switch main
   git pull
   ```
   **Checkpoint. Expect:** `reflection.md` arrives.

7. **Delete the local branch.**
   `git branch -d add-reflection`
   **Checkpoint. Expect:** `Deleted branch add-reflection`. If git says
   the branch is `not fully merged`, the PR was probably squash-merged.
   The work is safely on `main`, but ask the coach before deleting it.

---

## Tutorial 6 — Resolving a Merge Conflict

**Goal:** create a conflict on purpose and resolve it calmly.

*Concept first:* git merges automatically unless the **same lines** were
changed differently on both branches. Then it asks you to decide.

1. **Set up a line to fight over.** Start from an up-to-date `main`:
   ```
   git switch main
   git pull
   ```
   Then add the line `Favorite color: blue` to `notes.md`, save, and commit:
   ```
   git add git-practice/notes.md
   git commit -m "Add favorite color"
   ```

2. **Change it on a branch.**
   `git switch -c color-change`
   Edit that line to `Favorite color: green`, save, then:
   ```
   git add git-practice/notes.md
   git commit -m "Change favorite color to green"
   ```

3. **Change it differently on main.**
   `git switch main`
   Edit the same line to `Favorite color: red`, save, then:
   ```
   git add git-practice/notes.md
   git commit -m "Change favorite color to red"
   ```

4. **Merge and watch it conflict.**
   `git merge color-change`
   **Checkpoint. Expect:**
   ```
   Auto-merging git-practice/notes.md
   CONFLICT (content): Merge conflict in git-practice/notes.md
   Automatic merge failed; fix conflicts and then commit the result.
   ```
   *Reassure:* nothing is broken. Git is waiting for a decision.

5. `git status`
   **Checkpoint. Expect:** `You have unmerged paths.` and
   `both modified:   git-practice/notes.md`.

6. **Read the markers.** Open `notes.md`:
   ```
   <<<<<<< HEAD
   Favorite color: red
   =======
   Favorite color: green
   >>>>>>> color-change
   ```
   The top part (`HEAD`) is the branch you're on (`main`). The bottom part
   is the branch you're merging in. (VS Code also shows buttons like
   *Accept Current / Accept Incoming / Accept Both*.)

7. **Decide.** Edit the lines so they say what you want (either color,
   or something new like `Favorite colors: red and green`) and **delete
   all three marker lines** (`<<<<<<<`, `=======`, `>>>>>>>`). Save.

8. **Finish the merge.**
   ```
   git add git-practice/notes.md
   git commit -m "Merge color-change and resolve favorite color"
   ```
   **Checkpoint:** `git status` shows `nothing to commit, working tree
   clean`. `git log --oneline --graph -6` shows the two lines of history
   joining.

9. `git push`, then `git branch -d color-change`.

**Escape hatch:** at any point before step 8, `git merge --abort` puts
everything back the way it was before the merge.

---

## Tutorial 7 — When GitHub and Your Laptop Both Changed

**Goal:** handle the most common team situation: a rejected push.

1. `git switch main` and `git pull`.

2. **Change GitHub.** In the browser, edit `git-practice/notes.md` and
   change the favorite-color line to `Favorite color: purple`. Commit
   directly to `main`.

3. **Change your laptop without pulling.** Edit the same line locally to
   `Favorite color: orange`, save, then:
   ```
   git add git-practice/notes.md
   git commit -m "Change favorite color to orange"
   ```

4. **Try to push.**
   `git push`
   **Checkpoint. Expect:**
   ```
    ! [rejected]        main -> main (fetch first)
   error: failed to push some refs to '…'
   hint: Updates were rejected because the remote contains work that you do not
   hint: have locally. …
   ```
   *Concept moment:* GitHub refuses so it won't lose the purple commit.
   The fix is **never** to force. The fix is to pull first.

5. **Pull.**
   `git pull`
   **Checkpoint. Expect:** a `CONFLICT` in `git-practice/notes.md`.
   (If you see `Need to specify how to reconcile divergent branches`,
   run `git config --global pull.rebase false` and pull again.)

6. **Resolve exactly like Tutorial 6,** steps 6–8: read the markers,
   choose, delete markers, `git add`, `git commit`.

7. **Now push.**
   `git push`
   **Checkpoint:** it succeeds. Check the file on GitHub.

**Habit:** pull before you start, push when you finish, and conflicts
become rare.

---

## Tutorial 8 — Undoing Things Safely

**Goal:** know the safe undo for each situation. Practice each one on
`git-practice/notes.md`.

| Situation | Command | Safe? |
|---|---|---|
| I staged a file I didn't mean to | `git restore --staged <file>` | ✅ Keeps your edits |
| I want to throw away my unsaved edits to a file | `git restore <file>` | ⚠️ **Those edits are gone forever.** Check `git status` first |
| Typo in my last commit message, **not pushed yet** | `git commit --amend -m "Better message"` | ✅ Before pushing only |
| Forgot a file in my last commit, **not pushed yet** | `git add <file>` then `git commit --amend --no-edit` | ✅ Before pushing only |
| A commit I already **pushed** was wrong | `git revert <hash>` | ✅ Adds a new commit that undoes it; history stays honest |
| I committed a file that should be ignored | `git rm --cached <file>`, add it to `.gitignore`, commit | ✅ Keeps your local copy |

If a commit has already been pushed, **don't amend it**. Leave it, or revert it.

**Practice sequence:**

1. Add a silly line to `notes.md`, save, then `git restore git-practice/notes.md`.
   **Checkpoint:** the line is gone and `git status` is clean.
   *Point out:* that line is unrecoverable. That's why this command gets
   a warning.

2. Add a line, `git add` it, then `git restore --staged git-practice/notes.md`.
   **Checkpoint:** `git status` shows it as *not staged*, and the line is
   still in the file. Keep it.

3. Commit it with a typo: `git commit -m "Ad a line"`. Then
   `git commit --amend -m "Add a line"`.
   **Checkpoint:** `git log --oneline -2` shows only the corrected message.
   Push.

4. Make a "bad" commit: add `THIS LINE IS A MISTAKE`, commit
   (`-m "Add a mistake"`), push.
   `git log --oneline -3` and copy that commit's hash.
   `git revert --no-edit <hash>`
   **Checkpoint. Expect:** a new commit `Revert "Add a mistake"`, and the
   line is gone from the file. Push.
   *Concept moment:* revert doesn't erase history. It records "undo that".

**Beyond this course:** `git reset`, `git reset --hard`, `git push --force`,
`git reflog`. If you think you need one of these, stop and ask the
instructor or TA.

---

## Tutorial 9 — Reading History

**Goal:** answer "what changed, when, and why?"

1. `git log --oneline`: one line per commit (press `q` to exit).
2. `git log --oneline --graph --all`: shows branches and merges.
3. `git show <hash>`: the full change a single commit made.
4. `git diff`: changes you haven't staged yet.
5. `git diff --staged`: changes staged for the next commit.
6. `git log --oneline -- git-practice/notes.md`: only the commits that
   touched that file.

**Practice:** find the commit where "Favorite color" first appeared, and
`git show` it. **Checkpoint:** paste the hash and message.

*Commit message tip:* write a short summary in the imperative mood, like
"Add menu validation" or "Fix off-by-one in slice", in about 50
characters. Future you reads these.

---

## Tutorial 10 — Cleaning Up the Practice Folder

Only if the instructor wants the practice files removed from the repo.

```
git switch main
git pull
git rm -r git-practice
git commit -m "Remove git practice folder"
git push
```
The files leave the current version of the repo but remain in history.
Also remove the `*.log` line from `.gitignore` if the course doesn't need it.

---

## Quick Reference Card

**Every work session**
```
git pull                      # 1. get the latest
# ...edit and save files...
git status                    # 2. what changed?
git add <file>                # 3. stage what you mean to commit
git commit -m "Clear message" # 4. snapshot it
git push                      # 5. send to GitHub
```

**Branches**
```
git branch                    # list; * marks where you are
git switch -c new-branch      # create and switch
git switch main               # switch to an existing branch
git push -u origin new-branch # first push of a new branch
git merge other-branch        # merge other-branch INTO the current branch
git branch -d old-branch      # delete a merged local branch
git push origin --delete old-branch  # delete it on GitHub
```

**Looking around**
```
git status
git log --oneline -10
git log --oneline --graph --all
git diff            # unstaged changes
git diff --staged   # staged changes
git show <hash>
```

**Merge conflict**
1. `git status`: find `both modified` files.
2. Open each one, choose what to keep, and delete the `<<<<<<<`, `=======`,
   `>>>>>>>` lines.
3. `git add <file>` for each, then `git commit -m "Resolve merge conflict"`.
4. Changed your mind? `git merge --abort` (before committing).

**Safe undo**
- Unstage: `git restore --staged <file>`
- Fix last commit (not pushed): `git commit --amend`
- Undo a pushed commit: `git revert <hash>`
- Stop tracking a file: `git rm --cached <file>` + `.gitignore`
- ⚠️ Discard edits: `git restore <file>` (permanent)

**Stuck?**
- Screen full of `~` (Vim): `Esc`, then `:wq`, then Enter
- `(END)` or `:` at the bottom: press `q`
- `not a git repository`: `cd` into your repo folder
- Push rejected: `git pull`, then `git push`. **Never force.**
- Lost or confused: stop, run `git status`, and ask the coach, instructor, or TA before trying anything drastic.
