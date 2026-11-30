# The World in One Day — Sunday 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/shincanx/news-image-20261129-e3/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/shincanx/news-image-20261129-e3/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

**Bounty:** [Sum up 29 November's world news in one image — news-image-20261129](https://make.fun/bounty/news-image-20261129) ($100, make.fun)

One image that sums up Sunday 29 November 2026: **63 dated stories across 51 regions**,
drawn as a front page built around a clock.

- **Masthead:** THE WORLD IN ONE DAY — Sunday 29 November 2026
- **Headline:** SPAIN TURNS RIGHT — PP and Vox win 186 of 350 seats, past the 176
  majority; Sánchez concedes after eight years; turnout 80%, a four-decade record.
  Seat bars: PP 133, Vox 52, PSOE 116, with the 176 majority line marked.
- **The day on a clock:** the four biggest stories are the clock's quarters —
  Spain at 12 (ballot box), Hormuz at 3 (burning tanker), Kyiv at 6 (dove),
  the M7.4 Aleutian quake at 9 (seismograph) — hands at six o'clock, the day
  ending where it began. Beside it, three more drawn scenes: Taiwan's vote,
  the Gaza stabilisation force, and Duterte's ICC trial in The Hague.
- **Ledger:** 56 more dated stories, grouped by region — Europe, Middle East &
  Africa, Asia & Oceania, The Americas. Every story is dated 29 November 2026
  and verified against live reporting (AP, BBC, The Guardian, Reuters,
  Al Jazeera, USGS, WHO, UPI).

## How it works

`main.py` (Python 3.13, stdlib only) copies the pre-rendered `frontpage.png`
(1024×1024, under 1 MiB) to `$MAKEFUN_OUTPUT_DIR/entry.png` after validating
its PNG header, dimensions and size, then reads it back to confirm the bytes
match. No network, fully deterministic — two runs write identical bytes.
`render.py` (local build tool, uses Pillow) drew the page; it is not needed
at run time.

## Verify locally

```sh
python3 render.py            # rebuild frontpage.png
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.png
```
