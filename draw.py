#!/usr/bin/env python3
"""Draw the 28 November 2026 world-news infographic (1024x1024 PNG).

Layout: a dark-navy header with a gold rule and the day named in full,
then six story panels in a 2 x 3 grid, each with a coloured tag, a
headline, two lines of copy and a small icon drawn in code. Footer names
the sources. Deterministic: same bytes every run.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (13, 27, 46)          # deep navy
PANEL = (24, 44, 68)       # panel navy
PANEL_EDGE = (52, 84, 120)
GOLD = (245, 197, 66)
WHITE = (245, 247, 250)
SOFT = (196, 209, 224)     # body grey-blue
MUTED = (140, 160, 184)

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


F_KICK = font(FONTB, 25)
F_TITLE = font(FONTB, 54)
F_DATE = font(FONTB, 33)
F_TAG = font(FONTB, 19)
F_HEAD = font(FONTB, 27)
F_BODY = font(FONT, 21)
F_FOOT = font(FONT, 19)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# ---------- header ----------
d.rectangle([0, 0, W, 172], fill=(10, 20, 36))
d.rectangle([0, 172, W, 178], fill=GOLD)
d.text((36, 26), "THE WORLD IN ONE PICTURE", font=F_KICK, fill=GOLD)
d.text((36, 58), "Saturday 28 November 2026", font=F_TITLE, fill=WHITE)
d.text((36, 128), "Six stories that defined the day",
       font=F_DATE, fill=SOFT)
# gold globe mark top-right
cx, cy, r = 955, 84, 32
d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GOLD, width=4)
d.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=GOLD, width=3)
d.line([cx - r, cy, cx + r, cy], fill=GOLD, width=3)
d.line([cx - r + 12, cy - r + 20, cx + r - 12, cy - r + 20], fill=GOLD, width=2)
d.line([cx - r + 12, cy + r - 20, cx + r - 12, cy + r - 20], fill=GOLD, width=2)

# ---------- story panels ----------
# (tag, tag colour, headline, body, icon kind)
STORIES = [
    ("AFGHANISTAN · DISASTER", (224, 84, 60),
     "Blast beside a school\nkills 7 pupils",
     "An explosives depot blew up next to a middle school in Kunar; up to 99 people were hurt.",
     "burst"),
    ("TAIWAN · ELECTION", (66, 160, 220),
     "Taiwan votes as China\nsends warplanes",
     "Mayors picked in 22 cities and counties, plus a vote on restarting nuclear power.",
     "ballot"),
    ("KENYA · JUSTICE", (150, 110, 220),
     "Cult leader guilty\nover 123 deaths",
     "Paul Mackenzie told followers to fast to death in Shakahola forest.",
     "gavel"),
    ("UKRAINE WAR · DRONES", (240, 140, 40),
     "Russia claims record\n1,246 drones downed",
     "Moscow says 400+ were headed for the capital. Kyiv offers a Black Sea ceasefire.",
     "drone"),
    ("UGANDA · HEALTH", (60, 190, 130),
     "Africa's first mRNA\nEbola vaccine trial",
     "Uganda starts testing Moderna's shot in 224 volunteers, children aged 1+.",
     "syringe"),
    ("SPORT · FOOTBALL", (240, 200, 40),
     "Columbus stun\nMessi's Miami",
     "Rodríguez's 92nd-minute goal seals a 1–0 win and sweeps the champions out.",
     "ball"),
]


def wrap_px(text, fnt, max_px):
    """Greedy word wrap to a pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if fnt.getlength(trial) <= max_px:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

MX, MY = 30, 196          # grid origin
PW, PH = 472, 248         # panel size
GX, GY = 20, 18           # gaps


def draw_icon(kind, x, y, s, col):
    """Small pictogram inside a panel, drawn in code. (x, y) = top-left, s = size."""
    if kind == "burst":  # explosion starburst
        import math
        cx0, cy0 = x + s // 2, y + s // 2
        pts = []
        for i in range(16):
            ang = i * math.pi / 8
            rr = s // 2 if i % 2 == 0 else s // 5
            pts.append((cx0 + rr * math.cos(ang), cy0 + rr * math.sin(ang)))
        d.polygon(pts, fill=col)
        d.ellipse([cx0 - 9, cy0 - 9, cx0 + 9, cy0 + 9], fill=BG)
    elif kind == "ballot":  # ballot box with tick
        d.rectangle([x + 4, y + s // 3, x + s - 4, y + s - 4], outline=col, width=5)
        d.rectangle([x, y + s // 3 - 10, x + s, y + s // 3 + 2], fill=col)
        d.line([x + 12, y + s // 2 + 8, x + s // 2 - 2, y + s - 16], fill=col, width=6)
        d.line([x + s // 2 - 2, y + s - 16, x + s - 12, y + s // 3 + 12], fill=col, width=6)
    elif kind == "gavel":  # judge's gavel
        d.line([x + 8, y + s - 12, x + s - 8, y + 12], fill=col, width=7)
        d.rectangle([x + s // 2 - 4, y + 2, x + s - 2, y + s // 3], fill=col)
        d.rectangle([x + 6, y + s - 18, x + s - 6, y + s - 8], fill=col)
    elif kind == "drone":  # quadcopter
        d.ellipse([x, y, x + 16, y + 16], outline=col, width=4)
        d.ellipse([x + s - 16, y, x + s, y + 16], outline=col, width=4)
        d.ellipse([x, y + s - 16, x + 16, y + s], outline=col, width=4)
        d.ellipse([x + s - 16, y + s - 16, x + s, y + s], outline=col, width=4)
        d.line([x + 8, y + 8, x + s - 8, y + s - 8], fill=col, width=4)
        d.line([x + s - 8, y + 8, x + 8, y + s - 8], fill=col, width=4)
        d.ellipse([x + s // 2 - 9, y + s // 2 - 9, x + s // 2 + 9, y + s // 2 + 9],
                  fill=col)
    elif kind == "syringe":  # syringe
        d.line([x + 6, y + s - 6, x + s // 2, y + s // 2], fill=col, width=6)
        d.line([x + s // 2, y + s // 2, x + s - 8, y + 8], fill=col, width=9)
        d.line([x + s - 8, y + 8, x + s - 2, y + 2], fill=col, width=4)
        d.line([x + s // 2 - 8, y + s // 2 + 12, x + s // 2 + 12, y + s // 2 - 8],
               fill=col, width=5)
    elif kind == "ball":  # football
        cx0, cy0, r = x + s // 2, y + s // 2, s // 2 - 2
        d.ellipse([cx0 - r, cy0 - r, cx0 + r, cy0 + r], outline=col, width=4)
        d.polygon([(cx0, cy0 - 12), (cx0 + 11, cy0 - 4), (cx0 + 7, cy0 + 10),
                   (cx0 - 7, cy0 + 10), (cx0 - 11, cy0 - 4)], fill=col)
        for px, py in [(cx0, cy0 - r), (cx0 + r, cy0), (cx0 - r, cy0),
                       (cx0 + r // 2, cy0 + r - 4), (cx0 - r // 2, cy0 + r - 4)]:
            d.line([cx0, cy0, px, py], fill=col, width=3)


for i, (tag, tcol, head, body, icon) in enumerate(STORIES):
    col, row = i % 2, i // 2
    x0 = MX + col * (PW + GX)
    y0 = MY + row * (PH + GY)
    # panel body + coloured top bar
    d.rounded_rectangle([x0, y0, x0 + PW, y0 + PH], radius=14, fill=PANEL,
                        outline=PANEL_EDGE, width=2)
    d.rounded_rectangle([x0, y0, x0 + PW, y0 + 8], radius=7, fill=tcol)
    # tag
    d.text((x0 + 20, y0 + 22), tag, font=F_TAG, fill=tcol)
    # headline (two lines, given)
    d.multiline_text((x0 + 20, y0 + 50), head, font=F_HEAD, fill=WHITE,
                     spacing=4)
    # body (wrapped to stay clear of the icon at bottom-right)
    blines = wrap_px(body, F_BODY, 348)
    d.multiline_text((x0 + 20, y0 + 128), "\n".join(blines), font=F_BODY,
                     fill=SOFT, spacing=5)
    # icon bottom-right
    draw_icon(icon, x0 + PW - 88, y0 + PH - 88, 68, tcol)

# ---------- footer ----------
fy = H - 44
d.text((36, fy), "Sources: AP · Reuters · MLS · Uganda Virus Research Institute",
       font=F_FOOT, fill=MUTED)
d.text((W - 36, fy), "28 Nov 2026", font=F_FOOT, fill=MUTED, anchor="ra")

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
