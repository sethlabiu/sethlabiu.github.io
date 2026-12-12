"""Make 16:9 title cards for SETH Lab projects.

Usage: pip install cairocffi pillow, add a line to CARDS, then run:
    python scripts/make-project-cards.py images/projects
Each card is saved as images/projects/<project-file-name>.jpg.
"""
import math, sys
import cairocffi as cairo
from PIL import Image

W, H = 1280, 720
NAVY = (0x25/255, 0x4D/255, 0x87/255)
TEAL = (0x2F/255, 0x7F/255, 0x93/255)
SLATE = (0x2B/255, 0x3A/255, 0x55/255)
MINT = (0xDA/255, 0xF1/255, 0xF0/255)

CARDS = [
    ("co-designing-vr-for-emotional-understanding", NAVY, "Participatory Design",
     "Co-Designing VR for Emotional Understanding", "VR  ·  Children  ·  Empathy"),
    ("designing-vr-experiences-for-children", SLATE, "Systematic Literature Review",
     "Designing VR Experiences for Children", "PRISMA  ·  ACM DL  ·  IEEE Xplore"),
    ("empa-vrify", TEAL, "NSF RITEL",
     "EMPA-VRify", "Empathy assessment for K-12 learners through AI and VR"),
    ("empathetic-design", SLATE, "Literature Review",
     "Empathetic Design", "Definitions  ·  Methods  ·  Frameworks"),
    ("empathic-llm-for-everyday-conversation", NAVY, "Human-AI Interaction",
     "Empathic LLM for Everyday Conversation", "Large language models  ·  Empathy  ·  Support"),
    ("joybox", TEAL, "NSF Foundry",
     "JoyBox", "Ethical AI game creation toolbox for ADHD youth"),
    ("role-play-empathy-assessment", NAVY, "Assessment Design",
     "Role-Play Empathy Assessment", "KEDS  ·  Middle school  ·  Role-play"),
    ("sel-baseline", SLATE, "Interview Study",
     "SEL Baseline", "Social-emotional learning in middle schools"),
    ("vr-emotion-recognition", TEAL, "Affective Computing",
     "VR Emotion Recognition", "Meta Quest Pro  ·  Facial and eye tracking"),
    ("vr-empathy-games-for-rehabilitation", NAVY, "VR for Rehabilitation",
     "VR Empathy Games for Rehabilitation", "Reintegration  ·  Stigma  ·  VR games"),
]


def wrap(ctx, text, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if ctx.text_extents(t)[4] <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def card(slug, bg, label, title, sub, out_dir):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(s)
    c.set_source_rgb(*bg); c.paint()

    # Motif: overlapping rings in the right corner (two people, echoing the lab's banner)
    c.set_line_width(26)
    for cx, cy, r, a in [(1090, 600, 250, 0.10), (1230, 520, 210, 0.08), (1140, 140, 110, 0.06)]:
        c.set_source_rgba(*MINT, a); c.arc(cx, cy, r, 0, 2 * math.pi); c.stroke()

    left, maxw = 88, 900
    # Label pill
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(24)
    lt = label.upper()
    ext = c.text_extents(lt)
    pw, ph = ext[4] + 36, 46
    c.set_source_rgba(*MINT, 0.16)
    r = ph / 2
    x0, y0 = left, 88
    c.new_sub_path(); c.arc(x0 + pw - r, y0 + r, r, -math.pi / 2, math.pi / 2)
    c.arc(x0 + r, y0 + r, r, math.pi / 2, 3 * math.pi / 2); c.close_path(); c.fill()
    c.set_source_rgb(*MINT); c.move_to(x0 + 18, y0 + 32); c.show_text(lt)

    # Title and subtitle: shrink the title until both fit above the footer
    size = 80
    while True:
        c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        c.set_font_size(size)
        lines = wrap(c, title, maxw)
        c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        c.set_font_size(32)
        sublines = wrap(c, sub, maxw)
        bottom = 215 + size + (len(lines) - 1) * size * 1.12 + 24 + 32 + (len(sublines) - 1) * 42
        if bottom <= H - 130 or size <= 48:
            break
        size -= 4
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)
    y = 215 + size
    c.set_source_rgb(1, 1, 1)
    for ln in lines:
        c.move_to(left, y); c.show_text(ln); y += size * 1.12
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(32)
    c.set_source_rgba(*MINT, 0.92)
    sy = y - size * 1.12 + 24 + 32 + 10
    for ln in sublines:
        c.move_to(left, sy); c.show_text(ln); sy += 42

    # Footer mark
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(24); c.set_source_rgba(*MINT, 0.75)
    c.move_to(left, H - 70); c.show_text("SETH LAB")

    png = f"/tmp/card-{slug}.png"
    s.write_to_png(png)
    Image.open(png).convert("RGB").save(f"{out_dir}/{slug}.jpg", "JPEG", quality=88)


if __name__ == "__main__":
    out = sys.argv[1]
    for args in CARDS:
        card(*args, out)
    print("done", len(CARDS))
