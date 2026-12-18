"""Build SETH Lab logo files from the Figma export of the Logo component set.

Source: images/logo/source/seth-logo-set.svg (Figma file "Seth Lab logo designs",
Brand System page, Components > Logo, exported as SVG).
Run: python3 scripts/make-logo-assets.py
"""
import re, io
from pathlib import Path
import cairosvg
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = (ROOT / "images/logo/source/seth-logo-set.svg").read_text()
OUT = ROOT / "images/logo"
NAVY, FROST = "#254E8A", "#F4FCFF"

paths = re.findall(r"<path[^>]*/>", SRC)

# Variant -> (path indexes, bounding box x0, y0, x1, y1 incl. stroke) in the set's coordinates.
VARIANTS = {
    "seth-lab-stacked-navy":    (range(0, 7),   72, 72, 463, 368),
    "seth-lab-stacked-white":   (range(7, 14),  527, 72, 917, 368),
    "seth-lab-horizontal-navy": (range(14, 21), 981, 134, 1893, 313),
    "seth-lab-horizontal-white":(range(21, 28), 72, 448, 983, 627),
    "lab-navy":                 (range(28, 31), 1063, 451, 1464, 623),
    "lab-white":                (range(31, 34), 1543, 451, 1944, 623),
    "mark-navy":                ([34], 80, 707, 461, 884),
    "mark-white":               ([35], 540, 707, 921, 884),
}

def svg(view, body, w=None, h=None):
    x0, y0, vw, vh = view
    size = f' width="{w}" height="{h}"' if w else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:g} {y0:g} {vw:g} {vh:g}"{size} fill="none">'
            + "".join(body) + "</svg>\n")

for name, (idx, x0, y0, x1, y1) in VARIANTS.items():
    (OUT / f"{name}.svg").write_text(svg((x0, y0, x1 - x0, y1 - y0), [paths[i] for i in idx]))

def icon(idx, x0, y0, x1, y1, fill_from, fill_to, scale=0.74):
    """Rounded navy square with the white outline mark centred, like the Figma 'Icon / Dark' tiles."""
    w, h = x1 - x0, y1 - y0
    side = w / scale
    ox, oy = x0 - (side - w) / 2, y0 - (side - h) / 2
    bg = f'<rect x="{ox:g}" y="{oy:g}" width="{side:g}" height="{side:g}" rx="{side*0.22:g}" fill="{NAVY}"/>'
    return svg((ox, oy, side, side), [bg] + [paths[i].replace(fill_from, fill_to) for i in idx])

lab_icon = icon(range(31, 34), 1543, 451, 1944, 623, FROST, "#FFFFFF")
mark_icon = icon([35], 540, 707, 921, 884, FROST, "#FFFFFF", scale=0.72)
(OUT / "seth-lab-icon.svg").write_text(lab_icon)
(ROOT / "images/favicon.svg").write_text(mark_icon)

def png(svg_text, size):
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg_text.encode(), output_width=size, output_height=size))).convert("RGBA")

png(lab_icon, 180).save(ROOT / "images/apple-touch-icon-180x180.png")
for n in (192, 512):
    png(lab_icon, n).save(ROOT / f"images/favicon-{n}x{n}.png")
png(mark_icon, 48).save(ROOT / "images/favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
print("done")
