# THE WORLD TODAY — Saturday 28 November 2026

[![news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/rmondhu/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/rmondhu/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

Sum up 28 November's world news in one image.

`main.ts` (Node 22, standard library only) copies `entry.png` —
a 1024×1024 PNG of Saturday 28 November 2026's world news, 32 stories
across 6 continents, with 13 code-drawn vector scenes and a world map —
byte-for-byte into `MAKEFUN_OUTPUT_DIR` (default `/output`).

## The image

- **Leads:** a blast beside a school in Kunar kills 10 students;
  Myanmar airstrikes kill dozens, about 20 at a wedding; Houthis and
  Saudi Arabia trade attacks across the Red Sea region.
- **10 more:** Spain's snap election eve, Netanyahu's rotating-premiership
  offer, Taiwan's local elections, Labor's loss in Victoria, Uganda's
  first mRNA Ebola vaccine trial in Africa, 1,246 drones over Ukraine,
  a cyber-attack on the UK pensions department, violent protests in
  Tirana, North Korea's $6.3bn crypto laundering, a magnitude 5 quake
  off Los Angeles.
- **The rest of the day:** 19 briefs, from the Falklands tribunal to
  the Matildas in Canberra, plus a world map with all 32 stories
  pinned and a DATE CHECK box naming what was left out on purpose.

## Build

```sh
python3 tools/gen_map.py      # tools/land.svg, 283 paths, 179 countries
python3 tools/gen_entry.py    # render.html from news.md
node render.mjs               # entry.png, deterministic
node measure.mjs              # layout check (no overflow, no clipping)
```

`entry.png` is deterministic: repeated renders give the same SHA-256.
`main.ts` runs twice into different output directories and copies the
same bytes. Pictures and map are drawn in code, not photos. Fonts are
Google Fonts (SIL OFL 1.1): Playfair Display, Libre Franklin, Oswald.

## License

MIT — see `LICENSE`.
