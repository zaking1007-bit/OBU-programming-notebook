#!/usr/bin/env bash
# Terminal Treasure Hunt — setup script (macOS / Linux)
# Run this once to generate the hunt folder structure in your home directory.
#
# Usage:
#   chmod +x setup_mac.sh
#   ./setup_mac.sh

set -e

HUNT_ROOT="$HOME/Desktop/treasure_hunt"

if [ -d "$HUNT_ROOT" ]; then
  echo "A treasure_hunt folder already exists at $HUNT_ROOT."
  read -p "Delete it and start fresh? (y/N) " confirm
  if [[ "$confirm" == "y" || "$confirm" == "Y" ]]; then
    rm -rf "$HUNT_ROOT"
  else
    echo "Aborting. Remove or rename the existing folder and re-run this script."
    exit 1
  fi
fi

mkdir -p "$HUNT_ROOT/compass_room/lookout_point/.stargazer"
mkdir -p "$HUNT_ROOT/compass_room/lookout_point/basecamp_archive"

# --- START_HERE.txt ---
cat > "$HUNT_ROOT/START_HERE.txt" << 'EOF'
Welcome, adventurer! 🏴‍☠️

Your terminal is now a treasure map. Somewhere inside this "treasure_hunt"
folder, seven pieces of a secret phrase are hidden. Find them all, in
order, and you'll unlock the final message.

Open your STUDENT_GUIDE.md and begin with Station 1.

Hint for Station 1: there is a folder near you called "compass_room".
EOF

# --- Station 1 clue ---
cat > "$HUNT_ROOT/compass_room/clue_1.txt" << 'EOF'
STATION 1 COMPLETE! 🎉

Word #1 of the secret phrase is:  THE

Next: look around this room (list the files/folders here) to find
where to go next. Somewhere close by is a place called "lookout_point".
EOF

# --- Station 2 clue ---
cat > "$HUNT_ROOT/compass_room/lookout_point/clue_2.txt" << 'EOF'
STATION 2 COMPLETE! 🎉

Word #2 of the secret phrase is:  SHELL

Next: this lookout has a secret compartment that doesn't show up with
a normal file listing. You'll need to reveal HIDDEN files to find it.
EOF

# --- Station 3 clue (hidden folder) ---
cat > "$HUNT_ROOT/compass_room/lookout_point/.stargazer/clue_3.txt" << 'EOF'
STATION 3 COMPLETE! You found the hidden stargazer room! 🌟

Word #3 of the secret phrase is:  IS

Next: right here in this room, build yourself a small camp.
1. Create a new folder called "workshop".
2. Inside "workshop", create a new empty file called "spark.txt".
3. Put the text  YOUR  inside spark.txt.
4. Display spark.txt's contents to confirm you got it right.

That's word #4!
EOF

# --- Station 5 source clue (to be copied by student) ---
cat > "$HUNT_ROOT/compass_room/lookout_point/.stargazer/clue_5_source.txt" << 'EOF'
Word #5 of the secret phrase is:  SUPERPOWER

Next: copy THIS file into your "workshop" folder and rename the copy
to "treasure_map.txt" while you copy it. Then display its contents
there to confirm.
EOF

# --- Station 7 search target (long log with a needle line) ---
python3 - "$HUNT_ROOT/compass_room/lookout_point/basecamp_archive/expedition_log.txt" << 'PYEOF' 2>/dev/null || true
import sys
path = sys.argv[1]
lines = [f"Log entry {i}: nothing interesting happened on day {i}." for i in range(1, 40)]
lines.insert(21, "Log entry 21b: TREASURE SIGHTING! The next word of the secret phrase is: NOW")
with open(path, "w") as f:
    f.write("\n".join(lines) + "\n")
PYEOF

# Fallback if python3 isn't available: build the log with plain bash
if [ ! -s "$HUNT_ROOT/compass_room/lookout_point/basecamp_archive/expedition_log.txt" ]; then
  LOG="$HUNT_ROOT/compass_room/lookout_point/basecamp_archive/expedition_log.txt"
  : > "$LOG"
  for i in $(seq 1 20); do
    echo "Log entry $i: nothing interesting happened on day $i." >> "$LOG"
  done
  echo "Log entry 21b: TREASURE SIGHTING! The next word of the secret phrase is: NOW" >> "$LOG"
  for i in $(seq 22 39); do
    echo "Log entry $i: nothing interesting happened on day $i." >> "$LOG"
  done
fi

# --- Station 8 decoy + final message ---
cat > "$HUNT_ROOT/compass_room/lookout_point/basecamp_archive/decoy_map.txt" << 'EOF'
This is a fake, worthless map. It's just debris blocking your way.
Delete this file to clear the path to the final message.
EOF

cat > "$HUNT_ROOT/compass_room/lookout_point/basecamp_archive/final_message.txt" << 'EOF'
🎉 CONGRATULATIONS, ADVENTURER! 🎉

You found all 7 words. Put them in order and you should have:

  "THE SHELL IS YOUR SUPERPOWER NOW"

Word #7 (the exclamation point on your journey) is:  GO!

Full phrase: "THE SHELL IS YOUR SUPERPOWER NOW GO!"

Now head to GITHUB_CHECKIN.md to submit your proof of completion.
EOF

echo "✅ Treasure hunt created at: $HUNT_ROOT"
echo "Students should open a terminal and 'cd' into that folder to begin."
