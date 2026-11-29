# Report — news-image-20261128 (29 Nov 2026)

**Entry:** `~/workspace/makefun/entries/news-image-20261128/entry.png`
**Size:** 293,639 bytes · PNG 1024×1024 RGB · SHA-256
`0aedd14d3aea27f675169a8ae00cfe208c07c0eb5801ec89bcd278f754b9ddf3`
**Status:** Built, verified, NOT pushed, NOT submitted — awaiting Hap's
check. The kit pre-submit check, bundle, GitHub push and About text
are still to run (delivery stage: the kit was not downloadable from
the build shell — no network there).

## Bounty (verified live 29 Nov 01:02 UTC)
https://make.fun/bounty/news-image-20261128 — "Sum up 28 November's
world news in one image", $100, ends Mon 30 Nov 2026 00:00 UTC
(07:00 WIB), 50 places paid ($20/$12/$6/$2/$1.20). No entry fee shown.

## The 32 stories — why these

All events happened, or were first reported, on Saturday 28 November
2026. Sources: BBC, Al Jazeera, The Guardian, CBS, NPR, CBC,
France 24, Euronews, Africanews, Japan Times, La Nación, MercoPress,
ABC, SCMP, Yonhap, One Turn day digest. Full notes in `news.md`.

**Leads (the three stories a picture editor would lead with):**
1. **KUNAR** — A blast beside a school in Asadabad kills 10 students
   and wounds 110, most of them children; a mining explosives depot
   is blamed. The day's deadliest single event, confirmed by AP/BBC/CNN.
2. **MOE BYE** — Myanmar airstrikes kill dozens, about 20 at a wedding
   venue. The day's worst attack on civilians, witnesses via Guardian/BBC.
3. **RIYADH** — Houthis and Saudi Arabia trade attacks: missiles
   intercepted over Riyadh, claims on the airport and a refinery,
   86 Saudi-led strikes in 24 hours. The day's sharpest escalation.

**Grid (breadth across 6 continents + World):**
- Middle East (2): the Houthi–Saudi exchange; Netanyahu's rotating
  premiership offer to Eisenkot.
- Europe (8): Spain's snap-vote eve; 1,246 drones over Ukraine; the
  UK pensions cyber-attack; Tirana protests; the Falklands tribunal;
  UK energy bills +26%; Putin's new submarine; Alavés beating Real Madrid.
- Africa (2): Uganda's first mRNA Ebola trial; Guinea-Bissau's junta
  delaying elections to 2028.
- Asia (8): Kunar; Myanmar; Taiwan's elections; North Korea's $6.3bn
  crypto laundering; Korea's AI data centre; Japan's births rising;
  Malinin's NHK title; Russell's Qatar pole.
- N. America (5): the LA magnitude 5 quake; OpenAI countersuing Apple;
  Costa Rica barring Albanese; the late Macy's parade; Shiffrin second
  at Killington.
- S. America (4): the Falklands tribunal; the VRAEM helicopter crash;
  Lula's finance pick; Argentina's gambling-ad ban.
- Oceania (2): Labor losing Victoria after 12 years; the Matildas
  beating Colombia 3-1.
- World (1): the UN warning hunger will deepen in 16 countries.
- **Also today:** the Ibiza tanker capsizing with 7,000 tonnes of
  diesel; Palmeiras winning a fourth Copa Libertadores.

**What was left out (DATE CHECK box in the image):** all Friday
27 Nov stories already covered in the 20261127 edition (Gulf of Oman
2nd ship, EU summit, Cloud One, Gaza MSF, 155 drones, Mecca pact,
Canada court, NZ count, Mackenzie, Karachi, Shanghai +3.74%, South
Sudan, Mashaba, Sanam, HIV shot, Argentina money-printing, Mexico DEA,
Venezuela repeal, IDB Peru, Brent $97.71, S&P best week, Thanksgiving
storm); Thursday 26 Nov (Kuwait drone, Jazan refinery, Zelensky BBC
interview, ECB pick, UK net migration); unverified (Brent near $91 —
conflicts with Friday's $97.71 — Vietnam vote, second Trump carrier);
Duterte trial opens Mon 30 Nov.

## Design decisions
- Same winner system as the 27 November edition: navy header + gold
  kicker, red headline strip, region colour system, framed cards,
  stat ribbons inside code-drawn scenes, real world map, red DATE
  CHECK footer + navy sources strip, three fonts. See `DESIGN.md`.
- All 13 scenes are new, written fresh from the ILLUSTRATION lines
  in `news.md` — nothing copied from yesterday's scenes. Similar
  helpers, new drawings.
- Two layout fix rounds after `measure.mjs`: feature bodies trimmed
  (all 10 cards had clipped 4px, Pyongyang 16px) and 14 brief lines
  shortened until zero clipped briefs and no page overflow.

## Verification (all passed, see TESTS.md)
- gen: 32 stories, region counts as above, min badge distance 18.0px.
- Render deterministic: two runs, same SHA-256.
- Entry file: 1024×1024, 293,639 bytes (< 1 MiB).
- Runner: `main.ts` exit 0 into two output dirs, all SHAs identical.
- Layout: pageScrollW/H 1024, no clipped cards or briefs, no wide
  elements, ALSO TODAY ends where the footer begins.
- Visual: image read directly — neat, no clipping or overflow.
