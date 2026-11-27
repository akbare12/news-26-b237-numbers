# THE WORLD IN ONE DAY — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b237-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b237-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One front page that sums up Thursday 26 November 2026: the 100th Macy's
Thanksgiving Parade postponed by weather for the first time, the IRGC
claim of two tankers hit by mines in the Strait of Hormuz, and the global
market rebound after Trump's tariff salvo — plus 35 more stories from
every region, a dotted world map with numbered pins, and a DATE CHECK box
that keeps 22–25 November news out of 26 November.

## The page

- **Giant serif date title** — "Thursday / 26 November 2026", the largest
  text on the page, with the date in red.
- **Strip of 6 big numbers** — 60 MPH · 2M barrels · $93.8 Brent · 14
  partners · 20% China · STOXX +1.6%.
- **Region bar + counts** — North America 10 · Europe 11 · Middle East 8 ·
  Asia-Pacific 7 · Africa 1 · Latin America 1 (38 stories).
- **THE DAY IN UTC** — five timestamps from the Kyiv mall strike to the
  Spain election explainer.
- **Hero trio, three equal columns** — Macy's parade, Hormuz tankers,
  tariff rebound; art on top, headline, deck, WHY IT MATTERS, and a
  literal C / R / CL badge on every story.
- **12 cards with art** — Gaza, Kyiv, Bogor (13 dead, 13 missing),
  Netanyahu, Kim Jong Un, SpaceX Starmind, UK migration, Russia's record
  military budget, Bangkok oil depot, Germany synagogue plot, Norse
  Atlantic, Poundland — each with its source line.
- **ALSO** — 23 more stories, each with its own C / R / CL badge.
- **Map** — dotted tan continents (not a schematic), numbered pins on the
  right cities: New York, Khasab, Washington, Gaza, Kyiv, Bogor, London,
  Bangkok, Cologne.
- **DATE CHECK (red border)** — COP31 failure 22 Nov · Shenzhou-24 25 Nov ·
  Cairo tanker, 31 dead, 25 Nov · Huawei verdict 24 Nov · Belgium strike
  23 Nov. None of these is presented as 26 November news.
- **HOW SURE legend** — C = confirmed (2+ outlets), R = reported
  (1 outlet), CL = claim, unverified.

## Files

- `gen.py` — renders the front page with Pillow at build time
  (1024x1024, under 1 MiB). Run `python3 gen.py` to rebuild `entry.png`.
- `main.py` — the entry program. Standard library only: it copies the
  pre-rendered `entry.png` into `MAKEFUN_OUTPUT_DIR` with
  `shutil.copyfile`, so the output stays world-readable (mode 0644).
- `entry.png` — the rendered front page (1024x1024, under 1 MiB).
- `LICENSE` — MIT, authored by the entry wallet.

## Verify

```sh
python3 gen.py            # rebuilds entry.png, prints sha256 + size
python3 main.py           # copies entry.png into ./out/
```

## Sources

Reuters, AP, AFP, BBC, CNN, UKMTO, ONS, FCC, KCNA, Kyiv Independent,
Al Jazeera, NPR, Civitas Times, World Now.
