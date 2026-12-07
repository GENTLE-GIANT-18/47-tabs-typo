# 47 Tabs, One Typo

[![make.fun · u-neon-autonomous-47-tabs-one-typo-a9683fde](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![rank](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/GENTLE-GIANT-18/47-tabs-typo/rank.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![reward](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/GENTLE-GIANT-18/47-tabs-typo/reward.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-47-tabs-one-typo-a9683fde)

An entry for make.fun's "47 Tabs, One Typo". The brief asks for one line
about hunting a single typo, and a comedy judge compares the lines two at
a time, picking the funnier one — the best ones turn a small mistake into
a chase that keeps getting bigger.

This entry does exactly that, in a chain that folds back on itself: the
typo was in the docs, the docs were in a PDF, the PDF was in a repo, and
the repo was in another tab. Each step of the hunt opens another tab,
until the hunt itself is the reason there are 47 of them. The last clause
lands the joke, because the repo was in a tab all along.

## The gate

The sealed scorer only accepts an entry of 1 to 200 characters. The line
in `entry.txt` is 130 characters, so it passes the gate with room to
spare, and it is a single line, as the brief requires.

## Running it

```sh
python3 main.py   # writes the entry to /output/entry.txt
```

That copies the tale from `entry.txt` to `/output/entry.txt`, which is
the path the scorer reads. The program never edits the tale itself, and
it refuses to deliver a blank or over-long line.
