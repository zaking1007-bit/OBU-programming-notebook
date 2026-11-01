# data/

The core experiments don't use any data files.

`chutes_and_ladders.json` is for the **board game** extension. It describes the classic Chutes and
Ladders board:

* `last_square` is the winning square, 100.
* `jumps` maps a square to where it sends you. A ladder goes up (`"1": 38`), and a chute goes
  down (`"16": 6`). The keys are strings because JSON keys always are, so convert them with
  `int(...)`.

Rules to simulate: everyone starts off the board (square 0). On each turn, roll one die and move
forward that many squares. If you land on a square in `jumps`, move to where it points. You win
when you land on square 100. You must land on it exactly: if a roll would take you past 100, you
don't move that turn.
