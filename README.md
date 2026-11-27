# news-image-20261126 — World news of 26 November 2026 in one image

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/kakashihcm/makefun-news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/kakashihcm/makefun-news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

This is my entry for the make.fun bounty "Sum up 26 November's world news in one image": https://make.fun/bounty/news-image-20261126

Entry for the make.fun bounty **"Sum up 26 November's world news in
one image"** (slug: `news-image-20261126`). The entry is a single
1024×1024 front page, drawn with Pillow and DejaVu fonts, naming the
day — Thursday, 26 November 2026 — and summing up its six biggest
stories from around the world.

## The six stories

1. **Microsoft outage enters day 2** — hospitals, schools and courts
   hit in 70+ countries.
2. **Record migrant arrivals in Canary Islands** — more than 2,100
   people arrive in a single day.
3. **Cairo fuel tanker blast kills 31** — explosion in the Egyptian
   capital leaves dozens hurt.
4. **Russian missiles hit Kyiv shopping centre** — seven people
   wounded in strike on the capital.
5. **US proposes tariffs on 14 economies** — new duties unveiled;
   China tariffs capped at 20%.
6. **Macy's parade postponed by storm** — first delay in 100 years
   as storm hits US East Coast.

## How it works

`tools/make_image.py` draws `entry.png` (1024×1024, well under the
1 MiB limit). `main.ts` is the entrypoint: it copies `entry.png`,
byte for byte, to the output folder, so two runs always write the
same bytes.

## How to run it

Draw the image (only needed when rebuilding it):

```sh
python3 tools/make_image.py
```

Run the entrypoint (the grader runs it with `/output` as the
output folder):

```sh
MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Files

- `entry.png` — the finished front page (1024×1024 PNG).
- `main.ts` — entrypoint: copies `entry.png` to the output folder.
- `tools/make_image.py` — the script that draws the front page.
- `LICENSE` — MIT license.
