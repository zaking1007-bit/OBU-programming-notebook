# 🗺️ Command Cheat Sheet — Windows vs. Mac

Keep this open in another window while you work through the treasure hunt.

> **Terminology:** "Terminal" (Mac) and "Command Prompt / PowerShell" (Windows)
> are both examples of a **shell** — a text-based way to talk to your computer
> instead of clicking icons.

## Opening a shell

| | Windows | Mac |
|---|---|---|
| App name | PowerShell (recommended) or Command Prompt | Terminal |
| How to open | Start Menu → type `PowerShell` → Enter | Spotlight (⌘+Space) → type `Terminal` → Enter |

## Core commands

| Task | Windows (PowerShell) | Windows (CMD) | Mac / Linux |
|---|---|---|---|
| Show current folder | `pwd` | `cd` | `pwd` |
| Change folder | `cd foldername` | `cd foldername` | `cd foldername` |
| Go up one folder | `cd ..` | `cd ..` | `cd ..` |
| Go to home folder | `cd ~` | `cd %USERPROFILE%` | `cd ~` |
| List files | `ls` or `dir` | `dir` | `ls` |
| List **all** files (incl. hidden) | `ls -Force` | `dir /a` | `ls -a` |
| List in long/detail format | `ls -l` | `dir` | `ls -l` |
| Make a new folder | `mkdir foldername` | `mkdir foldername` | `mkdir foldername` |
| Make a new empty file | `New-Item filename.txt` | `type nul > filename.txt` | `touch filename.txt` |
| Write text into a file | `"hello" > file.txt` | `echo hello > file.txt` | `echo "hello" > file.txt` |
| Show file contents | `cat filename.txt` | `type filename.txt` | `cat filename.txt` |
| Copy a file | `cp source dest` or `copy` | `copy source dest` | `cp source dest` |
| Move / rename a file | `mv source dest` | `move source dest` | `mv source dest` |
| Delete a file | `rm filename` or `del` | `del filename` | `rm filename` |
| Delete a folder (and contents) | `rm -r foldername` | `rmdir /s foldername` | `rm -r foldername` |
| Search inside a file for text | `Select-String "text" file.txt` | `findstr "text" file.txt` | `grep "text" file.txt` |
| Clear the screen | `cls` or `clear` | `cls` | `clear` |
| See command history | `history` | `doskey /history` | `history` |
| Print working text | `echo "text"` | `echo text` | `echo "text"` |

## Tips

- Press **Tab** while typing a file/folder name — the shell will try to
  autocomplete it for you. This saves time and avoids typos.
- Press the **Up arrow** to bring back your last command.
- Folder names with spaces need quotes: `cd "My Folder"`.
- On Mac/Linux, `.` means "this folder" and `..` means "the parent folder."
- If you get stuck, `pwd` (or `cd` with no arguments on Windows) always tells
  you *where you are* — that's the #1 debugging command.
- Windows PowerShell understands most Mac/Linux-style commands (`ls`, `cp`,
  `mv`, `rm`, `cat`) because they're built-in aliases — that's why this
  activity works the same on both platforms.
