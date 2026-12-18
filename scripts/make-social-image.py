"""Build images/og-image.png (1200x630 link preview) in the SETH Lab brand style.
Fonts: Sora (headings) and Inter (body), per the Figma brand system.
Run: python3 scripts/make-social-image.py
"""
import io, math
from pathlib import Path
import cairocffi as cairo, cairosvg
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
W, H = 1200, 630
hexrgb = lambda h: tuple(int(h[i:i+2], 16) / 255 for i in (1, 3, 5))
NAVY, SLATE, MINT = hexrgb("#254E8A"), hexrgb("#5A6B85"), "#DAF0EE"

base = Image.new("RGB", (W, H), MINT)
ban = Image.open(ROOT / "images/banner.png").convert("RGBA")
bw = 900; ban = ban.resize((bw, int(ban.height * bw / ban.width)), Image.LANCZOS)
base.paste(ban, ((W - bw) // 2, 14), ban)
logo = Image.open(io.BytesIO(cairosvg.svg2png(url=str(ROOT / "images/logo/seth-lab-horizontal-navy.svg"), output_width=440))).convert("RGBA")
base.paste(logo, ((W - logo.width) // 2, 330), logo)

s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
def center(text, font, size, y, rgb, weight=cairo.FONT_WEIGHT_NORMAL):
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, weight); c.set_font_size(size)
    w = c.text_extents(text)[4]; c.set_source_rgb(*rgb); c.move_to((W - w) / 2, y); c.show_text(text)
y0 = 330 + logo.height
center("Studying Empathy, Technology, and (little) Humans", "Sora", 30, y0 + 58, NAVY, cairo.FONT_WEIGHT_BOLD)
center("Indiana University Indianapolis", "Inter", 24, y0 + 98, SLATE)
c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(22)
t = "sethlabiu.github.io"; tw = c.text_extents(t)[4]; pw, ph = tw + 40, 40; x0 = (W - pw) / 2; py = y0 + 118; r = ph / 2
c.set_source_rgb(*NAVY); c.new_sub_path()
c.arc(x0 + pw - r, py + r, r, -math.pi / 2, math.pi / 2); c.arc(x0 + r, py + r, r, math.pi / 2, 3 * math.pi / 2); c.close_path(); c.fill()
c.set_source_rgb(1, 1, 1); c.move_to(x0 + 20, py + 27); c.show_text(t)
buf = io.BytesIO(); s.write_to_png(buf); buf.seek(0)
ov = Image.open(buf).convert("RGBA"); base.paste(ov, (0, 0), ov)
base.quantize(colors=128, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG).save(ROOT / "images/og-image.png")
print("done")
