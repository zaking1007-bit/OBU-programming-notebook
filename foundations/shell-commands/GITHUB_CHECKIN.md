# 🐙 Final Step: Check Your Work into GitHub

This is where you prove you completed the hunt by using `git` — the same
version-control tool professional developers use every day — from the
shell.

You already have a GitHub repository from class called
**`obu-programming-notebook`**. You'll add your treasure hunt results to it
instead of creating a new repository.

## 1. Get a local copy of your repository

If you **don't already have this repo cloned** on this computer, clone it
now (replace `YOUR-USERNAME` with your GitHub username):

```bash
cd ~/Desktop
git clone https://github.com/YOUR-USERNAME/obu-programming-notebook.git
cd obu-programming-notebook
```

If you **already have it cloned** from an earlier class, just navigate into
it and pull the latest changes first, so you don't miss anything:

```bash
cd path/to/obu-programming-notebook
git pull
```

## 2. Create your proof-of-completion file

Create a new folder for this activity, then create `RESULTS.md` inside it:

```
mkdir treasure-hunt-results
cd treasure-hunt-results

touch RESULTS.md                  (Mac)
New-Item RESULTS.md               (Windows)
```

Open `RESULTS.md` in a text editor (or use the shell) and fill in your
completed word table and secret phrase from the STUDENT_GUIDE, for example:

```markdown
# My Terminal Treasure Hunt Results

| Station | Command skill        | Word found  |
|---------|-----------------------|-------------|
| 1       | Where am I?           | THE         |
| 2       | Look around           | SHELL       |
| 3       | Reveal hidden files   | IS          |
| 4       | Create folders/files  | YOUR        |
| 5       | Copy a file           | SUPERPOWER  |
| 6       | Move a file           | (n/a)       |
| 7       | Search inside a file  | NOW         |
| 8       | Delete a file         | GO!         |

**Secret phrase:** THE SHELL IS YOUR SUPERPOWER NOW GO!

Name: <your name>
Date: <today's date>
```

Save the file.

## 3. Commit your changes

Go back to the root of the repository and check what git sees:

```bash
cd ..
git status
```

You should see `treasure-hunt-results/` listed as an untracked folder. Now
stage and commit it:

```bash
git add treasure-hunt-results/RESULTS.md
git commit -m "Add treasure hunt results"
```

- `git status` — shows what's changed since your last commit.
- `git add <file>` — tells git "start tracking changes to this file."
- `git commit -m "..."` — saves a snapshot of your work with a short message.

## 4. Push to GitHub

```bash
git push
```

- `git push` — uploads your commit to your `obu-programming-notebook`
  repository on GitHub.

You may be prompted to log in to GitHub (a browser window may open, or you
may need a [personal access token](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens) instead of a password).

## 5. Verify

Refresh your `obu-programming-notebook` repository page in the browser. You
should see a `treasure-hunt-results/RESULTS.md` file listed. Click it to
confirm your table and secret phrase show up correctly.

✅ **Submit the link to your `RESULTS.md` file on GitHub to your
instructor** — that's your proof of completion!

## Troubleshooting

| Problem | Likely fix |
|---|---|
| `git: command not found` | Install Git from [git-scm.com](https://git-scm.com/downloads), then restart your terminal. |
| `fatal: not a git repository` | Make sure you're inside the `obu-programming-notebook` folder (`pwd`/`cd` to check), and that you cloned it in step 1. |
| `fatal: repository not found` when cloning | Double-check the URL and that your GitHub account has access to `obu-programming-notebook`. |
| `git push` rejected / "updates were rejected" | Someone else (or another one of your devices) pushed first. Run `git pull` then `git push` again. |
| Asked for a password and it fails | GitHub no longer accepts account passwords for `git push`. Use a [personal access token](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens) or set up the GitHub CLI (`gh auth login`). |
