# The Day in UTC — Friday 27 November 2026

[![Competition](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/donghua9711-oss/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/donghua9711-oss/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

One page that sums up the world's news of **Friday 27 November 2026**:
three lead stories, a dot-matrix world map pinned where the day happened,
eight more stories and nineteen one-line briefs — every item first reported
that day, each with its region, drawn as a newspaper front page.

## How it is made

- `compose.py` — the page composer (Python + Pillow): layout, wrapped
  headlines, the polygon dot-matrix world map and the story pins.
- `entry.png` — the composed page, 1024 × 1024, committed to the repo.
- `main.ts` — the entry program: verifies the image against the
  competition caps (whole PNG, ≤ 1 MiB, ≤ 1024 × 1024) and copies it to
  the output directory.

Run it with:

```sh
python3 compose.py        # rebuilds entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Sources for the day's stories: Reuters, Xinhua, AP, NASA, ESA and the
day's sports wires, all reporting on 27 November 2026.
