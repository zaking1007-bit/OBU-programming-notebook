# 🏴‍☠️ Student Guide — Terminal Treasure Hunt

**Goal:** Use shell commands to navigate a real folder structure on your own
computer, uncover 7 hidden words, and assemble a secret phrase. Then check
your work into GitHub as proof of completion.

**Before you start:** keep [CHEAT_SHEET.md](CHEAT_SHEET.md) open in another
window. Every command you need is listed there.

Write your progress in this table as you go — you'll need it for GitHub check-in later.

| Station | Command skill | Word found |
|---|---|---|
| 1 | Where am I? | The |
| 2 | Look around | Shell |
| 3 | Reveal hidden files | Is |
| 4 | Create folders & files | Your |
| 5 | Copy a file | Superpower |
| 6 | Move a file | Now |
| 7 | Search inside a file | GO!|
| 8 | Delete a file | |

---

## Getting started

### Step 0: Get the treasure hunt folder onto your Desktop

Your instructor will give you a `treasure_hunt` folder (for example, as a
download link, a shared drive, a USB stick, or a class repository). Copy
that whole folder onto your **Desktop** before you begin — you'll need to
know how to find it either way, so pick whichever method your instructor
shows you:

- **Using your file manager (Finder / File Explorer):** drag and drop the
  `treasure_hunt` folder from wherever you received it onto your Desktop.
- **Using the shell**, if you already know the source location, you can
  copy the whole folder in one command:
  ```
  cp -r /path/to/treasure_hunt ~/Desktop/         (Mac)
  Copy-Item -Recurse C:\path\to\treasure_hunt $env:USERPROFILE\Desktop\   (Windows PowerShell)
  ```

Once it's on your Desktop, open a terminal to begin:

1. Open a terminal:
   - **Mac:** press `⌘ + Space`, type `Terminal`, press Enter.
   - **Windows:** click Start, type `PowerShell`, press Enter.
2. Navigate to your Desktop, then into the `treasure_hunt` folder:
   ```
   cd Desktop/treasure_hunt      (Mac)
   cd Desktop\treasure_hunt      (Windows)
   ```
3. Display the contents of `START_HERE.txt`:
   ```
   cat START_HERE.txt     (Mac)
   type START_HERE.txt    (Windows)
   ```

---

## Station 1 — "Where am I?" (`pwd` / `cd`)

Confirm your current location, then move into `compass_room`.

```
pwd                (Mac — shows your current folder)
cd                 (Windows — with no arguments, shows your current folder)

cd compass_room
```

Read the clue:
```
cat clue_1.txt      (Mac)
type clue_1.txt     (Windows)
```
📝 Write down **word #1** in your table above.

---

## Station 2 — "Look around" (`ls` / `dir`)

List everything in your current folder to see what's here.

```
ls           (Mac)
dir          (Windows)
```

You should see a folder called `lookout_point`. Move into it and read the clue.

```
cd lookout_point
cat clue_2.txt      (Mac)
type clue_2.txt     (Windows)
```
📝 Write down **word #2**.

---

## Station 3 — "Reveal hidden files" (`ls -a` / `dir /a`)

Run a normal `ls`/`dir` here — notice the clue mentions a secret compartment,
but you don't see it! Some files and folders are **hidden** (their name
starts with a `.` on Mac, or they have a "hidden" attribute on Windows).
Reveal them:

```
ls -a               (Mac)
dir /a               (Windows)
```

You should now see a folder called `.stargazer` (Mac) or `.stargazer`
(Windows). Move into it and read the clue.

```
cd .stargazer
cat clue_3.txt      (Mac)
type clue_3.txt     (Windows)
```
📝 Write down **word #3**.

---

## Station 4 — "Build your own camp" (`mkdir`, `touch`/`echo`, `cat`/`type`)

The clue asked you to build a small camp right here. Do exactly this:

1. Create a new folder called `workshop`:
   ```
   mkdir workshop
   ```
2. Move into it:
   ```
   cd workshop
   ```
3. Create a new empty file called `spark.txt`:
   ```
   touch spark.txt                  (Mac)
   New-Item spark.txt                (Windows PowerShell)
   ```
4. Put the text `YOUR` inside it:
   ```
   echo "YOUR" > spark.txt          (Mac)
   "YOUR" | Set-Content spark.txt    (Windows PowerShell)
   ```
5. Display it to confirm:
   ```
   cat spark.txt       (Mac)
   type spark.txt      (Windows)
   ```
📝 Write down **word #4** (it should say `YOUR`).

---

## Station 5 — "Copy the map" (`cp` / `copy`)

Go back up one level to `.stargazer` (`cd ..`). There's a file there called
`clue_5_source.txt`. Copy it into your `workshop` folder, and rename the copy
to `treasure_map.txt` in the same step.

```
cd ..
cp clue_5_source.txt workshop/treasure_map.txt        (Mac)
copy clue_5_source.txt workshop\treasure_map.txt      (Windows)
```

Move into `workshop` and read your new file:
```
cd workshop
cat treasure_map.txt      (Mac)
type treasure_map.txt     (Windows)
```
📝 Write down **word #5**.

---

## Station 6 — "Move the treasure" (`mv` / `move`)

The archive is waiting two levels up, in a sibling folder called
`basecamp_archive`. Move `treasure_map.txt` there.

```
mv treasure_map.txt ../../basecamp_archive/        (Mac)
move treasure_map.txt ..\..\basecamp_archive\      (Windows)
```

Move into the archive folder and confirm the file arrived:
```
cd ../../basecamp_archive     (Mac)
cd ..\..\basecamp_archive     (Windows)
ls          (Mac)
dir         (Windows)
```

---

## Station 7 — "Search the log" (`grep` / `findstr`)

There's a long file here called `expedition_log.txt` — too long to read line
by line! Search inside it for the word `TREASURE` to find the important line.

```
grep "TREASURE" expedition_log.txt         (Mac)
findstr "TREASURE" expedition_log.txt      (Windows)
```
📝 Write down **word #6** from the line that matched.

---

## Station 8 — "Clear the debris" (`rm` / `del`)

List the archive folder's contents. You'll see a useless file called
`decoy_map.txt` blocking your path to the final message. Delete it.

> ⚠️ **Careful:** unlike deleting files in a normal file manager, there is
> **no Recycle Bin / Trash** for files deleted from the shell with `rm` or
> `del`. Always double check the filename before you press Enter!

```
rm decoy_map.txt      (Mac)
del decoy_map.txt     (Windows)
```

Now display the final message:
```
cat final_message.txt      (Mac)
type final_message.txt     (Windows)
```
📝 Write down **word #7**.

---

## 🎉 Assemble the secret phrase

Put your 7 words in order in the table above. You should get:

> **"THE SHELL IS YOUR SUPERPOWER NOW GO!"**

If your phrase doesn't match, retrace your steps — `pwd`/`cd` (no args) will
always tell you where you went wrong.

---

## Final step: check your work into GitHub

Now that you've completed the hunt, open [GITHUB_CHECKIN.md](GITHUB_CHECKIN.md)
and follow the steps to submit your completed table and secret phrase as
proof of completion.
