# Design system — THE WORLD TODAY, 28 November 2026

Same winner system as the 27 November edition: same tokens, same
8px rhythm, same layout. Only the content and the 13 scenes are new.

## Palette
| Token | Value | Used for |
|---|---|---|
| `--navy` | #14264d | header band, footer strip, World & Space |
| `--gold` | #d8b45a | header kicker, masthead underline |
| `--accent` | #a31621 | red headline strip, DATE CHECK box, REPORTED pill |
| `--paper` | #f7f1de | page background |
| `--ink` / `--body` | #141414 / #262626 | headlines / body text |
| `--muted` | #5c5540 | map labels, sources |
| `--card` | #fffdf4 | card background |
| `--frame` | #d8cfb0 | card borders, map panel border |
| `--land` | #c9bd93 | map land |
| `--mapbg` | #ece5cb | map sea |

**Region colours (chips, stat ribbons, map dots/badges):**
| Region | Colour | Stories |
|---|---|---|
| Middle East | #c96a1e orange | 2 |
| Europe | #1f5fa8 blue | 8 |
| Africa | #c0392b red | 2 |
| Asia | #1e8a4c green | 8 |
| N. America | #6a4fa3 purple | 5 |
| S. America | #b03a7d magenta | 4 |
| Oceania | #0e7d8c teal | 2 |
| World | #14264d navy | 1 |

## Typography — three fonts, three jobs
| Font | Job | Sizes |
|---|---|---|
| Playfair Display 900 | masthead (42px), lead headlines (14.5px), feature headlines (11.5px) | classic black serif |
| Libre Franklin | labels, body, kicker, footer | clean grotesque |
| Oswald 600 | numbers and labels in stat ribbons | 13px lead / 11px feature, condensed |

All three are Google Fonts (SIL OFL 1.1, free for commercial use),
downloaded fresh as variable woff2 latin into `fonts/` —
`PlayfairDisplay-700.woff2` (38,404 bytes),
`LibreFranklin-400.woff2` (29,292 bytes),
`Oswald-600.woff2` (21,472 bytes). Loaded via `@font-face` with
weight ranges (`700 900` / `400 700` / `500 700`), embedded base64 in
`render.html`. No network at render time.

## Frame & layout
- **Navy header band, full-bleed, gold kicker + gold underline:**
  masthead "THE WORLD TODAY" white Playfair 900 42px; dateline
  "SATURDAY 28 NOVEMBER 2026 • 32 STORIES • 6 CONTINENTS".
- **Red headline strip** below the header: the 3 lead headlines,
  shortened with a city prefix so each fits one line.
- **Region chips** with story counts per region.
- **Every story in a framed box:** 1px `--frame` border on a `--card`
  background — 3 lead cards + 10 feature cards (grid 5×2, label
  "THE DAY IN 10 MORE") + 19 numbered briefs (3 columns) + 2 ALSO
  TODAY items.
- **Stat ribbon in colour inside every scene** (Oswald + short
  label): "10 STUDENTS KILLED", "~20 KILLED AT WEDDING", "86 STRIKES
  IN 24 HRS", "SUNDAY SNAP VOTE", "DEC 6 DEADLINE TO FORM GOVT",
  "TAIPEI KMT HOLDS, DPP GAINS", "12 YRS LABOR RULE ENDS", "1ST mRNA
  TRIAL IN AFRICA", "1,246 DRONES DOWNED", "OFFLINE PENSION SERVICES
  DOWN", "30 INJURED IN CLASHES", "$6.3bn CRYPTO HAUL", "M5.0 LARGEST
  IN 12 YEARS". Lead ribbons use a 13px number; feature ribbons are
  slimmer (11px) so more of the scene stays visible.
- **Verification pill on every card:** OFFICIAL green `#1e7a46`,
  CONFIRMED blue `#1f5fa8`, REPORTED red `#a31621`, CLAIM amber
  `#b7791f` — set honestly from each story's sources (OFFICIAL = on
  the record; CONFIRMED = 2+ outlets; REPORTED = one outlet; CLAIM =
  one side's word only). Definitions in the footer. The Myanmar wedding toll is REPORTED (witnesses via Guardian /
  BBC); the Nizhyn drone tally is REPORTED (a Russian claim via CBS).
- **Footer, two contrasting bands:** red DATE CHECK box (white text,
  naming the stories deliberately left out for being off-date) above
  a navy sources strip (white text); footer notes "PICTURES AND MAP
  DRAWN IN CODE, NOT PHOTOS".
- Headlines and bodies are sized to fit their cards without clipping;
  briefs are single-line, `white-space:nowrap`, with a one-token
  source. Each figure appears once per brief — the headline never
  repeats its stat number.

## Illustrations — 13 rich scenes, drawn in code
Recipe per scene: full environment background + 2–4 layered
elements with contrasting scale + one small detail + stat ribbon
inside the scene. Flat 2–4 colour palette, no gradients.
Implementation: `tools/scenes.py` — one function per scene plus
helpers (`_cloud`, `_person`, `_waves`, `_flag`, `_star4`).
Scenes are built as lists joined with `"".join`.

**Wide canvas (the fix for this edition's first renders):** scenes
are drawn in a 200×48 viewBox — the same wide aspect as the lead
(322×78) and feature (190×52) scene slots, with
`preserveAspectRatio="xMidYMid slice"`, so nothing is cropped. The
first version used a 100×62 viewBox and the slice crop cut every
scene down to a middle band (ships, tables and ambulances vanished
behind the ribbon). Scene subjects are also kept in the top ~34
units: the stat ribbon covers the bottom of the slot, so anything
sitting on the "ground" is drawn raised, with the ground itself a
plain band the ribbon can sit on.

Scene list (back → front):
- 1 GULF OF OMAN: dusk sky + sun/cloud → Gulf water + waves →
  distant tanker → grey merchant ship with smoking stern +
  superstructure + funnel → military aircraft above → tiny Palau
  flag on the stern.
- 2 BRUSSELS: night square + moon → blue EU banner with a ring of
  12 gold stars → floor → round table with 9 small flags → stack of
  euro banknotes with € → tiny clock showing past midnight.
- 3 WASHINGTON: dark hall → rows of server racks with blinking
  lights → big screen with red warning triangle → broken padlock →
  tiny jet silhouette on the screen.
- 4 GAZA: dusk sky + sun/cloud → apartment blocks + lit windows →
  damaged clinic with red roof + white MSF flag → ambulance with
  lights → tent → tiny medical cross on the tent.
- 5 KYIV: night sky + moon/stars → swarm of small dark drones →
  orange air-defence flashes → power station with broken lines →
  tiny jet fighter climbing away.
- 6 ISLAMABAD: hall wall → Red Sea map → three flags (Pakistan,
  Saudi Arabia, Turkey) → long table + signed document → tiny
  crescent seal on the document.
- 7 OTTAWA: courtroom wall → judge's bench + blue panel → Canadian
  flag → table with a row of symbols (scarf, turban, skullcap,
  cross) + document → tiny gavel on the bench.
- 8 WELLINGTON: pale sky + cloud → lawn → parliament building with
  a chamber of seats inside (one empty) → centrist flag → tiny
  ballot box on the steps.
- 9 JUBA: dawn sky + sun/cloud → the Nile + waves → street →
  voter registration table + ballot box + flag → crowd of six →
  tiny registration card in a hand.
- 10 MALINDI: courtroom wall → window with forest silhouette →
  judge's bench → row of empty chairs → gavel → tiny candle on the
  bench.
- 11 KARACHI: hazy sky + cloud → street → collapsed slabs + standing
  block → yellow crane → rescue workers + stretcher with survivor →
  tiny hard hat on the rubble.
- 12 WASHINGTON: night sky crowded with satellites in neat rows →
  glowing data-centre box → Earth below with city lights → rooftop
  → tiny telescope.
- 13 SHANGHAI: hazy sky → skyline + Oriental Pearl Tower (two gold
  spheres) → ticker board with a steep green arrow → cheering
  traders → tiny red lantern on the board.

**Similar scenes kept deliberately distinct:** the two Washington
scenes (dark server hall + warning screen + padlock vs night sky +
satellite rows + glowing data box + Earth); Gaza dusk street
(clinic + ambulance + tent) vs Karachi street (collapsed slabs +
crane + stretcher); Brussels (EU banner + round table + banknotes)
vs Islamabad (three flags + long table + document) vs Ottawa
(bench + symbols row).

## Map — real country outlines
- Fresh data: Natural Earth via
  https://raw.githubusercontent.com/johan/world.geo.json/master/countries.geo.json
  (180 countries), downloaded to `tools/countries.geo.json`.
- `tools/gen_map.py` (written fresh for this edition):
  equirectangular projection lon −180…180 → x 0…984, lat 75…−52 →
  y 0…144; Douglas–Peucker ~0.45°; Antarctica dropped; 283 paths in
  `tools/land.svg`, embedded verbatim in `render.html`.
- Numbered dots at each story's real lat/lon; badges shifted with
  leader lines; the generator checks every badge pair is ≥ 15px apart
  (result: minimum 18.5px, no rectangle overlap). Washington appears
  twice (stories 3, 12) and Tokyo twice (23, 27) — one dot each, two
  badges fanning out. Kyiv and Chernihiv are only 2.4px apart as
  dots, so their badges fan hard in opposite directions. Continent
  labels sit in empty sea/land; the EUROPE label sits in the
  Atlantic so badge 26 (London) never touches it.
- Map title: "WHERE IT HAPPENED — SCENES 1–13".

## Spacing (measured, Playwright)
- Padding: 0 top, 8px bottom, 20px left/right (header/footer
  full-bleed with margin −20px).
- Section heights: header 87, strip 20, chips 24, leads 178, feature
  label 22, features 304, map 160, briefs label 22, briefs 96,
  ALSO TODAY 15, footer 81. Page is exactly 1024 tall: ALSO TODAY
  bottom y=928 = footer top; footer bottom y=1009.

## Bug lessons applied (from the 26 November edition)
- Brief grid columns need `min-width:0` on the column divs, or
  `white-space:nowrap` briefs force the grid wider than the page.
- Briefs must be short: at 9.5px a column fits ~64 characters
  including number, city, stat and source; six briefs were trimmed
  after the first measure.
- Feature bodies must stay at 2 lines (~72 characters max); two
  bodies wrapped to 3 lines and clipped their cards — trimmed.
- Lead cards need their scene at 78px with tight headline margins
  or the meta row clips.
- The EU star ring needs a real circle (radius ~7 units in a taller
  banner), not a wide flat ellipse, or it reads as a dotted line.
- Elements that must hide behind something are drawn BEFORE the
  element that covers them.
- **New this edition:** a scene viewBox must match the slot aspect
  (200×48), or `slice` cropping eats the scene; and scene subjects
  must sit in the top ~34 units because the stat ribbon covers the
  bottom of the slot.
