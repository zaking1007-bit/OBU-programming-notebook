# data/

* **`answers.txt`**: 719 common five-letter words, one per line. The secret word is picked from
  this list.
* **`allowed.txt`**: 12,130 words a player may guess, one per line. It includes every answer, the
  five-letter words from *Webster's New International Dictionary* (1934, now public domain), and
  the regular plurals of its four-letter words (such as "games" and "plays", which the old
  dictionary doesn't list). Some of the old dictionary's words are very unusual, which is fine for
  guesses. Offensive words were filtered out; if you find one that was missed, tell your
  instructor.
* **`stats.json`**: your statistics. It doesn't exist until you finish your first game; `save_stats`
  creates it. If it gets damaged (for example, edited by hand), the game says so and starts the
  statistics over; delete the file to clear the message.
