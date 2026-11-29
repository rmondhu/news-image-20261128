#!/usr/bin/env python3
"""The 13 code-drawn vector scenes for news-image-20261128.

Fresh for this edition (v2: wide canvas), drawn from the
ILLUSTRATION lines in news.md. Every scene is flat vector SVG in a
200x48 viewBox — the same wide aspect as the lead and feature scene
slots, so nothing is cropped at card size. Palette is 2-4 flat
colours, no gradients, no photos: a full environment background,
two or three large layered elements with contrasting scale, and one
small detail kept inside x 18..182 so the feature slot's side crop
never eats it. The stat ribbon is an HTML overlay added by
gen_entry.py, not part of the SVG.

Usage: from scenes import SCENE_SVG  # dict n -> svg fragment
"""
import math

# Each entry: a function of no arguments returning the inner SVG for
# a 200 wide x 48 tall viewBox.


def _rect(x, y, w, h, fill):
    return '<rect x="%s" y="%s" width="%s" height="%s" fill="%s"/>' % (x, y, w, h, fill)


def _circle(cx, cy, r, fill):
    return '<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (cx, cy, r, fill)


def _ellipse(cx, cy, rx, ry, fill):
    return '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s"/>' % (cx, cy, rx, ry, fill)


def _poly(points, fill):
    return '<polygon points="%s" fill="%s"/>' % (points, fill)


def _path(d, fill, stroke=None, width=None):
    extra = ""
    if stroke is not None:
        extra = ' stroke="%s" stroke-width="%s"' % (stroke, width)
    return '<path d="%s" fill="%s"%s/>' % (d, fill, extra)


def _line(x1, y1, x2, y2, stroke, width):
    return ('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" '
            'stroke-width="%s"/>' % (x1, y1, x2, y2, stroke, width))


def _text(x, y, size, fill, body, anchor="middle", weight="700"):
    return ('<text x="%s" y="%s" font-size="%s" fill="%s" '
            'text-anchor="%s" font-weight="%s" font-family="sans-serif">%s</text>'
            % (x, y, size, fill, anchor, weight, body))


def _cloud(cx, cy, fill, scale=1.0):
    s = scale
    return "".join([
        _ellipse(cx, cy, 16 * s, 5 * s, fill),
        _ellipse(cx - 11 * s, cy + 1.5 * s, 9 * s, 3.5 * s, fill),
        _ellipse(cx + 11 * s, cy + 1.5 * s, 9 * s, 3.5 * s, fill),
    ])


def _person(x, y, scale, shirt, skin="#e8b98a"):
    """Standing figure, feet at (x, y), height ~11*scale."""
    s = scale
    return "".join([
        _circle(x, y - 9 * s, 2.2 * s, skin),
        _rect(x - 2.2 * s, y - 7 * s, 4.4 * s, 5 * s, shirt),
        _rect(x - 1.9 * s, y - 2 * s, 1.5 * s, 2 * s, "#262626"),
        _rect(x + 0.4 * s, y - 2 * s, 1.5 * s, 2 * s, "#262626"),
    ])


def _waves(y, colour):
    """Two wave lines across the panel at height y."""
    return "".join([
        _path("M0,%s Q25,%s 50,%s T100,%s T150,%s T200,%s"
              % (y, y - 3, y, y, y, y), "none", colour, 1.6),
        _path("M0,%s Q25,%s 50,%s T100,%s T150,%s T200,%s"
              % (y + 4, y + 1, y + 4, y + 4, y + 4, y + 4),
              "none", colour, 1.6),
    ])


def _flag(x, y, w, h, colour):
    """Small flag on a pole at (x, y)."""
    return "".join([
        _rect(x, y, 1.6, h + 6, "#5c5540"),
        _rect(x + 1.6, y, w, h, colour),
    ])


def _star4(cx, cy, r, fill):
    """Four-point sparkle."""
    return _poly("%s,%s %s,%s %s,%s %s,%s %s,%s %s,%s %s,%s %s,%s" % (
        cx, cy - r, cx + r * 0.35, cy - r * 0.35, cx + r, cy,
        cx + r * 0.35, cy + r * 0.35, cx, cy + r,
        cx - r * 0.35, cy + r * 0.35, cx - r, cy,
        cx - r * 0.35, cy - r * 0.35), fill)


# ------------------------------------------------------------------ scenes

def scene_kunar():
    """Schoolyard in the morning: low school, scattered bags, ambulance."""
    return "".join([
        _rect(0, 0, 200, 48, "#f7e8c8"),            # morning sky
        _poly("0,30 40,12 80,30", "#8a9a7a"),       # mountains
        _poly("120,30 160,10 200,30", "#7a8a6a"),
        _rect(0, 30, 200, 18, "#c9bd93"),           # ground
        _rect(18, 16, 70, 16, "#fffdf4"),           # school building
        _rect(18, 16, 70, 3, "#a31621"),            # roof strip
        _rect(26, 22, 8, 6, "#14264d"),             # broken windows
        _rect(42, 22, 8, 6, "#14264d"),
        _rect(58, 22, 8, 6, "#5c5540"),
        _rect(96, 20, 34, 12, "#fffdf4"),           # ambulance
        _rect(96, 20, 34, 3, "#a31621"),
        _circle(104, 33, 3, "#262626"),
        _circle(122, 33, 3, "#262626"),
        _rect(108, 23, 6, 6, "#a31621"),            # red cross
        _rect(110, 21, 2, 10, "#a31621"),
        _rect(140, 28, 10, 4, "#1f5fa8"),           # schoolbags pile
        _rect(144, 24, 8, 4, "#c96a1e"),
        _rect(138, 32, 12, 3, "#6a4fa3"),
        _circle(170, 12, 6, "#fffdf4"),             # wall clock: 10 o'clock
        _circle(170, 12, 6, "none").replace(
            'fill="none"', 'fill="none" stroke="#14264d" stroke-width="1.4"'),
        _line(170, 12, 170, 7.5, "#14264d", 1.2),
        _line(170, 12, 166.5, 12, "#14264d", 1.2),
        _person(60, 40, 1.0, "#c0392b"),
        _person(74, 40, 1.0, "#1f5fa8"),
    ])


def scene_moebye():
    """Wedding venue at dusk under jets: lights, toppled tables, smoke."""
    return "".join([
        _rect(0, 0, 200, 48, "#e8a56b"),            # dusk sky
        _poly("0,32 50,16 100,32", "#5c7a4a"),      # hills
        _poly("100,32 150,18 200,32", "#4a6a3e"),
        _rect(0, 32, 200, 16, "#7a9a5a"),           # ground
        _rect(30, 24, 60, 10, "#fffdf4"),           # wedding venue
        _rect(30, 24, 60, 2, "#a31621"),
        _line(30, 26, 90, 26, "#d8b45a", 1.0),      # string lights
        _circle(40, 26, 1.2, "#d8b45a"),
        _circle(55, 26, 1.2, "#d8b45a"),
        _circle(70, 26, 1.2, "#d8b45a"),
        _circle(85, 26, 1.2, "#d8b45a"),
        _poly("100,34 116,34 108,26", "#c96a1e"),   # toppled table
        _rect(120, 30, 14, 3, "#fffdf4"),
        _poly("150,10 158,16 142,16", "#262626"),   # jets
        _poly("168,7 176,13 160,13", "#262626"),
        _ellipse(130, 12, 10, 4, "#8a8a8a"),        # smoke columns
        _ellipse(150, 9, 8, 3.5, "#8a8a8a"),
        _poly("182,34 190,34 186,24", "#1e8a4c"),   # wedding arch
        _circle(186, 23, 2, "#e8b98a"),
        _circle(184, 25, 1.4, "#fffdf4"),
        _circle(188, 25, 1.4, "#fffdf4"),
    ])


def scene_riyadh():
    """Riyadh at night: skyline, interceptor burst, tower, refinery fire."""
    return "".join([
        _rect(0, 0, 200, 48, "#14264d"),            # night sky
        _circle(180, 9, 3, "#d8b45a"),              # moon
        _rect(0, 26, 200, 22, "#0e1a36"),           # ground
        _rect(8, 18, 16, 12, "#2a3a5e"),            # skyline
        _rect(30, 12, 14, 18, "#2a3a5e"),
        _rect(52, 20, 18, 10, "#2a3a5e"),
        _rect(150, 16, 16, 14, "#2a3a5e"),
        _rect(172, 20, 18, 10, "#2a3a5e"),
        _rect(88, 8, 6, 22, "#3a4a6a"),             # control tower
        _rect(82, 6, 18, 4, "#3a4a6a"),
        _circle(91, 8, 1.6, "#d8b45a"),
        _star4(120, 12, 7, "#d8b45a"),              # interceptor burst
        _star4(132, 18, 4, "#fffdf4"),
        _path("M100,20 Q115,10 128,14", "none", "#fffdf4", 1.4),  # missile trail
        _poly("128,14 122,12 124,18", "#fffdf4"),
        _rect(60, 32, 22, 6, "#5c3a1a"),            # refinery flames
        _poly("64,32 68,24 72,32", "#c96a1e"),
        _poly("70,32 74,26 78,32", "#e8a56b"),
        _circle(40, 12, 2, "#d8b45a"),              # radar dish (detail)
        _line(40, 12, 36, 18, "#d8b45a", 1.4),
    ])


def scene_madrid():
    """Madrid square at dusk: ballot box, posters, crowd with flags."""
    return "".join([
        _rect(0, 0, 200, 48, "#e8c8a0"),            # dusk sky
        _rect(0, 30, 200, 18, "#c9b48a"),           # square
        _rect(8, 14, 34, 18, "#c96a1e"),            # buildings
        _rect(48, 18, 28, 14, "#a31621"),
        _rect(160, 12, 30, 20, "#1f5fa8"),
        _rect(14, 20, 8, 6, "#fffdf4"),
        _rect(56, 22, 7, 5, "#fffdf4"),
        _rect(168, 18, 8, 6, "#fffdf4"),
        _rect(88, 22, 26, 12, "#fffdf4"),           # ballot box
        _rect(88, 22, 26, 4, "#a31621"),
        _rect(88, 26, 26, 4, "#d8b45a"),
        _rect(98, 18, 6, 4, "#fffdf4"),             # ballot slip (detail)
        _rect(98, 18, 6, 4, "none").replace(
            'fill="none"', 'fill="none" stroke="#14264d" stroke-width="1"'),
        _person(70, 40, 1.0, "#c0392b"),
        _person(126, 40, 1.0, "#1f5fa8"),
        _person(140, 40, 1.0, "#1e8a4c"),
        _flag(70, 26, 8, 5, "#a31621"),
        _flag(140, 26, 8, 5, "#d8b45a"),
        _rect(120, 30, 10, 8, "#fffdf4"),           # poster
        _rect(120, 30, 10, 3, "#14264d"),
    ])


def scene_jerusalem():
    """Meeting room: long table, two chairs, flags, calendar marked 6 Dec."""
    return "".join([
        _rect(0, 0, 200, 48, "#d8cfb0"),            # wall
        _rect(0, 32, 200, 16, "#b8a888"),           # floor
        _rect(20, 26, 160, 6, "#6a4a2a"),           # long table
        _rect(20, 32, 4, 10, "#4a3220"),
        _rect(176, 32, 4, 10, "#4a3220"),
        _rect(44, 18, 14, 10, "#14264d"),           # chairs
        _rect(142, 18, 14, 10, "#14264d"),
        _person(51, 26, 1.1, "#1f5fa8"),
        _person(149, 26, 1.1, "#c0392b"),
        _flag(90, 8, 10, 6, "#fffdf4"),             # flags behind
        _flag(104, 8, 10, 6, "#1f5fa8"),
        _rect(160, 6, 16, 12, "#fffdf4"),           # calendar page
        _rect(160, 6, 16, 3, "#a31621"),
        _text(168, 15, 5, "#a31621", "6"),
        _rect(96, 28, 10, 3, "#fffdf4"),            # document on table
        _circle(100, 12, 2.5, "#d8b45a"),           # handshake detail
        _circle(104, 12, 2.5, "#e8b98a"),
    ])


def scene_taipei():
    """Taipei street: city hall, ballot boxes, Taipei 101 behind."""
    return "".join([
        _rect(0, 0, 200, 48, "#cfe0ea"),            # sky
        _rect(0, 30, 200, 18, "#b8c8b0"),           # street
        _rect(92, 4, 16, 28, "#2a4a6a"),            # Taipei 101
        _poly("92,4 108,4 100,-2", "#2a4a6a"),
        _rect(96, 10, 8, 3, "#d8b45a"),
        _rect(96, 18, 8, 3, "#d8b45a"),
        _rect(20, 20, 44, 12, "#fffdf4"),           # city hall
        _rect(20, 20, 44, 3, "#1e8a4c"),
        _rect(140, 22, 40, 10, "#e8e0c8"),
        _rect(140, 22, 40, 3, "#1f5fa8"),
        _rect(70, 26, 12, 8, "#fffdf4"),            # ballot boxes
        _rect(70, 26, 12, 2, "#14264d"),
        _rect(86, 26, 12, 8, "#fffdf4"),
        _rect(86, 26, 12, 2, "#14264d"),
        _rect(74, 21, 4, 5, "#fffdf4"),             # ballot paper (detail)
        _rect(74, 21, 4, 5, "none").replace(
            'fill="none"', 'fill="none" stroke="#14264d" stroke-width="0.9"'),
        _flag(28, 10, 9, 6, "#1e8a4c"),
        _flag(150, 12, 9, 6, "#1f5fa8"),
        _person(120, 40, 1.0, "#c0392b"),
        _person(132, 40, 1.0, "#6a4fa3"),
    ])


def scene_melbourne():
    """Parliament steps: columns, crowd, podium, green tram."""
    return "".join([
        _rect(0, 0, 200, 48, "#dfe8ee"),            # sky
        _rect(0, 34, 200, 14, "#b8b09a"),           # ground
        _rect(60, 8, 80, 8, "#e8e0c8"),             # parliament
        _rect(64, 16, 6, 16, "#fffdf4"),
        _rect(80, 16, 6, 16, "#fffdf4"),
        _rect(96, 16, 6, 16, "#fffdf4"),
        _rect(112, 16, 6, 16, "#fffdf4"),
        _rect(128, 16, 6, 16, "#fffdf4"),
        _rect(56, 32, 88, 3, "#e8e0c8"),            # steps
        _rect(52, 35, 96, 3, "#d8cfb0"),
        _rect(150, 26, 34, 8, "#1e8a4c"),           # tram
        _rect(150, 26, 34, 2, "#d8b45a"),
        _rect(154, 29, 6, 3, "#fffdf4"),
        _rect(164, 29, 6, 3, "#fffdf4"),
        _circle(158, 35, 2, "#262626"),
        _circle(176, 35, 2, "#262626"),
        _person(40, 40, 1.0, "#c0392b"),
        _person(52, 40, 1.0, "#1f5fa8"),
        _rect(100, 26, 4, 8, "#6a4a2a"),            # podium
        _person(102, 26, 1.0, "#a31621"),
        _rect(88, 30, 8, 6, "#fffdf4"),             # ballot box (detail)
        _rect(88, 30, 8, 2, "#14264d"),
    ])


def scene_entebbe():
    """Clinic room: nurse, vial, microscope, virus poster."""
    return "".join([
        _rect(0, 0, 200, 48, "#e8f0e0"),            # wall
        _rect(0, 34, 200, 14, "#c8b89a"),           # floor
        _rect(14, 10, 40, 24, "#fffdf4"),           # poster
        _rect(14, 10, 40, 4, "#1e8a4c"),
        _circle(34, 24, 8, "#1e8a4c"),              # virus shape
        _circle(28, 20, 2, "#1e8a4c"),
        _circle(40, 20, 2, "#1e8a4c"),
        _circle(28, 28, 2, "#1e8a4c"),
        _circle(40, 28, 2, "#1e8a4c"),
        _rect(70, 26, 60, 8, "#8a7a5a"),            # bench
        _rect(78, 18, 6, 8, "#d8d8d8"),             # microscope
        _rect(74, 16, 14, 2, "#5c5540"),
        _circle(81, 15, 2, "#1f5fa8"),
        _person(110, 34, 1.6, "#fffdf4"),           # nurse
        _rect(118, 20, 3, 10, "#c0392b"),           # syringe
        _rect(116, 18, 7, 3, "#c0392b"),
        _rect(140, 24, 5, 8, "#1f5fa8"),            # vial
        _rect(140, 22, 5, 2, "#d8b45a"),
        _rect(150, 28, 4, 6, "#fffdf4"),            # test tube (detail)
        _rect(150, 26, 4, 2, "#1e8a4c"),
        _rect(156, 28, 4, 6, "#fffdf4"),
        _rect(156, 26, 4, 2, "#1e8a4c"),
    ])


def scene_nizhyn():
    """Night sky over a town: drone swarm, air-defence flashes."""
    return "".join([
        _rect(0, 0, 200, 48, "#14264d"),            # night sky
        _circle(170, 8, 2.5, "#d8b45a"),            # moon
        _rect(0, 30, 200, 18, "#0e1a36"),           # ground
        _rect(10, 22, 30, 10, "#2a3a5e"),           # roofs
        _poly("10,22 25,12 40,22", "#2a3a5e"),
        _rect(60, 24, 34, 8, "#2a3a5e"),
        _poly("60,24 77,14 94,24", "#2a3a5e"),
        _rect(140, 20, 36, 12, "#2a3a5e"),
        _poly("140,20 158,10 176,20", "#2a3a5e"),
        _circle(50, 10, 1.6, "#fffdf4"),            # drone dots
        _circle(80, 7, 1.6, "#fffdf4"),
        _circle(110, 11, 1.6, "#fffdf4"),
        _circle(140, 8, 1.6, "#fffdf4"),
        _circle(65, 14, 1.4, "#fffdf4"),
        _circle(125, 14, 1.4, "#fffdf4"),
        _star4(95, 18, 5, "#e8a56b"),               # air-defence flashes
        _star4(150, 16, 4, "#e8a56b"),
        _poly("70,24 74,20 78,24", "#c96a1e"),      # damaged roof
        _circle(185, 12, 2, "#d8b45a"),             # radar dish (detail)
        _line(185, 12, 181, 18, "#d8b45a", 1.4),
    ])


def scene_london_dwp():
    """Office floor at night: dark screens, warning triangle, padlock."""
    return "".join([
        _rect(0, 0, 200, 48, "#2a2a3a"),            # office night
        _rect(0, 34, 200, 14, "#1a1a26"),           # floor
        _rect(16, 12, 30, 16, "#0e0e18"),           # screens
        _rect(54, 12, 30, 16, "#0e0e18"),
        _rect(92, 12, 30, 16, "#0e0e18"),
        _rect(130, 12, 30, 16, "#0e0e18"),
        _poly("31,16 36,26 26,26", "#a31621"),      # warning triangle
        _rect(30, 21, 2, 4, "#fffdf4"),
        _circle(31, 24.5, 0.9, "#fffdf4"),
        _poly("69,16 74,26 64,26", "#a31621"),
        _poly("107,16 112,26 102,26", "#a31621"),
        _poly("145,16 150,26 140,26", "#a31621"),
        _rect(16, 28, 30, 2, "#5c5540"),            # desks
        _rect(54, 28, 30, 2, "#5c5540"),
        _rect(92, 28, 30, 2, "#5c5540"),
        _rect(130, 28, 30, 2, "#5c5540"),
        _person(48, 40, 1.0, "#c0392b"),
        _person(128, 40, 1.0, "#1f5fa8"),
        _rect(170, 30, 10, 8, "#d8b45a"),           # padlock
        _circle(175, 34, 2.5, "#14264d"),
        _rect(172, 26, 6, 5, "none").replace(
            'fill="none"', 'fill="none" stroke="#d8b45a" stroke-width="1.6"'),
        _rect(180, 36, 8, 5, "#fffdf4"),            # pension book (detail)
        _rect(180, 36, 8, 1.5, "#a31621"),
    ])


def scene_tirana():
    """Tirana square: crowd, banners, water cannon arc, tear-gas cloud."""
    return "".join([
        _rect(0, 0, 200, 48, "#d8e8f0"),            # sky
        _rect(0, 32, 200, 16, "#b8b09a"),           # square
        _rect(8, 16, 26, 16, "#c96a1e"),            # buildings
        _rect(166, 14, 26, 18, "#1f5fa8"),
        _path("M170,30 Q150,14 128,22", "none", "#1f5fa8", 2.4),  # water arc
        _circle(128, 22, 2.5, "#1f5fa8"),
        _circle(132, 24, 2, "#1f5fa8"),
        _rect(168, 28, 14, 6, "#a31621"),           # water cannon truck
        _circle(172, 35, 2.5, "#262626"),
        _circle(180, 35, 2.5, "#262626"),
        _ellipse(60, 14, 16, 5, "#e8e8e8"),         # tear-gas cloud
        _ellipse(74, 16, 10, 4, "#e8e8e8"),
        _person(50, 40, 1.0, "#c0392b"),
        _person(64, 40, 1.0, "#1f5fa8"),
        _person(78, 40, 1.0, "#1e8a4c"),
        _person(92, 40, 1.0, "#6a4fa3"),
        _rect(46, 24, 16, 8, "#fffdf4"),            # banner
        _rect(46, 24, 16, 2, "#a31621"),
        _circle(110, 22, 2.5, "#d8b45a"),           # student cap (detail)
        _rect(107, 24, 6, 1.6, "#262626"),
    ])


def scene_pyongyang():
    """Dark control room: glowing screens, coin symbols, red arrows."""
    return "".join([
        _rect(0, 0, 200, 48, "#1a1a2e"),            # dark room
        _rect(0, 34, 200, 14, "#101018"),           # floor
        _rect(20, 8, 46, 18, "#0e2a4a"),            # screens
        _rect(76, 8, 46, 18, "#0e2a4a"),
        _rect(132, 8, 46, 18, "#0e2a4a"),
        _circle(43, 17, 5, "#d8b45a"),              # coin symbols
        _text(43, 19, 7, "#1a1a2e", "B"),
        _circle(99, 17, 5, "#d8b45a"),
        _text(99, 19, 7, "#1a1a2e", "B"),
        _circle(155, 17, 5, "#d8b45a"),
        _text(155, 19, 7, "#1a1a2e", "B"),
        _path("M30,40 L70,32 L110,38", "none", "#a31621", 1.6),  # red arrows
        _poly("110,38 102,34 104,42", "#a31621"),
        _path("M120,40 L160,30", "none", "#a31621", 1.6),
        _poly("160,30 152,28 156,36", "#a31621"),
        _person(88, 40, 1.3, "#262626"),            # hooded figure
        _circle(88, 26, 3.4, "#262626"),
        _circle(185, 32, 4, "#d8b45a"),             # gold coin (detail)
        _text(185, 34.5, 5, "#1a1a2e", "B"),
    ])


def scene_la():
    """Los Angeles coast at dusk: cracked road, palms, banking plane."""
    return "".join([
        _rect(0, 0, 200, 48, "#e8a56b"),            # dusk sky
        _rect(0, 26, 200, 22, "#2a6a8a"),           # ocean
        _waves(30, "#e8f0e0"),
        _waves(38, "#e8f0e0"),
        _rect(0, 40, 200, 8, "#8a7a5a"),            # cracked road
        _path("M40,40 L52,44 L46,48", "none", "#262626", 1.2),  # crack
        _path("M140,40 L150,44 L146,48", "none", "#262626", 1.2),
        _rect(24, 14, 3, 26, "#5c4a2a"),            # palm trees
        _poly("25,14 14,20 25,18", "#1e8a4c"),
        _poly("25,14 36,20 25,18", "#1e8a4c"),
        _rect(160, 16, 3, 24, "#5c4a2a"),
        _poly("161,16 150,22 161,20", "#1e8a4c"),
        _poly("161,16 172,22 161,20", "#1e8a4c"),
        _poly("90,10 108,14 90,16", "#fffdf4"),      # banking plane
        _poly("98,14 102,20 104,14", "#fffdf4"),
        _poly("60,34 66,36 60,38", "#fffdf4"),       # seismograph (detail)
        _path("M60,36 L70,36 L74,30 L78,40 L82,36 L92,36",
              "none", "#a31621", 1.4),
    ])


SCENE_SVG = {
    1: scene_kunar, 2: scene_moebye, 3: scene_riyadh,
    4: scene_madrid, 5: scene_jerusalem, 6: scene_taipei,
    7: scene_melbourne, 8: scene_entebbe, 9: scene_nizhyn,
    10: scene_london_dwp, 11: scene_tirana, 12: scene_pyongyang,
    13: scene_la,
}
