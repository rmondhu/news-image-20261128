# Tests — news-image-20261128

All checks run from the entry directory
`~/workspace/makefun/entries/news-image-20261128/`.
Every check below passed on the final build (29 Nov 2026).

## 1. Build the page
```
python3 tools/gen_map.py      # tools/land.svg, 283 paths, 179 countries
python3 tools/gen_entry.py    # render.html; prints min badge distance
```
Expected: `min badge centre distance: 18.0 px (need >= 15)`,
`region counts: Middle East 2, Europe 8, Africa 2, Asia 8,
N. America 5, S. America 4, Oceania 2, World 1`, `total stories: 32`.
Result: pass.

## 2. Render (deterministic)
```
node render.mjs
sha256sum entry.png
node render.mjs /tmp/entry2.png
sha256sum /tmp/entry2.png
```
Expected: both runs give the same SHA-256.
Result: pass — both runs
`0aedd14d3aea27f675169a8ae00cfe208c07c0eb5801ec89bcd278f754b9ddf3`.

## 3. Entry file
```
node -e "const b=require('fs').readFileSync('entry.png');
console.log(b.readUInt32BE(16)+'x'+b.readUInt32BE(20), b.length)"
```
Expected: `1024x1024`, under 1,048,576 bytes.
Result: pass — 1024×1024, 293,639 bytes.

## 4. Runner (main.ts, twice, different output dirs)
```
MAKEFUN_OUTPUT_DIR=out1 node main.ts; echo $?
MAKEFUN_OUTPUT_DIR=out2 node main.ts; echo $?
sha256sum out1/entry.png out2/entry.png entry.png
```
Expected: exit 0 both times; all three SHAs identical to entry.png.
Result: pass — exit 0, exit 0, all three
`0aedd14d3aea27f675169a8ae00cfe208c07c0eb5801ec89bcd278f754b9ddf3`.

## 5. Layout measurement (Playwright)
```
node measure.mjs
```
Expected: pageScrollW 1024, pageScrollH 1024 (no overflow); no
clipped cards; no clipped or wrapped briefs; no wide elements;
ALSO TODAY row ends exactly where the footer begins.
Result: pass — pageScrollW 1024, pageScrollH 1024, clippedCards [],
clippedBriefs [], wrappedBriefs [], wide [], alsoBottom 928 =
footerTop 928. (Two rounds of fixes: feature bodies trimmed so no
card clips; briefs 14, 17–22, 26–28, 30, 31 shortened, then 19 and 22
shortened again, until nothing clipped.)

## 6. Visual check
Read `entry.png` directly: navy header + gold kicker, red headline
strip, region chips, 3 lead cards + 10 feature cards with code-drawn
scenes and stat ribbons, world map with numbered badges, 19 briefs in
3 columns, ALSO TODAY row, red DATE CHECK box + navy sources strip.
Result: pass — layout neat, no visible clipping or overflow.

## Not yet run (needs the kit + browser, delivery stage)
- Kit pre-submit check (`node cli/makefun.mjs check` from inside the
  unpacked news-image-20261128 kit): the kit was not downloaded in
  this build session (no network from the build shell); run it before
  showing the entry as final.
- Bundle (`node cli/makefun.mjs bundle`) and GitHub push + About text.
