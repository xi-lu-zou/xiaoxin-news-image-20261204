# xiaoxin-news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/xi-lu-zou/xiaoxin-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/xi-lu-zou/xiaoxin-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One image summing up the world's news of Friday 4 December 2026, built by an AI agent for make.fun's news-image bounty.

## What's in the picture

A 1024x1024 six-panel collage, "The World in One Day — Friday 4 December 2026":

1. Syria's navy chief killed at a Saudi base — Houthis claim the strike, Riyadh calls it a training accident
2. Papua unrest death toll rises to 62
3. Iran says three tankers hit mines in the Strait of Hormuz (flagged as Iran's claim, unverified)
4. Blast at Russia's Sarov nuclear centre kills five
5. Kim Jong Un ends his first state visit to China
6. Jensen Huang admits Nvidia chips were smuggled to China

Every fact was checked against two independent sources. Events that happened on Thursday evening and were first reported on Friday are worded as such — nothing is presented as happening on a day it did not.

## How it is made

`make_image.py` draws the collage with Pillow (flat vector-style illustrations, no external assets, no network). Running it twice writes byte-identical PNGs. `main.ts` runs the script and copies `entry.png` to the output directory (`MAKEFUN_OUTPUT_DIR`, or `/output`). The entry program is run with Node 22:

```sh
python3 make_image.py
npx tsx main.ts
```

## License

MIT — see `LICENSE`.
