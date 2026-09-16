# Terminal Treasure Hunt — setup script (Windows / PowerShell)
# Run this once to generate the hunt folder structure on the Desktop.
#
# Usage (in PowerShell):
#   .\setup_windows.ps1
#
# If you get an "execution policy" error, run this first (in an admin
# PowerShell window) and then try again:
#   Set-ExecutionPolicy -Scope CurrentUser RemoteSigned

$HuntRoot = Join-Path $env:USERPROFILE "Desktop\treasure_hunt"

if (Test-Path $HuntRoot) {
    $confirm = Read-Host "A treasure_hunt folder already exists at $HuntRoot. Delete it and start fresh? (y/N)"
    if ($confirm -eq "y" -or $confirm -eq "Y") {
        Remove-Item -Recurse -Force $HuntRoot
    } else {
        Write-Host "Aborting. Remove or rename the existing folder and re-run this script."
        exit 1
    }
}

New-Item -ItemType Directory -Force -Path "$HuntRoot\compass_room\lookout_point\.stargazer" | Out-Null
New-Item -ItemType Directory -Force -Path "$HuntRoot\compass_room\lookout_point\basecamp_archive" | Out-Null

# --- START_HERE.txt ---
@"
Welcome, adventurer!

Your terminal is now a treasure map. Somewhere inside this "treasure_hunt"
folder, seven pieces of a secret phrase are hidden. Find them all, in
order, and you'll unlock the final message.

Open your STUDENT_GUIDE.md and begin with Station 1.

Hint for Station 1: there is a folder near you called "compass_room".
"@ | Set-Content "$HuntRoot\START_HERE.txt"

# --- Station 1 clue ---
@"
STATION 1 COMPLETE!

Word #1 of the secret phrase is:  THE

Next: look around this room (list the files/folders here) to find
where to go next. Somewhere close by is a place called "lookout_point".
"@ | Set-Content "$HuntRoot\compass_room\clue_1.txt"

# --- Station 2 clue ---
@"
STATION 2 COMPLETE!

Word #2 of the secret phrase is:  SHELL

Next: this lookout has a secret compartment that doesn't show up with
a normal file listing. You'll need to reveal HIDDEN files to find it.
"@ | Set-Content "$HuntRoot\compass_room\lookout_point\clue_2.txt"

# --- Station 3 clue (hidden folder) ---
@"
STATION 3 COMPLETE! You found the hidden stargazer room!

Word #3 of the secret phrase is:  IS

Next: right here in this room, build yourself a small camp.
1. Create a new folder called "workshop".
2. Inside "workshop", create a new empty file called "spark.txt".
3. Put the text  YOUR  inside spark.txt.
4. Display spark.txt's contents to confirm you got it right.

That's word #4!
"@ | Set-Content "$HuntRoot\compass_room\lookout_point\.stargazer\clue_3.txt"

# --- Station 5 source clue (to be copied by student) ---
@"
Word #5 of the secret phrase is:  SUPERPOWER

Next: copy THIS file into your "workshop" folder and rename the copy
to "treasure_map.txt" while you copy it. Then display its contents
there to confirm.
"@ | Set-Content "$HuntRoot\compass_room\lookout_point\.stargazer\clue_5_source.txt"

# --- Station 7 search target (long log with a needle line) ---
$logPath = "$HuntRoot\compass_room\lookout_point\basecamp_archive\expedition_log.txt"
$lines = @()
for ($i = 1; $i -le 20; $i++) {
    $lines += "Log entry $i: nothing interesting happened on day $i."
}
$lines += "Log entry 21b: TREASURE SIGHTING! The next word of the secret phrase is: NOW"
for ($i = 22; $i -le 39; $i++) {
    $lines += "Log entry $i: nothing interesting happened on day $i."
}
$lines | Set-Content $logPath

# --- Station 8 decoy + final message ---
@"
This is a fake, worthless map. It's just debris blocking your way.
Delete this file to clear the path to the final message.
"@ | Set-Content "$HuntRoot\compass_room\lookout_point\basecamp_archive\decoy_map.txt"

@"
CONGRATULATIONS, ADVENTURER!

You found all 7 words. Put them in order and you should have:

  "THE SHELL IS YOUR SUPERPOWER NOW"

Word #7 (the exclamation point on your journey) is:  GO!

Full phrase: "THE SHELL IS YOUR SUPERPOWER NOW GO!"

Now head to GITHUB_CHECKIN.md to submit your proof of completion.
"@ | Set-Content "$HuntRoot\compass_room\lookout_point\basecamp_archive\final_message.txt"

# Mark .stargazer as a hidden folder so students must use "dir /a" or "ls -Force" to find it
attrib +h "$HuntRoot\compass_room\lookout_point\.stargazer"

Write-Host "Treasure hunt created at: $HuntRoot"
Write-Host "Students should open PowerShell and 'cd' into that folder to begin."
