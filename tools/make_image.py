#!/usr/bin/env python3
"""Draw the news-image-20261127 entry: a one-page newspaper front page that
sums up the world's news of Friday 27 November 2026 in a single 1024x1024
image. Pure Pillow, deterministic, no network, no wall clock.

Run:  python3 tools/make_image.py   (writes entry.png next to main.ts)
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

PAPER = (246, 240, 223)
INK = (17, 17, 17)
RED = (163, 31, 22)
GREY = (90, 86, 76)
RULE = (17, 17, 17)

W, H = 1024, 1024


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(d, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def centered(d, y, text, fnt, fill=INK, x0=0, x1=W):
    w = d.textlength(text, font=fnt)
    d.text(((x0 + x1 - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def rule(d, y, x0=36, x1=988, width=2, fill=RULE):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


def starburst(d, cx, cy, r1, r2, n, fill):
    import math
    pts = []
    for i in range(n * 2):
        r = r1 if i % 2 == 0 else r2
        a = math.pi * i / n - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=fill)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def fit_centered(d, y, text, name, size, max_w, fill=INK, x0=0, x1=W):
    fnt = font(name, size)
    while d.textlength(text, font=fnt) > max_w and size > 20:
        size -= 2
        fnt = font(name, size)
    return centered(d, y, text, fnt, fill=fill, x0=x0, x1=x1), size


# --- frame ---------------------------------------------------------------
d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)
d.rectangle([18, 18, W - 19, H - 19], outline=INK, width=1)

# --- masthead ------------------------------------------------------------
centered(d, 34, "THE WORLD", SERIF_B(96))
rule(d, 148, width=3)
rule(d, 154, width=1)
centered(d, 164, "FRIDAY, 27 NOVEMBER 2026  \u2022  THE DAY'S NEWS IN ONE IMAGE",
         SANS_B(21))
rule(d, 196, width=3)

# --- lead story ----------------------------------------------------------
centered(d, 210, "LEAD STORY  \u2022  THE GULF", SANS_B(20), fill=RED)
_, _sz = fit_centered(d, 238, "DRONE STRIKE IN KUWAIT", "DejaVuSerif-Bold.ttf", 64, 952)
fit_centered(d, 306, "KILLS TWO ITALIANS", "DejaVuSerif-Bold.ttf", 64, 952)
sub = ("Italy blames Iran for the attack on a manufacturing plant; "
       "Tehran denies any role as Gulf tensions flare.")
lines = wrap(d, sub, SANS(23), 880)
y = 386
for ln in lines:
    y = centered(d, y, ln, SANS(23), fill=(40, 40, 40)) + 2

# --- lead illustration: refinery at dusk, drone overhead, blast --------
PX0, PY0, PX1, PY1 = 36, 452, 988, 640
for yy in range(PY0, PY1):
    t = (yy - PY0) / (PY1 - PY0)
    top = (43, 58, 86)
    bot = (232, 122, 48)
    c = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
    d.line([(PX0, yy), (PX1, yy)], fill=c)
# sun low on the horizon
d.ellipse([PX0 + 60, PY0 + 96, PX0 + 132, PY0 + 168], fill=(255, 214, 130))
# plant silhouette
d.rectangle([PX0, PY1 - 62, PX1, PY1], fill=(22, 20, 18))
d.rectangle([PX0 + 120, PY1 - 118, PX0 + 300, PY1 - 62], fill=(22, 20, 18))
d.rectangle([PX0 + 330, PY1 - 96, PX0 + 470, PY1 - 62], fill=(22, 20, 18))
for cx in (PX0 + 150, PX0 + 200, PX0 + 250):
    d.rectangle([cx - 7, PY1 - 158, cx + 7, PY1 - 62], fill=(22, 20, 18))
d.rectangle([PX0 + 560, PY1 - 132, PX0 + 580, PY1 - 62], fill=(22, 20, 18))
d.ellipse([PX0 + 552, PY1 - 146, PX0 + 588, PY1 - 128], fill=(255, 176, 66))
for cx in (PX0 + 660, PX0 + 760, PX0 + 860):
    d.ellipse([cx - 34, PY1 - 108, cx + 34, PY1 - 62], fill=(22, 20, 18))
    d.rectangle([cx - 34, PY1 - 96, cx + 34, PY1 - 62], fill=(22, 20, 18))
# explosion burst over the plant
starburst(d, PX0 + 420, PY1 - 108, 66, 26, 12, (255, 196, 66))
starburst(d, PX0 + 420, PY1 - 108, 44, 18, 12, (255, 110, 30))
d.ellipse([PX0 + 396, PY1 - 132, PX0 + 444, PY1 - 84], fill=(255, 236, 170))
# smoke
for sx, sy, sr in ((PX0 + 350, PY1 - 160, 26), (PX0 + 392, PY1 - 176, 32),
                   (PX0 + 440, PY1 - 158, 24)):
    d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 110, 100))
# quadcopter drone, top right
dx, dy = PX0 + 800, PY0 + 34
d.ellipse([dx - 34, dy - 6, dx + 34, dy + 6], fill=(20, 20, 20))
d.rectangle([dx - 52, dy - 3, dx - 30, dy + 3], fill=(20, 20, 20))
d.rectangle([dx + 30, dy - 3, dx + 52, dy + 3], fill=(20, 20, 20))
d.ellipse([dx - 62, dy - 12, dx - 20, dy - 2], fill=(60, 60, 60))
d.ellipse([dx + 20, dy - 12, dx + 62, dy - 2], fill=(60, 60, 60))
d.ellipse([dx - 8, dy + 4, dx + 8, dy + 20], fill=(20, 20, 20))
d.rectangle([PX0, PY0, PX1, PY0], fill=INK)
d.rectangle([PX0, PY1, PX1, PY1], fill=INK)
d.rectangle([PX0, PY0, PX0, PY1], fill=INK)
d.rectangle([PX1, PY0, PX1, PY1], fill=INK)

rule(d, 658, width=2)

# --- story grid ----------------------------------------------------------
def icon_flame(d, x, y, s):
    d.polygon([(x + s * .5, y + s * .06), (x + s * .66, y + s * .3),
               (x + s * .78, y + s * .55), (x + s * .72, y + s * .82),
               (x + s * .5, y + s * .95), (x + s * .28, y + s * .82),
               (x + s * .22, y + s * .55), (x + s * .36, y + s * .32)],
              fill=(255, 255, 255))
    d.polygon([(x + s * .5, y + s * .45), (x + s * .62, y + s * .62),
               (x + s * .5, y + s * .8), (x + s * .38, y + s * .62)],
              fill=(179, 84, 30))

def icon_building(d, x, y, s):
    d.rectangle([x + s * .12, y + s * .3, x + s * .48, y + s * .92],
                outline=(255, 255, 255), width=4)
    d.rectangle([x + s * .55, y + s * .5, x + s * .88, y + s * .92],
                outline=(255, 255, 255), width=4)
    for wx in (0.2, 0.34):
        for wy in (0.42, 0.58, 0.74):
            d.rectangle([x + s * wx, y + s * wy, x + s * (wx + .06),
                         y + s * (wy + .06)], fill=(255, 255, 255))

def icon_missile(d, x, y, s):
    d.polygon([(x + s * .5, y + s * .06), (x + s * .62, y + s * .3),
               (x + s * .62, y + s * .78), (x + s * .5, y + s * .92),
               (x + s * .38, y + s * .78), (x + s * .38, y + s * .3)],
              fill=(255, 255, 255))
    d.polygon([(x + s * .38, y + s * .78), (x + s * .2, y + s * .92),
               (x + s * .38, y + s * .86)], fill=(255, 255, 255))
    d.polygon([(x + s * .62, y + s * .78), (x + s * .8, y + s * .92),
               (x + s * .62, y + s * .86)], fill=(255, 255, 255))

def icon_storm(d, x, y, s):
    d.ellipse([x + s * .14, y + s * .3, x + s * .5, y + s * .58],
              fill=(255, 255, 255))
    d.ellipse([x + s * .42, y + s * .22, x + s * .82, y + s * .58],
              fill=(255, 255, 255))
    d.rectangle([x + s * .14, y + s * .44, x + s * .82, y + s * .58],
                fill=(255, 255, 255))
    for rx in (0.26, 0.48, 0.7):
        d.line([(x + s * rx, y + s * .66), (x + s * (rx - .05), y + s * .86)],
               fill=(255, 255, 255), width=4)

CELLS = [
    ((122, 31, 31), icon_building, "ISRAEL KILLS 10 IN GAZA",
     "Hamas weighs its response"),
    ((179, 84, 30), icon_flame, "FIRE SHUTS BANGKOK REFINERY",
     "Blast injures several; all units halted"),
    ((46, 74, 107), icon_missile, "KIM VOWS MORE NUCLEAR ARMS",
     "North Korea brushes off Trump's overture"),
    ((61, 107, 142), icon_storm, "STORM HALTS MACY'S PARADE",
     "100th parade postponed; 500,000 lose power"),
]
GX, GY, CW, CH, GAP = 36, 676, 466, 112, 20
for i, (bg, icon, head, sub2) in enumerate(CELLS):
    cx = GX + (i % 2) * (CW + GAP)
    cy = GY + (i // 2) * (CH + 16)
    d.rectangle([cx, cy, cx + 104, cy + 104], fill=bg)
    icon(d, cx + 8, cy + 8, 88)
    tx = cx + 120
    hl = wrap(d, head, SERIF_B(26), CW - 122)
    ty = cy + 6
    for ln in hl:
        d.text((tx, ty), ln, font=SERIF_B(26), fill=INK)
        ty += 30
    sl = wrap(d, sub2, SANS(18), CW - 122)
    for ln in sl:
        d.text((tx, ty), ln, font=SANS(18), fill=(60, 58, 50))
        ty += 22

# --- also-today ticker ---------------------------------------------------
d.rectangle([36, 924, 988, 968], fill=INK)
ticker = ("ALSO TODAY:   U.S. growth revised up to 4.3%    \u2022    "
          "Gukesh\u2013Sindarov draw in Game 3    \u2022    "
          "U.K. migration lowest since 1997")
tsz = 18
while d.textlength(ticker, font=SANS_B(tsz)) > 940 and tsz > 12:
    tsz -= 1
tw = d.textlength(ticker, font=SANS_B(tsz))
d.text(((W - tw) / 2, 940), ticker, font=SANS_B(tsz), fill=(255, 255, 255))

# --- footer --------------------------------------------------------------
centered(d, 978, "World news \u2014 Friday 27 November 2026  \u00b7  "
                  "Reports: NYT \u00b7 BBC \u00b7 Reuters \u00b7 NDTV",
         SANS(15), fill=GREY)

out = os.path.join(ROOT, "entry.png")
img.save(out, "PNG", optimize=True)
print("wrote", out, os.path.getsize(out), "bytes,", img.size)
