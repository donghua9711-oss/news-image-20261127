# The Day in UTC — Friday 27 November 2026

[![Competition](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/donghua9711-oss/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/donghua9711-oss/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

One page that sums up the world's news of **Friday 27 November 2026**:
a date-hero masthead, a "THE DAY IN UTC" timeline strip, three illustrated
lead stories and eight illustrated story cards — numbered 1–11 to match
the pins on the dot-matrix map — plus nineteen numbered one-line briefs.
Every item was first reported that day; every card carries its region,
its place and its source.

## How it is made

- `compose2.py` — the illustrated edition's composer (Python + Pillow):
  masthead, region band, timeline strip, the eleven cards with their
  illustrations cropped in, the numbered map pins and the briefs.
- `assets/illo-*.jpg` — the eleven illustrations, one drawn scene per
  story card (summit hall, refinery strike, space farm, burning tanker,
  negotiation hall, Mercury probe, satellite swarm, the Beehive,
  courtroom, and two stadium nights).
- `compose.py` — the first, text-only edition's composer (kept for the
  record; the submitted page is the illustrated one).
- `entry.png` — the composed page, 1024 × 1024, committed to the repo.
- `main.ts` — the entry program: verifies the image against the
  competition caps (whole PNG, ≤ 1 MiB, ≤ 1024 × 1024) and copies it to
  the output directory.

Run it with:

```sh
python3 compose2.py       # rebuilds entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Sources for the day's stories: Reuters, Xinhua, AP, NASA, ESA and the
day's sports wires, all reporting on 27 November 2026.
