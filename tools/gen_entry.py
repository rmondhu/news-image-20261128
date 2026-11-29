#!/usr/bin/env python3
"""Build render.html for news-image-20261128 from the story data below.

Fresh for this edition. Story text is condensed from news.md (same
facts, same VERIFY pills, same stats — brief lines carry each figure
once, never twice). Reads tools/land.svg and the three woff2 fonts
(embedded base64, no network at render time), draws the 13 scenes
via tools/scenes.py, places numbered map badges with a greedy
>=15px collision check, and writes render.html.

Usage: python3 tools/gen_entry.py
"""
import base64
import html as htmlmod
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from scenes import SCENE_SVG  # noqa: E402

# ---------------------------------------------------------------- tokens
PAPER = "#f7f1de"
INK = "#141414"
BODY = "#262626"
ACCENT = "#a31621"
NAVY = "#14264d"
GOLD = "#d8b45a"
CARD = "#fffdf4"
FRAME = "#d8cfb0"
MUTED = "#5c5540"
LAND = "#c9bd93"
MAPBG = "#ece5cb"

REGION_COLOUR = {
    "Middle East": "#c96a1e",
    "Europe": "#1f5fa8",
    "Africa": "#c0392b",
    "Asia": "#1e8a4c",
    "N. America": "#6a4fa3",
    "S. America": "#b03a7d",
    "Oceania": "#0e7d8c",
    "World": "#14264d",
}

PILL_COLOUR = {
    "OFFICIAL": "#1e7a46",
    "CONFIRMED": "#1f5fa8",
    "REPORTED": "#a31621",
    "CLAIM": "#b7791f",
}

LEAD_H = 178
LEAD_SCENE_H = 78
FEAT_H = 148
FEAT_SCENE_H = 52

# ---------------------------------------------------------------- stories
# Fields: n, city, headline, body, num, label, verify, source, region,
# lat, lon. Leads + features carry a scene; briefs are one line each.
LEADS = [
    dict(n=1, city="KUNAR",
         headline="Blast beside Afghan school kills 10 students",
         body="Mining explosives depot blows up at 10 a.m. next to a "
              "school in Asadabad; 110 wounded, most children.",
         num="10", label="STUDENTS KILLED", verify="CONFIRMED",
         source="BBC", region="Asia", lat=34.8722, lon=71.1450),
    dict(n=2, city="MOE BYE",
         headline="Myanmar airstrikes kill dozens, 20 at a wedding",
         body="Jets hit a wedding venue in the north-east and a market "
              "in the west over several days of strikes.",
         num="~20", label="KILLED AT WEDDING", verify="REPORTED",
         source="THE GUARDIAN", region="Asia", lat=19.6500, lon=97.0800),
    dict(n=3, city="RIYADH",
         headline="Houthis and Saudi Arabia trade attacks",
         body="Saudi Arabia intercepts missiles aimed at Riyadh; "
              "Houthis claim airport and refinery hits; 86 strikes.",
         num="86", label="STRIKES IN 24 HRS", verify="REPORTED",
         source="CBS", region="Middle East", lat=24.7136, lon=46.6753),
]

FEATURES = [
    dict(n=4, city="MADRID",
         headline="Spain votes in snap election as right leads polls",
         body="PP and Vox lead Sánchez's Socialists; Vox could enter "
              "government.",
         num="SUNDAY", label="SNAP VOTE", verify="CONFIRMED",
         source="NPR", region="Europe", lat=40.4168, lon=-3.7038),
    dict(n=5, city="JERUSALEM",
         headline="Netanyahu offers rotating premiership to Eisenkot",
         body="Caretaker PM would let his rival serve first; talks meet "
              "Sunday.",
         num="DEC 6", label="DEADLINE TO FORM GOVT", verify="CONFIRMED",
         source="CBC", region="Middle East", lat=31.7683, lon=35.2137),
    dict(n=6, city="TAIPEI",
         headline="Taiwan opposition holds Taipei as DPP gains",
         body="KMT's Chiang wins again; DPP nearly doubles its local "
              "areas.",
         num="TAIPEI", label="KMT HOLDS, DPP GAINS", verify="CONFIRMED",
         source="JAPAN TIMES", region="Asia", lat=25.0329, lon=121.5654),
    dict(n=7, city="MELBOURNE",
         headline="Labor loses Victoria after 12 years",
         body="Coalition wins a majority; Wilson first woman to win the "
              "premiership.",
         num="12 YRS", label="LABOR RULE ENDS", verify="CONFIRMED",
         source="THE GUARDIAN", region="Oceania",
         lat=-37.8136, lon=144.9631),
    dict(n=8, city="ENTEBBE",
         headline="Uganda starts Africa's first mRNA Ebola trial",
         body="Trial targets Bundibugyo Ebola; the strain has no "
              "approved vaccine.",
         num="1ST", label="mRNA TRIAL IN AFRICA", verify="CONFIRMED",
         source="AFRICANEWS", region="Africa", lat=0.0515, lon=32.4637),
    dict(n=9, city="NIZHYN",
         headline="Russia says it downed 1,246 Ukrainian drones",
         body="Near-record tally; nine killed, seven in Nizhyn.",
         num="1,246", label="DRONES DOWNED", verify="REPORTED",
         source="CBS", region="Europe", lat=51.0500, lon=31.9000),
    dict(n=10, city="LONDON",
         headline="UK pensions department confirms cyber-attack",
         body="DWP takes benefit and pension services offline.",
         num="OFFLINE", label="PENSION SERVICES DOWN", verify="CONFIRMED",
         source="BBC", region="Europe", lat=51.5074, lon=-0.1278),
    dict(n=11, city="TIRANA",
         headline="Student-led protests turn violent in Tirana",
         body="Thousands demand Rama resign; police use tear gas, 30 "
              "injured.",
         num="30", label="INJURED IN CLASHES", verify="CONFIRMED",
         source="CBC", region="Europe", lat=41.3275, lon=19.8187),
    dict(n=12, city="PYONGYANG",
         headline="North Korean hackers launder $6.3bn crypto haul",
         body="US blames Pyongyang for the 29 Oct Binance theft, the "
              "largest ever.",
         num="$6.3bn", label="CRYPTO HAUL", verify="REPORTED",
         source="JAPAN TIMES", region="Asia", lat=39.0392, lon=125.7625),
    dict(n=13, city="LOS ANGELES",
         headline="Magnitude 5 quake hits Los Angeles coast",
         body="Largest in about 12 years; a plane aborts landing, no "
              "major damage.",
         num="M5.0", label="LARGEST IN 12 YEARS", verify="CONFIRMED",
         source="THE GUARDIAN", region="N. America",
         lat=34.0522, lon=-118.2437),
]

# Briefs: n, city, one-line text (each figure appears once only),
# source, region, lat, lon.
BRIEFS = [
    dict(n=14, city="STANLEY",
         text="Tribunal rejects bid to halt Falklands drilling",
         source="BBC", region="S. America", lat=-51.6978, lon=-57.8495),
    dict(n=15, city="LONDON",
         text="UK energy bills to rise 26% in January",
         source="AL JAZEERA", region="Europe", lat=51.5074, lon=-0.1278),
    dict(n=16, city="VRAEM",
         text="Eight soldiers die in helicopter crash; pilot survives",
         source="BBC", region="S. America", lat=-12.5000, lon=-73.9000),
    dict(n=17, city="GAVDOS",
         text="Hundreds reach Crete and Gavdos; 2 die",
         source="AL JAZEERA", region="Europe", lat=34.8333, lon=24.0833),
    dict(n=18, city="SAN FRANCISCO",
         text="OpenAI countersues Apple",
         source="BBC", region="N. America", lat=37.7749, lon=-122.4194),
    dict(n=19, city="GANGWON",
         text="Korea breaks ground on AI data centre",
         source="YONHAP", region="Asia", lat=37.8228, lon=128.1555),
    dict(n=20, city="BISSAU",
         text="Junta delays elections to 2028",
         source="AFRICANEWS", region="Africa", lat=11.8636, lon=-15.5977),
    dict(n=21, city="SAN JOSÉ",
         text="Costa Rica bars UN rapporteur Albanese",
         source="THE GUARDIAN", region="N. America",
         lat=9.9281, lon=-84.0907),
    dict(n=22, city="SEVERODVINSK",
         text="Putin unveils nuclear submarine",
         source="AL JAZEERA", region="Europe", lat=64.5635, lon=39.8308),
    dict(n=23, city="NEW YORK",
         text="Macy's parade held two days late, a first",
         source="EURONEWS", region="N. America", lat=40.7128, lon=-74.0060),
    dict(n=24, city="TOKYO",
         text="Japan's births rise for first time in 11 years",
         source="JAPAN TIMES", region="Asia", lat=35.6762, lon=139.6503),
    dict(n=25, city="GLOBAL",
         text="UN warns hunger will deepen in 16 countries",
         source="CBC", region="World", lat=0.0, lon=0.0),
    dict(n=26, city="BRASÍLIA",
         text="Lula picks Trabuco as finance minister",
         source="LA NACIÓN", region="S. America",
         lat=-15.7939, lon=-47.8828),
    dict(n=27, city="BUENOS AIRES",
         text="Argentina bans gambling ads, 72-0",
         source="MERCOPRESS", region="S. America",
         lat=-34.6037, lon=-58.3816),
    dict(n=28, city="TOKYO",
         text="Malinin wins NHK title, ninth straight win",
         source="THE GUARDIAN", region="Asia", lat=35.6762, lon=139.6503),
    dict(n=29, city="LUSAIL",
         text="Russell takes pole for Qatar Grand Prix",
         source="BBC SPORT", region="Asia", lat=25.4178, lon=51.4903),
    dict(n=30, city="VITORIA",
         text="Alavés beats Real Madrid 2-1",
         source="THE GUARDIAN", region="Europe", lat=42.8467, lon=-2.6731),
    dict(n=31, city="KILLINGTON",
         text="Shiffrin second on Killington return",
         source="CBC", region="N. America", lat=43.6045, lon=-72.8201),
    dict(n=32, city="CANBERRA",
         text="Matildas beat Colombia 3-1 in friendly",
         source="ABC", region="Oceania", lat=-35.2809, lon=149.1300),
]

ALSO_TODAY = [
    ("IBIZA", "Tanker capsizes off Ibiza with 7,000 tonnes of diesel; "
              "fuel tanks intact so far, tow under way."),
    ("SÃO PAULO", "Palmeiras beat Estudiantes 1-0 to win a fourth Copa "
                  "Libertadores title."),
]

ALL = LEADS + FEATURES + BRIEFS

# Map badge nudges (dx, dy in px from the true dot) so crowded
# badges fan out instead of stacking. Tuned by hand for this edition.
BADGE_NUDGE = {
    1: (0, 12), 2: (0, 12), 3: (0, 12), 4: (-18, -14), 5: (0, 12),
    6: (0, 12), 7: (0, 12), 8: (0, 12), 9: (-16, -16), 10: (0, 12),
    11: (0, 12), 12: (0, 12), 13: (0, 12), 14: (0, -12), 15: (-14, -13),
    16: (0, 12), 17: (13, -8), 18: (0, -13), 19: (0, -13), 20: (0, 12),
    21: (0, 12), 22: (0, 12), 23: (0, 12), 24: (0, -13), 25: (0, 12),
    26: (0, -13), 27: (16, -12), 28: (0, 13), 29: (0, -13), 30: (-11, 15),
    31: (0, -13), 32: (0, -13),
}

MAP_W, MAP_H = 984, 144


def project(lon, lat):
    """Story lat/lon -> map panel coordinates (same as gen_map.py)."""
    x = (lon + 180.0) / 360.0 * MAP_W
    y = (75.0 - lat) / 127.0 * MAP_H
    return x, y


def esc(text):
    return htmlmod.escape(text)


# ------------------------------------------------------------------ pieces

def font_css():
    """@font-face rules with the woff2 files embedded as base64."""
    specs = [
        ("Playfair Display", "PlayfairDisplay-700.woff2", "700 900"),
        ("Libre Franklin", "LibreFranklin-400.woff2", "400 700"),
        ("Oswald", "Oswald-600.woff2", "500 700"),
    ]
    rules = []
    for family, fname, weight in specs:
        path = os.path.join(ENTRY, "fonts", fname)
        with open(path, "rb") as fh:
            b64 = base64.b64encode(fh.read()).decode("ascii")
        rules.append(
            "@font-face{font-family:'%s';font-style:normal;"
            "font-weight:%s;font-display:swap;"
            "src:url(data:font/woff2;base64,%s) format('woff2');}"
            % (family, weight, b64))
    return "\n".join(rules)


def pill(verify):
    colour = PILL_COLOUR[verify]
    return ('<span class="pill" style="background:%s">%s</span>'
            % (colour, verify))


def region_chip(region):
    colour = REGION_COLOUR[region]
    return ('<span class="rchip" style="background:%s">%s</span>'
            % (colour, esc(region).upper()))


def scene_block(story, height, feat=False):
    """SVG scene with the coloured stat ribbon overlaid at its base."""
    svg = SCENE_SVG[story["n"]]()
    colour = REGION_COLOUR[story["region"]]
    cls = "ribbon feat" if feat else "ribbon"
    return (
        '<div class="scene" style="height:%dpx">'
        '<svg viewBox="0 0 200 48" preserveAspectRatio="xMidYMid slice">%s</svg>'
        '<div class="%s" style="background:%s">'
        '<span class="rnum">%s</span><span class="rlabel">%s</span>'
        '</div></div>'
        % (height, svg, cls, colour, esc(story["num"]), esc(story["label"])))


def lead_card(story):
    return (
        '<div class="card lead" style="height:%dpx">'
        '%s'
        '<div class="chead"><span class="cnum">%d</span>'
        '<span class="ccity">%s</span>%s</div>'
        '<h2>%s</h2><p>%s</p>'
        '<div class="meta">%s<span class="src">%s</span></div>'
        '</div>'
        % (LEAD_H, scene_block(story, LEAD_SCENE_H), story["n"],
           esc(story["city"]), pill(story["verify"]),
           esc(story["headline"]), esc(story["body"]),
           region_chip(story["region"]), esc(story["source"])))


def feature_card(story):
    return (
        '<div class="card feat" style="height:%dpx">'
        '%s'
        '<div class="chead"><span class="cnum">%d</span>'
        '<span class="ccity">%s</span>%s</div>'
        '<h3>%s</h3><p>%s</p>'
        '<div class="meta">%s<span class="src">%s</span></div>'
        '</div>'
        % (FEAT_H, scene_block(story, FEAT_SCENE_H, feat=True), story["n"],
           esc(story["city"]), pill(story["verify"]),
           esc(story["headline"]), esc(story["body"]),
           region_chip(story["region"]), esc(story["source"])))


def brief_line(story):
    colour = REGION_COLOUR[story["region"]]
    return (
        '<div class="brief"><span class="bnum" style="color:%s">%d.</span> '
        '<b>%s</b> \u2014 %s <span class="bsrc">%s</span></div>'
        % (colour, story["n"], esc(story["city"]), esc(story["text"]),
           esc(story["source"])))


def map_panel(land_svg):
    """World map: country outlines, numbered dots, fanned-out badges."""
    dots = []
    badges = []
    placed = []  # (x, y, n) for the collision check
    for story in ALL:
        x, y = project(story["lon"], story["lat"])
        dx, dy = BADGE_NUDGE.get(story["n"], (0, 12))
        bx, by = x + dx, y + dy
        bx = min(max(bx, 10), MAP_W - 10)
        by = min(max(by, 8), MAP_H - 8)
        placed.append((bx, by, story["n"]))
        dots.append(
            '<circle cx="%.1f" cy="%.1f" r="2.2" fill="%s" '
            'stroke="#fffdf4" stroke-width="0.8"/>'
            % (x, y, REGION_COLOUR[story["region"]]))
        badges.append(
            '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" '
            'stroke="#5c5540" stroke-width="0.7"/>'
            % (x, y, bx, by))
        badges.append(
            '<g><circle cx="%.1f" cy="%.1f" r="6.5" fill="%s" '
            'stroke="#fffdf4" stroke-width="1"/>'
            '<text x="%.1f" y="%.1f" font-size="7.5" fill="#fffdf4" '
            'text-anchor="middle" font-weight="700" '
            'font-family="Libre Franklin, sans-serif">%d</text></g>'
            % (bx, by, REGION_COLOUR[story["region"]],
               bx, by + 2.7, story["n"]))
    worst = 999.0
    worst_pair = None
    for i in range(len(placed)):
        for j in range(i + 1, len(placed)):
            d = math.hypot(placed[i][0] - placed[j][0],
                           placed[i][1] - placed[j][1])
            if d < worst:
                worst, worst_pair = d, (placed[i][2], placed[j][2])
    print("min badge centre distance: %.1f px (need >= 15), pair %s"
          % (worst, worst_pair))
    if worst < 15:
        print("WARNING: badge collision below 15px")
    labels = "".join([
        '<text x="18" y="18" font-size="8" fill="#5c5540" '
        'font-weight="700" font-family="Libre Franklin, sans-serif">'
        'N. AMERICA</text>',
        '<text x="400" y="32" font-size="8" fill="#5c5540" '
        'font-weight="700" font-family="Libre Franklin, sans-serif">'
        'EUROPE</text>',
        '<text x="700" y="70" font-size="8" fill="#5c5540" '
        'font-weight="700" font-family="Libre Franklin, sans-serif">'
        'ASIA</text>',
        '<text x="880" y="120" font-size="8" fill="#5c5540" '
        'font-weight="700" font-family="Libre Franklin, sans-serif">'
        'OCEANIA</text>',
    ])
    return (
        '<div class="mapsec"><div class="maptitle">WHERE IT HAPPENED '
        '\u2014 SCENES 1\u201313</div>'
        '<svg class="map" viewBox="0 0 984 144" width="984" height="144">'
        '<rect x="0" y="0" width="984" height="144" fill="%s"/>'
        '<g fill="%s" stroke="%s" stroke-width="0.4">%s</g>'
        '%s%s%s</svg></div>'
        % (MAPBG, LAND, MAPBG, land_svg, labels,
           "".join(badges), "".join(dots)))


# ------------------------------------------------------------------ page

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{background:#e8e0c8}
.page{width:1024px;height:1024px;background:%s;color:%s;
font-family:'Libre Franklin',sans-serif;padding:0 20px 8px;overflow:hidden}
header{background:%s;margin:0 -20px;padding:8px 20px 6px;color:#fff}
.kicker{color:%s;font-size:10px;letter-spacing:3px;font-weight:700}
header h1{font-family:'Playfair Display',serif;font-weight:900;
font-size:42px;line-height:1.05;letter-spacing:0.5px}
header h1 span{border-bottom:3px solid %s}
.dateline{font-size:10.5px;letter-spacing:1.6px;color:#e8e0c8;margin-top:4px}
.strip{background:%s;color:#fff;display:flex;gap:18px;padding:4px 10px;
margin:0 -20px;font-size:10px;font-weight:700;letter-spacing:0.3px}
.strip div{white-space:nowrap}
.chips{display:flex;gap:6px;align-items:center;padding:5px 0 4px;
font-size:9px;font-weight:700}
.chips .ct{color:%s;letter-spacing:1px}
.chip{color:#fff;padding:2px 6px;border-radius:2px;letter-spacing:0.4px}
.leads{display:flex;gap:8px}
.card{background:%s;border:1px solid %s;overflow:hidden;position:relative}
.lead{width:322px;flex:0 0 322px}
.feats{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}
.scene{position:relative;overflow:hidden}
.scene svg{width:100%%;height:100%%;display:block}
.ribbon{position:absolute;left:0;right:0;bottom:0;color:#fff;
display:flex;align-items:baseline;gap:6px;padding:2px 7px}
.rnum{font-family:Oswald,sans-serif;font-weight:600;font-size:13px}
.rlabel{font-size:8.5px;font-weight:700;letter-spacing:0.8px}
.ribbon.feat{padding:1px 7px}
.ribbon.feat .rnum{font-size:11px}
.ribbon.feat .rlabel{font-size:7.5px}
.chead{display:flex;align-items:center;gap:5px;padding:3px 7px 0}
.cnum{font-family:Oswald,sans-serif;font-weight:600;font-size:12px;color:%s}
.ccity{font-size:10px;font-weight:700;letter-spacing:0.8px}
.pill{margin-left:auto;color:#fff;font-size:7.5px;font-weight:700;
padding:1.5px 5px;border-radius:2px;letter-spacing:0.6px}
.lead h2{font-family:'Playfair Display',serif;font-weight:900;
font-size:14.5px;line-height:1.12;padding:1px 7px 0}
.lead p{font-size:10px;line-height:1.3;color:%s;padding:2px 7px 0}
.feat h3{font-family:'Playfair Display',serif;font-weight:900;
font-size:11.5px;line-height:1.12;padding:1px 6px 0}
.feat p{font-size:9.5px;line-height:1.28;color:%s;padding:1px 6px 0}
.meta{display:flex;align-items:center;gap:5px;padding:2px 7px 0}
.rchip{color:#fff;font-size:7.5px;font-weight:700;padding:1.5px 5px;
border-radius:2px;letter-spacing:0.5px}
.src{margin-left:auto;font-size:8px;color:%s;font-weight:700;letter-spacing:0.5px}
.seclabel{font-size:11px;font-weight:700;letter-spacing:2px;
color:%s;padding:5px 0 3px}
.mapsec{border:1px solid %s;background:%s}
.maptitle{font-size:9.5px;font-weight:700;letter-spacing:1.6px;
color:%s;padding:3px 8px 0}
.map{display:block}
.briefcols{display:grid;grid-template-columns:1fr 1fr 1fr;gap:0 14px}
.briefcols>div{min-width:0}
.brief{font-size:9.5px;line-height:1.45;white-space:nowrap;color:%s}
.brief b{font-weight:700}
.bnum{font-family:Oswald,sans-serif;font-weight:600}
.bsrc{color:%s;font-size:8px;font-weight:700}
.also{display:flex;gap:16px;padding:4px 0 0;font-size:9.5px}
.also div{white-space:nowrap}
.also b{color:%s}
footer{margin:0 -20px}
.datecheck{background:%s;color:#fff;padding:5px 20px 4px;font-size:9px;
line-height:1.45}
.datecheck b{letter-spacing:1.4px}
.sources{background:%s;color:#fff;padding:4px 20px 5px;font-size:8.5px;
line-height:1.4}
.sources b{letter-spacing:1.2px}
""" % (PAPER, INK, NAVY, GOLD, GOLD, ACCENT, MUTED, CARD, FRAME,
       ACCENT, BODY, BODY, MUTED, NAVY, FRAME, MAPBG, NAVY, BODY,
       MUTED, ACCENT, ACCENT, NAVY)


def build():
    with open(os.path.join(HERE, "land.svg"), encoding="utf-8") as fh:
        land_svg = fh.read()
    counts = {}
    for story in ALL:
        counts[story["region"]] = counts.get(story["region"], 0) + 1
    print("region counts:", counts, "total stories:", len(ALL))
    chips = "".join(
        '<span class="chip" style="background:%s">%s %d</span>'
        % (REGION_COLOUR[r], r.upper(), counts[r])
        for r in ["Middle East", "Europe", "Africa", "Asia",
                  "N. America", "S. America", "Oceania", "World"])
    strip = "".join(
        '<div>%d. %s \u2014 %s</div>' % (n, esc(city), esc(text))
        for n, city, text in [
            (1, "KUNAR", "Blast beside school kills 10 students"),
            (2, "MOE BYE", "Myanmar strikes kill dozens at wedding"),
            (3, "RIYADH", "Houthis and Saudi trade attacks"),
        ])
    brief_cols = []
    for chunk in (BRIEFS[0:7], BRIEFS[7:13], BRIEFS[13:19]):
        brief_cols.append(
            "<div>" + "".join(brief_line(b) for b in chunk) + "</div>")
    also = "".join(
        '<div><b>%s:</b> %s</div>' % (label, esc(text))
        for label, text in ALSO_TODAY)
    page = (
        '<!DOCTYPE html><html><head><meta charset="utf-8">'
        '<style>%s%s</style></head><body><div class="page">'
        '<header><div class="kicker">SATURDAY EDITION \u2022 WORLD NEWS '
        'IN ONE PAGE</div><h1>THE <span>WORLD TODAY</span></h1>'
        '<div class="dateline">SATURDAY 28 NOVEMBER 2026 \u2022 32 STORIES '
        '\u2022 6 CONTINENTS \u2022 13 SCENES DRAWN IN CODE</div></header>'
        '<div class="strip">%s</div>'
        '<div class="chips"><span class="ct">REGIONS</span>%s</div>'
        '<div class="leads">%s</div>'
        '<div class="seclabel">THE DAY IN 10 MORE</div>'
        '<div class="feats">%s</div>'
        '%s'
        '<div class="seclabel">THE REST OF THE DAY</div>'
        '<div class="briefcols">%s</div>'
        '<div class="also">%s</div>'
        '<footer><div class="datecheck"><b>DATE CHECK \u2014 LEFT OUT '
        'ON PURPOSE:</b> Gulf of Oman 2nd ship, EU summit no deal, '
        'Cloud One breach, Gaza MSF clinic, 155 drones, Mecca pact, '
        'Canada court, NZ final count, Mackenzie 123 deaths, Karachi '
        'toll 8, Shanghai +3.74%%, South Sudan, Mashaba, Sanam, HIV shot, '
        'Argentina money-printing, Mexico DEA, Venezuela repeal, IDB Peru, '
        'Brent $97.71, S&P best week, Thanksgiving storm \u2014 all '
        'Friday 27 Nov; Kuwait drone, Jazan refinery, Zelensky BBC '
        'interview, ECB pick, UK net migration \u2014 Thu 26 Nov; Brent '
        'near $91 (conflicts with Friday $97.71), Vietnam vote, second '
        'Trump carrier \u2014 date unverified; Duterte trial opens Mon 30 Nov.''</div>'
        '<div class="sources"><b>SOURCES:</b> BBC, Al Jazeera, The Guardian, '
        'CBS, NPR, CBC, France 24, Euronews, Africanews, Japan Times, '
        'La Naci\u00f3n, MercoPress, ABC, SCMP, Yonhap. Pictures and map '
        'drawn in code, not photos. OFFICIAL = on the record \u2022 '
        'CONFIRMED = 2+ outlets \u2022 REPORTED = one outlet \u2022 '
        'CLAIM = one side\u2019s word only.'
        '</div></footer>'
        '</div></body></html>'
        % (font_css(), CSS, strip, chips,
           "".join(lead_card(s) for s in LEADS),
           "".join(feature_card(s) for s in FEATURES),
           map_panel(land_svg),
           "".join(brief_cols), also))
    out = os.path.join(ENTRY, "render.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(page)
    print("wrote %s (%d bytes)" % (out, len(page)))


if __name__ == "__main__":
    build()
