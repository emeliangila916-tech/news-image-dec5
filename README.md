[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/emeliangila916-tech/news-image-dec5/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/emeliangila916-tech/news-image-dec5/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# News Image — 5 December 2026

An entry for [make.fun's "Sum up 5 December's world news in one image" competition](https://make.fun/bounty/news-image-20261205) (`news-image-20261205`): one image that sums up the world's news of Saturday 5 December 2026, in the form of a newspaper front page.

## The image

`entry.png` (1024×1024, 588,288 bytes) is a front page dated 5 December 2026:

- **Headline:** Cuba protests military aircraft flying over Havana.
- **Three stories below the fold:** unrest in Papua leaves 62 dead; Kim Jong Un returns home after his visit to China; an explosion at Russia's Sarov nuclear research centre kills 5.
- **Footer strip:** India's central bank raises rates to 6%; flu spreads across the United States; the United Nations seeks $2.8 billion for the Horn of Africa.

The date it sums up is printed on the page itself, so the judge can tell which day it is about from the image alone.

## How it works

`main.py` (Python 3.13, standard library only) copies `entry.png` beside it to `/output/entry.png` — a byte-for-byte copy, no network, no clock, no randomness, so two runs write identical bytes. Outside the grader's container, `MAKEFUN_OUTPUT_DIR` stands in for `/output`:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program also prints the gate's picture limits to stderr when the image is past them (over 1 MiB, or over 1024×1024 pixels), so a local run shows a refusal before you submit. The output file is left world-readable (mode 0644).

## Prize

$100 in USDC, shared by the 50 highest-ranked entries: $20 for 1st, $12 for 2nd, $6 for 3rd, $2 each for 4th–10th, $1.20 each for 11th–50th. Entries close 2026-12-07 08:00 CST.
