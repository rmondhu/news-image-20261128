#!/usr/bin/env python3
"""Turn Natural Earth country outlines into a compact land.svg.

Fresh for news-image-20261127. Input is tools/countries.geo.json
(180 countries, johan/world.geo.json). Every ring is projected
equirectangular — longitude -180..180 maps to x 0..984, latitude
75..-52 maps to y 0..144 — then thinned with an iterative
Douglas-Peucker pass (tolerance about 0.45 degrees). Antarctica is
left out: it would eat a third of the strip for no story. The output
is one <path> per ring, written to tools/land.svg, and gen_entry.py
embeds it verbatim inside the map panel.

Usage: python3 tools/gen_map.py
"""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_PATH = os.path.join(HERE, "countries.geo.json")
DST_PATH = os.path.join(HERE, "land.svg")

CANVAS_W, CANVAS_H = 984, 144
LON_LO, LON_HI = -180.0, 180.0
LAT_HI, LAT_LO = 75.0, -52.0
EPSILON = 0.45
LEAVE_OUT = {"Antarctica"}


def lonlat_to_xy(lon, lat):
    """Equirectangular projection onto the map panel."""
    px = (lon - LON_LO) / (LON_HI - LON_LO) * CANVAS_W
    py = (LAT_HI - lat) / (LAT_HI - LAT_LO) * CANVAS_H
    return px, py


def _distance_to_segment(px, py, ax, ay, bx, by):
    """Perpendicular distance from point P to segment AB (degrees)."""
    dx, dy = bx - ax, by - ay
    length_sq = dx * dx + dy * dy
    if length_sq == 0.0:
        return math.hypot(px - ax, py - ay)
    frac = ((px - ax) * dx + (py - ay) * dy) / length_sq
    frac = 0.0 if frac < 0.0 else (1.0 if frac > 1.0 else frac)
    return math.hypot(px - (ax + frac * dx), py - (ay + frac * dy))


def thin(points, tol):
    """Douglas-Peucker thinning, iterative so long rings stay cheap."""
    if len(points) < 3:
        return list(points)
    kept = [False] * len(points)
    kept[0] = kept[-1] = True
    todo = [(0, len(points) - 1)]
    while todo:
        start, end = todo.pop()
        ax, ay = points[start]
        bx, by = points[end]
        far, far_at = 0.0, -1
        for idx in range(start + 1, end):
            dist = _distance_to_segment(
                points[idx][0], points[idx][1], ax, ay, bx, by)
            if dist > far:
                far, far_at = dist, idx
        if far > tol and far_at > 0:
            kept[far_at] = True
            todo.append((start, far_at))
            todo.append((far_at, end))
    return [pt for pt, keep in zip(points, kept) if keep]


def ring_to_path(ring):
    """One closed ring of lon/lat pairs -> one SVG path string."""
    projected = [lonlat_to_xy(lon, lat) for lon, lat in ring]
    thinned = thin(projected, EPSILON)
    if len(thinned) < 3:
        return None
    moves = ["M%.1f,%.1f" % thinned[0]]
    moves += ["L%.1f,%.1f" % (x, y) for x, y in thinned[1:]]
    return "".join(moves) + "Z"


def main():
    with open(SRC_PATH, encoding="utf-8") as fh:
        geo = json.load(fh)
    paths = []
    countries = 0
    for feature in geo["features"]:
        name = feature["properties"]["name"]
        if name in LEAVE_OUT:
            continue
        countries += 1
        geom = feature["geometry"]
        if geom["type"] == "Polygon":
            rings = geom["coordinates"]
        elif geom["type"] == "MultiPolygon":
            rings = [ring for poly in geom["coordinates"] for ring in poly]
        else:
            continue
        for ring in rings:
            path = ring_to_path(ring)
            if path:
                paths.append(path)
    svg = "".join(
        '<path d="%s"/>' % p for p in paths)
    with open(DST_PATH, "w", encoding="utf-8") as fh:
        fh.write(svg)
    print("countries: %d, paths: %d, bytes: %d"
          % (countries, len(paths), len(svg)))


if __name__ == "__main__":
    main()
