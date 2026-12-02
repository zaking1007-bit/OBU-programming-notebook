# OBU Programming Notebook

This repository is a collection of programming notes, class exercises, project
work, and practical references. Use the links below to jump to a topic; the
individual guides and project folders contain the detailed instructions and
examples.

## Topic Guide

### Programming Fundamentals

- [Python exercises and projects](python/)
  - [Arithmetic](python/arithmetic/README.md)
  - [Strings](python/strings/README.md)
  - [Collections](python/collections/README.md)
  - [List comprehensions](python/list-comprehension/README.md)
  - [Working with files](python/file-io/README.md)
  - [Joining data](python/join/README.md)
- [Shell and terminal commands](shell-commands/README.md)
- [Shell command cheat sheet](shell-commands/CHEAT_SHEET.md)

### Git and GitHub

- [Git tutorials and walkthroughs](GIT_TUTORIALS.md)
- [Git practice exercises](git-practice/)

### Web Development

- [Web development guide](web-development/GUIDE.md)
- [Routes and JSON guide](web-development/route-and-json-guide.md)
- [Basic FastAPI server](web-development/basic-fast-api-server/README.md)
- [Basic Node.js server](web-development/basic-nodejs-server/README.md)
- [Dynamic HTML tutorial](web-development/dynamic-html-tutorial/README.md)
- [JSON routes lab](web-development/json-routes-lab/README.md)
- [Two-server communication](web-development/simple-two-server-communication/README.md)

### Software Development

- [Software development overview](software-development/README.md)
- [Product spec](software-development/product-spec.md)
- [Product spec template](software-development/product-spec-template.md)
- [Product vision and personas](software-development/product-vision-personas.md)
- [User stories](software-development/user-stories.md)

### AI for Software Development

- [AI for software development overview](ai-for-software-development/README.md)
- [Build brief template](ai-for-software-development/build-brief-template.md)

## Basic Git Commands

Run these commands in a terminal from inside your local repository:

| Command | What it does |
|---|---|
| `git status` | Shows changed files and the current branch. |
| `git pull` | Gets and integrates the latest changes from GitHub. |
| `git add <file>` | Stages a file to be included in the next commit. |
| `git diff --staged` | Reviews the changes you staged. |
| `git commit -m "Describe your change"` | Saves the staged changes in your local repository. |
| `git push` | Uploads your commits to GitHub. |

A common update-and-submit workflow:

```bash
git pull
git status
git add <file>
git diff --staged
git commit -m "Describe your change"
git push
```

Replace `<file>` with the path of the file you changed. For the full walkthrough,
branching, and help with first-time setup, see the
[Git tutorials](GIT_TUTORIALS.md).

## Merging Branches with Git

Merging brings the changes from one branch into another. First, make sure your
work is committed, then switch to the branch that should receive the changes
(often `main`) and update it. Merge in the branch containing your work:

```bash
git status
git switch main
git pull
git merge feature-branch
git push
```

Replace `feature-branch` with the name of the branch you want to merge. The
merge command combines that branch's changes into the branch you are currently
on. If Git reports a merge conflict, open the listed files, resolve the marked
sections, then stage and commit the resolution:

```bash
git add <resolved-file>
git commit
```

After the merge succeeds, `git push` uploads the updated current branch. On
GitHub, you can also merge branches by opening a pull request and selecting
**Merge pull request** after review.

## Setup

- [Streamlit setup](streamlit-setup.md)
- For Python project-specific setup and dependencies, check that project's
  README or setup files.
