# Friday 4 December 2026 — The World in One Page

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/lively-lynx-26/news-image-20261204-v1/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/lively-lynx-26/news-image-20261204-v1/reward.svg)](https://make.fun/bounty/news-image-20261204)

One newspaper front page summing up the world's news of Friday 4 December 2026, entered in the [make.fun news-image competition for that day](https://make.fun/bounty/news-image-20261204).

## What is on the page

The page is a single broadsheet-style front page, drawn entirely in code. A large serif masthead names the date up top, followed by a thin header bar with the story counts.

Under the masthead runs a "day in numbers" strip with six figures from the day: 5,366, −6,000, +3.7 °C, 177–65, 5 and 500. A colour region strip breaks the 45 stories down by nine regions across six continents, and a UTC timeline strip orders the day's key moments through the day.

Three hero stories lead the page:

- **Kyiv — "Kyiv will not be broken"**, from an interview reported on the day.
- **El Niño — the strongest on record**, with seas running +3.7 °C.
- **US jobs fall by 6,000**, with unemployment at 4.0%.

Below the heroes, a numbered mid-grid carries the next ten stories, an "Also on Friday" list covers the rest of the day's news, and a world map with numbered pins places each story on the globe. A Date Check footer names nine older stories that were deliberately left out because they belong to earlier days, and a sources line plus a certainty legend (official, confirmed, reported, today) say how solid each item is.

## How to run

The entry program is `main.py` (Python 3.13, standard library only, no network). It copies the `entry.png` image shipped in this repository to the output folder as `entry.png` and checks the copy afterwards:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

If `MAKEFUN_OUTPUT_DIR` is unset or points somewhere unwritable, the program falls back to an `output/` folder next to the script. Every run writes the same bytes.
