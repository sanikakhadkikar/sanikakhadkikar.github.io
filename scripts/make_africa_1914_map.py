"""Draw the newsprint-style map of Africa in 1914 for the Ethiopia post.

Usage: python scripts/make_africa_1914_map.py ne_110m_admin_0_countries.geojson
Boundaries: Natural Earth 1:110m (public domain), modern borders used for simplicity.
"""
import json
import math
import sys
from pathlib import Path

out = Path(__file__).resolve().parent.parent / "content/caricature/ethiopia/africa-1914.svg"
countries = json.load(open(sys.argv[1]))["features"]
ink, paper, red, grey, water = "#1b1a17", "#f4efe4", "#c8102e", "#cfc6b4", "#dfe3e0"

lon_min, lon_max, lat_min, lat_max = -20, 55, -36, 38
W = 700
k = math.cos(math.radians(5))
s = W / ((lon_max - lon_min) * k)
H = round((lat_max - lat_min) * s)


def xy(lon, lat):
    return (lon - lon_min) * k * s, (lat_max - lat) * s


def path(geom):
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    return "".join("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in (xy(*p) for p in ring)) + "Z" for poly in polys for ring in poly)


free = {"ETH": "ETHIOPIA", "LBR": "LIBERIA"}
b = [f'<svg class="nc-map" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
     f'aria-label="Map of Africa in 1914, where every country except Ethiopia and Liberia was ruled by a European power">',
     f'<rect width="{W}" height="{H}" fill="{water}"/>']
for f in countries:
    p = f["properties"]
    if p["CONTINENT"] != "Africa" and p["ADM0_A3"] not in ("ESP", "PRT", "ITA", "FRA", "GRC", "TUR", "SAU", "YEM", "OMN", "ISR", "JOR", "SYR", "IRQ", "PSX"):
        continue
    if p["CONTINENT"] != "Africa":
        b.append(f'<path d="{path(f["geometry"])}" fill="{paper}" stroke="{grey}" stroke-width=".6"/>')
        continue
    fill = red if p["ADM0_A3"] in free else grey
    b.append(f'<path d="{path(f["geometry"])}" fill="{fill}" stroke="{paper}" stroke-width=".8"/>')
x, y = xy(47, -1)
b.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="middle" class="nc-map-country">ETHIOPIA</text>')
x2, y2 = xy(44, 7)
b.append(f'<line x1="{x2:.0f}" y1="{y2:.0f}" x2="{x - 10:.0f}" y2="{y - 14:.0f}" stroke="{ink}" stroke-width="1"/>')
x, y = xy(-9.4, 6.4)
b.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x - 30:.0f}" y2="{y + 40:.0f}" stroke="{ink}" stroke-width="1"/>')
b.append(f'<text x="{x - 34:.0f}" y="{y + 56:.0f}" text-anchor="middle" class="nc-map-country">LIBERIA</text>')
x, y = xy(20, 12)
b.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="middle" class="nc-map-place">ruled by a European power</text>')
b.append(f'<rect width="{W}" height="{H}" fill="none" stroke="{ink}" stroke-width="3"/>')
b.append("</svg>")
out.write_text("\n".join(b))
print(out, W, H)
