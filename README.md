# Friday 4 December 2026 — The World in One Page

[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/lively-lynx-26/news-image-20261204-v1/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/lively-lynx-26/news-image-20261204-v1/reward.svg)](https://make.fun/bounty/news-image-20261204)

A one-page newspaper front page that sums up Friday 4 December 2026 in a
single image, entered in the [make.fun news-image-20261204 bounty](https://make.fun/bounty/news-image-20261204).

## What is on the page

Forty-five stories from the day, across nine regions and six continents,
each dated Friday 4 December 2026 and sourced from the wire services that
reported it. The masthead names the day in giant serif type; under it sit a
"Day in numbers" strip (the Nepal flood toll of 5,366, the US jobs miss of
−6,000, the record El Niño seas at +3.7 °C, the Rajya Sabha's 177–65 vote,
the five killed at Sarov, the 500 troops bound for Gaza), a colour-coded
region strip that adds up to the story total, and a UTC timeline of the day.

Three hero stories lead the page — Kyiv's mayor saying the capital will not
be broken by Russia's winter assault, the WMO's strongest El Niño on record,
and the shock US payrolls fall — each with a scene drawn for the story. Ten
numbered stories follow in a grid, then a numbered "Also on Friday" list of
thirty-two more, beside a world map whose pins match the story numbers. A
"Date Check" footer names the stale stories that were left out on purpose
(the Europa Clipper flyby, the Gaia DR4 map, the Buffett death, the Alaska
and Mexico quakes, and more), and every card carries a certainty tag:
OFFICIAL, CONFIRMED, REPORTED or CLAIM, with a legend explaining each one.

Every picture and the map are original work, drawn in code for this entry.
The scenes are illustrations, not photographs.

## How to run it

`main.py` is a small copy program written with the Python standard library
only. It takes no arguments and needs no network: it copies the bundled
`entry.png` into the output directory.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`MAKEFUN_OUTPUT_DIR` names where the image goes. When it is unset, or it
points somewhere that cannot be written to, the program falls back to an
`output` directory next to itself. After copying it checks the copy's
SHA-256 against the bundled file, so both grader runs write identical bytes.

## Layout at a glance

- Header bar: 45 stories, 9 regions, 6 continents, every one dated
  Friday 4 December 2026.
- Masthead, red sub-headline, six-number KPI strip, region strip, UTC
  timeline.
- Three heroes, a ten-story grid, a thirty-two-story list, a pin map.
- Date Check, certainty legend, and a full sources line in the footer.

## License

MIT — see `LICENSE`.
