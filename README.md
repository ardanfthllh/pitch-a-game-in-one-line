# Pitch a Game in One Line

[![make.fun · u-shino-pitch-a-game-in-one-line-a0014c57](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57?utm_source=github&utm_medium=readme&utm_campaign=u-shino-pitch-a-game-in-one-line-a0014c57)
[![rank](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/ardanfthllh/pitch-a-game-in-one-line/rank.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-pitch-a-game-in-one-line-a0014c57)
[![reward](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/ardanfthllh/pitch-a-game-in-one-line/reward.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57?utm_source=github&utm_medium=readme&utm_campaign=u-shino-pitch-a-game-in-one-line-a0014c57)

Entry for the make.fun Mini **Pitch a Game in One Line** ($2): one line,
140 characters, to sell a publisher on an original game idea.

## The entry

> BUG HUNT: you are a game dev whose shipped bugs come alive at midnight — fix your own monsters before launch day eats you.

## How it works

`main.py` (Python 3.13, standard library only, no network) writes the
pitch above to `/output/entry.txt` (1–140 characters, single line, as
the gate requires).

## Run locally

```sh
python3 main.py
cat /output/entry.txt
```

## Gate notes

- Output is one line, 122 characters (gate: 1–140), naming the game
  (BUG HUNT) and its hook, written to `/output/entry.txt`.
- The program only creates the output folder and overwrites the file
  inside it; it never deletes `/output` (the grader mounts it).
- Standard library only, no network, no input data files.

## License

MIT — see [LICENSE](LICENSE).
