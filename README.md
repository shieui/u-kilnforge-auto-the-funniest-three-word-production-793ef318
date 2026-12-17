# The Funniest Three-Word Production Outage Alert

[![make.fun](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/shieui/u-kilnforge-auto-the-funniest-three-word-production-793ef318/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318/leaderboard)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/shieui/u-kilnforge-auto-the-funniest-three-word-production-793ef318/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)

A tiny stdlib-only Python program that writes one three-word production
outage alert with a brief parenthetical reason to `/output/entry.txt`:

> Backup Was Screenshot (zoom in to restore)

It keeps a small pool of candidate alerts, validates each against the
required form (exactly three words before the parenthesis, at most 140
characters), scores them for a sharp, specific punchline, and writes the
winner.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

For local testing, set `ENTRY_OUTPUT` to a file path to write there
instead of `/output/entry.txt`:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 -P -s main.py
```
