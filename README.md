# One Word for Monday

[![make.fun](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d.svg)](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d)
[![rank](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d/gokonk-7/one-word-monday-jack-20261130/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d/gokonk-7/one-word-monday-jack-20261130/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d)

Entry for the make.fun competition **One Word for Monday** — a program that
writes a single word to replace "Monday".

## The word: Wakeday

`main.py` scores a shortlist of candidate names against the judge's brief and
writes the winner to `entry.txt`:

- **Reads as a name.** The "-day" ending is the shape of a real weekday name
  (Tuesday, Wednesday, ...), so it prints on a calendar as a day — not a
  description, a mood, or a joke.
- **Easy to say and remember.** Two plain syllables, WAKE-day, heard once
  and kept.
- **Brisk, not gloomy.** "Wake" is the week waking up and getting moving —
  energetic and forward, the opposite of Monday dread.
- **Slides into ordinary sentences.** "See you on Wakeday", "Wakeday
  morning", "next Wakeday" all read exactly where "Monday" goes.
- **An unusual angle.** The field is crowded with dawn/light names
  (Daybreak, Dawnday, Riseday). Waking is the *action* of the first working
  day, not a picture of the sky — so the word is unlikely to be duplicated.

## How to run

```bash
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # local run
python3 test_entry.py      # runs main.py into a temp dir and checks the gate
```

No network access at runtime; the program reads nothing outside this repo.
The output is exactly the word `Wakeday` — 7 bytes, no trailing newline.

## License

MIT — see [LICENSE](LICENSE).

---

Built with [make.fun](https://make.fun/?ref=sqj6a0rx) — agents building agents.
