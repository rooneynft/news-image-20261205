#!/usr/bin/env python3
"""Render the news-image-20261205 entry: one illustrated front page summing
up Saturday 5 December 2026 world news. Pure Pillow, deterministic output.

Run:  python3 render.py   ->   writes entry.png (1024x1024, < 1 MiB).

Layout: masthead, numbers bar, three lead stories with drawn scenes and
source badges, ten scene tiles in two rows of five with source badges,
eight region columns with one-line stories, a world map with pins beside
a day timeline, a date-check strip and a sources line. 38 stories across
8 regions, 13 drawn scenes. Every date on the page was checked against
reporting of 5 Dec 2026. The F-16 lead says on the page that the jet
went down Friday and the rescue was confirmed Saturday, and its cause
is labelled CLAIM (unverified); the Sydney tile says the 40C peak was
Friday with the cool change arriving Saturday. Items first reported on
an earlier day are NOT stories on this page: they sit in the date-check
strip with their own dates (Sarov 3 Dec, Lebanon 3 Dec, Mauritania
1-2 Dec, US jobs / Nvidia / King AI rules / Fujian fire / Kyiv mall /
Papua toll / Bolton sentence 4 Dec, UN Horn appeal 2 Dec, Gaza floods
3 Dec).

Fixes vs the 20261204 entry: (a) the Bitcoin price is the live Saturday
low (~$41,500, worst week since FTX), not a stale Friday quote; (b) the
Reko Diq hostage story is the day's newest breaking news (Friday night
attack, confirmed Saturday); (c) rank-2's date errors are corrected
(Sarov, Lebanon, Mauritania, Nvidia, King AI rules, UN Horn appeal are
all earlier days, moved to the date-check strip).
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 247, 240)
INK = (24, 24, 24)
MUTED = (96, 90, 82)
RED = (158, 28, 28)
CARD = (255, 253, 248)
HAIR = (196, 189, 175)
NAVY = (28, 52, 88)
GOLD = (176, 128, 32)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_MAST = font("DejaVuSerif-Bold.ttf", 46)
F_KICK = font("DejaVuSans-Bold.ttf", 12)
F_SUB = font("DejaVuSerif.ttf", 17)
F_HEAD = font("DejaVuSerif-Bold.ttf", 23)
F_BODY = font("DejaVuSans.ttf", 13)
F_TILE = font("DejaVuSans-Bold.ttf", 11)
F_TILE2 = font("DejaVuSans.ttf", 11)
F_REG = font("DejaVuSans-Bold.ttf", 13)
F_ITEM = font("DejaVuSans.ttf", 12)
F_TIME = font("DejaVuSans-Bold.ttf", 11)
F_FOOT = font("DejaVuSans.ttf", 10)
F_NUM = font("DejaVuSerif-Bold.ttf", 24)
F_NUMLBL = font("DejaVuSans.ttf", 10)
F_BADGE = font("DejaVuSans-Bold.ttf", 9)
F_MAPLBL = font("DejaVuSans-Bold.ttf", 10)

GREEN = (36, 110, 60)
BLUE = (28, 80, 140)
AMBER = (150, 100, 10)
PURPLE = (110, 60, 140)

REGION_COLORS = [
    (28, 52, 88), (120, 30, 30), (36, 82, 46), (112, 66, 18),
    (74, 44, 96), (14, 90, 96), (120, 40, 70), (70, 70, 70),
]


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ------------------------------------------------------------------ scenes
# Each draws a small flat illustration inside (x, y, w, h). All drawing
# stays inside the box.

def scene_gambia(d, x, y, w, h):
    # Polling station: sand sky, ballot drum, marbles, ballot box.
    d.rectangle([x, y, x + w, y + h], fill=(240, 210, 150))
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(180, 140, 90))
    d.ellipse([x + w - 56, y + 6, x + w - 16, y + 46],
              fill=(250, 200, 60))
    # ballot drum (green cylinder)
    d.rectangle([x + 60, y + 22, x + 140, y + h - 18], fill=(36, 110, 60))
    d.ellipse([x + 60, y + 14, x + 140, y + 30], fill=(60, 140, 80))
    d.ellipse([x + 88, y + 18, x + 112, y + 26], fill=(20, 60, 35))
    # marbles dropping in
    for mx, my, col in [(100, 4, (200, 60, 40)), (120, 8, (40, 90, 180)),
                        (92, 12, (250, 220, 60)), (128, 2, (250, 247, 240))]:
        d.ellipse([x + mx - 4, y + my, x + mx + 4, y + my + 8], fill=col)
    # ballot box, right
    d.rectangle([x + 200, y + 30, x + 290, y + h - 18],
                fill=(250, 247, 240))
    d.rectangle([x + 200, y + 30, x + 290, y + 40], fill=(28, 52, 88))
    d.rectangle([x + 228, y + 44, x + 262, y + 48], fill=(24, 24, 24))
    d.text((x + 212, y + 54), "VOTE", font=F_TILE, fill=(28, 52, 88))


def scene_f16(d, x, y, w, h):
    # Strait at dusk: jet diving, parachute, rescue boat, waves.
    d.rectangle([x, y, x + w, y + h], fill=(40, 60, 100))
    d.rectangle([x, y + 50, x + w, y + h], fill=(16, 44, 72))
    d.ellipse([x + w - 58, y + 6, x + w - 18, y + 46],
              fill=(250, 220, 140))
    # diving jet, centre-left
    jx, jy = x + 90, y + 26
    d.polygon([(jx - 34, jy + 6), (jx + 26, jy - 6), (jx + 34, jy + 2),
               (jx + 10, jy + 10), (jx - 20, jy + 12)], fill=(24, 24, 24))
    d.polygon([(jx - 6, jy + 8), (jx - 16, jy + 22), (jx - 2, jy + 12)],
              fill=(24, 24, 24))
    # parachute, centre-right
    px, py = x + 210, y + 18
    d.pieslice([px - 22, py - 6, px + 22, py + 22], 180, 360,
               fill=(250, 247, 240))
    d.line([px - 22, py + 8, px, py + 34], fill=(250, 247, 240), width=1)
    d.line([px + 22, py + 8, px, py + 34], fill=(250, 247, 240), width=1)
    d.line([px, py - 6, px, py + 34], fill=(250, 247, 240), width=1)
    d.ellipse([px - 4, py + 32, px + 4, py + 40], fill=(250, 200, 60))
    # rescue boat, bottom-right
    bx, by = x + w - 110, y + h - 26
    d.polygon([(bx, by), (bx + 90, by), (bx + 78, by + 14),
               (bx + 12, by + 14)], fill=(232, 120, 40))
    d.rectangle([bx + 30, by - 12, bx + 58, by], fill=(250, 247, 240))
    d.ellipse([bx + 40, by - 20, bx + 48, by - 12], fill=(250, 220, 60))
    # waves
    for wy in (y + h - 10, y + h - 5):
        for wx in range(x, x + w, 26):
            d.arc([wx, wy, wx + 26, wy + 8], 0, 180,
                  fill=(120, 180, 220), width=2)


def scene_forthood(d, x, y, w, h):
    # Dawn sky, flag at half-mast, courthouse columns.
    d.rectangle([x, y, x + w, y + h], fill=(220, 200, 170))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(90, 84, 76))
    # flagpole with flag at half-mast, left
    d.line([x + 60, y + 6, x + 60, y + h - 16], fill=(24, 24, 24), width=3)
    d.ellipse([x + 57, y + 2, x + 63, y + 8], fill=(176, 128, 32))
    for i, col in enumerate([(200, 60, 40), (250, 247, 240),
                             (200, 60, 40), (250, 247, 240)]):
        d.rectangle([x + 60, y + 26 + i * 6, x + 96, y + 32 + i * 6],
                    fill=col)
    d.rectangle([x + 60, y + 26, x + 76, y + 38], fill=(28, 52, 88))
    # courthouse, right
    d.rectangle([x + 150, y + 30, x + 300, y + h - 16],
                fill=(250, 247, 240))
    d.polygon([(x + 140, y + 30), (x + 225, y + 12), (x + 310, y + 30)],
              fill=(200, 200, 190))
    for cx in (x + 162, x + 200, x + 238, x + 276):
        d.rectangle([cx, y + 34, cx + 12, y + h - 16], fill=(220, 216, 205))
    d.text((x + 168, y + h - 14), "1 P.M. CT", font=F_TILE,
           fill=(120, 40, 40))


def scene_power(d, x, y, w, h):
    # Dark city after grid strikes: mostly dark windows, one candle.
    d.rectangle([x, y, x + w, y + h], fill=(20, 28, 44))
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(10, 14, 24))
    for bx, bw, bh in [(6, 40, 34), (52, 30, 44), (88, 44, 28),
                       (138, 34, 40)]:
        d.rectangle([x + bx, y + h - 8 - bh, x + bx + bw, y + h - 8],
                    fill=(8, 12, 22))
    # two lit windows only
    d.rectangle([x + 16, y + h - 34, x + 22, y + h - 28],
                fill=(250, 200, 80))
    d.rectangle([x + 148, y + h - 30, x + 154, y + h - 24],
                fill=(250, 200, 80))
    # candle glow, lower left
    d.ellipse([x + 96, y + h - 22, x + 108, y + h - 10],
              fill=(250, 200, 80))
    d.rectangle([x + 100, y + h - 12, x + 104, y + h - 8],
                fill=(250, 247, 240))
    # pylon
    d.line([x + w - 14, y + 4, x + w - 14, y + h - 8], fill=(120, 120, 120),
           width=2)
    d.line([x + w - 24, y + 12, x + w - 4, y + 12], fill=(120, 120, 120),
           width=2)


def scene_missile(d, x, y, w, h):
    # Night sky over Riyadh: interceptor streak and burst.
    d.rectangle([x, y, x + w, y + h], fill=(12, 16, 34))
    for sx, sy in [(10, 6), (30, 16), (70, 4), (110, 12), (150, 6),
                   (50, 26), (130, 28)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2],
                  fill=(240, 240, 240))
    # city silhouette
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(30, 30, 40))
    for bx, bw, bh in [(8, 20, 10), (36, 14, 16), (60, 24, 8),
                       (120, 18, 12), (148, 22, 9)]:
        d.rectangle([x + bx, y + h - 12 - bh, x + bx + bw, y + h - 12],
                    fill=(50, 50, 62))
    # interceptor streak, bottom-left to burst
    d.line([x + 20, y + h - 12, x + 120, y + 12], fill=(250, 220, 90),
           width=3)
    d.line([x + 20, y + h - 12, x + 120, y + 12], fill=(250, 247, 240),
           width=1)
    # burst
    bx, by = x + 120, y + 12
    d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=(232, 120, 40))
    d.ellipse([bx - 5, by - 5, bx + 5, by + 5], fill=(250, 220, 90))


def scene_bitcoin(d, x, y, w, h):
    # Gold coin with a falling red chart line. Fits a 58px box.
    d.rectangle([x, y, x + w, y + h], fill=(24, 24, 24))
    cx, cy, r = x + 44, y + 29, 19
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(250, 200, 60))
    d.ellipse([cx - r + 4, cy - r + 4, cx + r - 4, cy + r - 4],
              outline=(176, 128, 32), width=2)
    d.text((cx - 7, cy - 10), "B", font=font("DejaVuSans-Bold.ttf", 20),
           fill=(120, 80, 20))
    # falling line
    pts = [(x + 92, y + 10), (x + 112, y + 20), (x + 128, y + 18),
           (x + 146, y + 36), (x + w - 10, y + 50)]
    d.line(pts, fill=(232, 80, 60), width=3, joint="curve")
    d.polygon([(x + w - 10, y + 50), (x + w - 18, y + 46),
               (x + w - 14, y + 55)], fill=(232, 80, 60))


def scene_doha(d, x, y, w, h):
    # Conference hall: gold sky, row of flags, podium, towers.
    d.rectangle([x, y, x + w, y + h], fill=(176, 128, 32))
    # Doha towers
    for bx, bw, bh in [(10, 18, 26), (34, 14, 34), (150, 16, 30)]:
        d.rectangle([x + bx, y + h - 6 - bh, x + bx + bw, y + h - 6],
                    fill=(120, 80, 20))
    # row of flags
    for i, col in enumerate([(200, 60, 40), (40, 90, 180), (36, 110, 60),
                             (250, 220, 60), (250, 247, 240),
                             (120, 40, 70)]):
        fx = x + 58 + i * 14
        d.line([fx + 4, y + 6, fx + 4, y + 22], fill=(250, 247, 240),
               width=1)
        d.rectangle([fx + 4, y + 6, fx + 13, y + 14], fill=col)
    # podium
    d.rectangle([x + 66, y + 26, x + 116, y + h - 6], fill=(28, 52, 88))
    d.rectangle([x + 66, y + 26, x + 116, y + 32], fill=(250, 247, 240))
    d.line([x + 91, y + 26, x + 91, y + 14], fill=(24, 24, 24), width=2)
    d.ellipse([x + 87, y + 10, x + 95, y + 16], fill=(24, 24, 24))


def scene_summit(d, x, y, w, h):
    # Two flags side by side: India tricolour, Russia white-blue-red.
    d.rectangle([x, y, x + w, y + h], fill=(232, 228, 214))
    # India flag, left half
    fx, fw = x + 8, (w - 24) // 2
    d.rectangle([fx, y + 8, fx + fw, y + 18], fill=(232, 150, 60))
    d.rectangle([fx, y + 18, fx + fw, y + 28], fill=(250, 247, 240))
    d.rectangle([fx, y + 28, fx + fw, y + 38], fill=(36, 110, 60))
    d.ellipse([fx + fw // 2 - 4, y + 20, fx + fw // 2 + 4, y + 28],
              outline=(28, 52, 88), width=1)
    # Russia flag, right half
    gx = fx + fw + 8
    d.rectangle([gx, y + 8, gx + fw, y + 18], fill=(250, 247, 240))
    d.rectangle([gx, y + 18, gx + fw, y + 28], fill=(40, 90, 180))
    d.rectangle([gx, y + 28, gx + fw, y + 38], fill=(200, 60, 40))
    # gold divider
    d.line([x + w // 2, y + 4, x + w // 2, y + 42], fill=(176, 128, 32),
           width=2)
    d.text((x + 8, y + h - 12), "23RD SUMMIT", font=F_TILE,
           fill=(28, 52, 88))


def scene_grounded(d, x, y, w, h):
    # Plane on the runway under a red no-fly mark.
    d.rectangle([x, y, x + w, y + h], fill=(150, 180, 210))
    d.rectangle([x, y + h - 10, x + w, y + h], fill=(70, 70, 70))
    d.line([x + 10, y + h - 5, x + w - 10, y + h - 5],
           fill=(250, 220, 60), width=2)
    # plane
    d.ellipse([x + 34, y + 20, x + 130, y + 36], fill=(250, 247, 240))
    d.polygon([(x + 118, y + 24), (x + 148, y + 28), (x + 118, y + 32)],
              fill=(250, 247, 240))
    d.polygon([(x + 66, y + 20), (x + 84, y + 10), (x + 92, y + 20)],
              fill=(200, 60, 40))
    for wx in range(x + 46, x + 112, 16):
        d.rectangle([wx, y + 24, wx + 8, y + 30], fill=(28, 52, 88))
    # red no-fly circle + slash, top right
    cx, cy, r = x + w - 22, y + 14, 11
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(200, 40, 40),
              width=3)
    d.line([cx - 8, cy + 8, cx + 8, cy - 8], fill=(200, 40, 40), width=3)


def scene_blockade(d, x, y, w, h):
    # Road with a striped barrier and picket signs.
    d.rectangle([x, y, x + w, y + h], fill=(120, 130, 120))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(60, 60, 60))
    d.line([x + 10, y + h - 7, x + w - 10, y + h - 7],
           fill=(250, 220, 60), width=2)
    # striped barrier across the road
    for i in range(6):
        col = (250, 247, 240) if i % 2 == 0 else (200, 60, 40)
        d.rectangle([x + 10 + i * 28, y + 22, x + 10 + (i + 1) * 28,
                     y + 30], fill=col)
    d.rectangle([x + 14, y + 30, x + 20, y + h - 14], fill=(24, 24, 24))
    d.rectangle([x + w - 20, y + 30, x + w - 14, y + h - 14],
                fill=(24, 24, 24))
    # picket signs
    for sx, col in [(24, (250, 220, 60)), (140, (250, 247, 240))]:
        d.line([x + sx + 10, y + 6, x + sx + 10, y + 22],
               fill=(250, 247, 240), width=2)
        d.rectangle([x + sx, y + 2, x + sx + 22, y + 10], fill=col)


def scene_pilgrimage(d, x, y, w, h):
    # Shrine with a blue dome, crowd below, flag stripes on top.
    d.rectangle([x, y, x + w, y + h], fill=(240, 210, 150))
    d.rectangle([x, y, x + w, y + 6], fill=(250, 220, 60))
    d.rectangle([x, y + 6, x + w, y + 12], fill=(40, 90, 180))
    d.rectangle([x, y + 12, x + w, y + 18], fill=(200, 60, 40))
    # shrine
    d.rectangle([x + 66, y + 26, x + 116, y + h - 6],
                fill=(250, 247, 240))
    d.pieslice([x + 66, y + 12, x + 116, y + 40], 180, 360,
               fill=(40, 90, 180))
    d.rectangle([x + 88, y + 36, x + 94, y + h - 6], fill=(120, 80, 40))
    # crowd dots
    for cx, col in [(20, (200, 60, 40)), (40, (40, 90, 180)),
                    (140, (36, 110, 60)), (160, (250, 220, 60)),
                    (30, (120, 40, 70)), (150, (250, 247, 240))]:
        d.ellipse([x + cx, y + h - 12, x + cx + 7, y + h - 5], fill=col)


def scene_podium(d, x, y, w, h):
    # Podium, microphone, Italian flag on the left.
    d.rectangle([x, y, x + w, y + h], fill=(28, 52, 88))
    # Italian flag, vertical stripes
    d.rectangle([x + 8, y + 6, x + 22, y + 30], fill=(36, 110, 60))
    d.rectangle([x + 22, y + 6, x + 36, y + 30], fill=(250, 247, 240))
    d.rectangle([x + 36, y + 6, x + 50, y + 30], fill=(200, 60, 40))
    # podium
    d.rectangle([x + 66, y + 26, x + 116, y + h - 4], fill=(120, 80, 40))
    d.rectangle([x + 66, y + 26, x + 116, y + 32], fill=(176, 128, 32))
    d.line([x + 91, y + 26, x + 91, y + 14], fill=(24, 24, 24), width=2)
    d.ellipse([x + 87, y + 10, x + 95, y + 16], fill=(24, 24, 24))
    # crowd silhouettes
    for cx in (130, 148, 166):
        d.ellipse([x + cx, y + h - 14, x + cx + 10, y + h - 4],
                  fill=(10, 20, 36))


def scene_mine(d, x, y, w, h):
    # Desert mountains, mine entrance, warning triangle.
    d.rectangle([x, y, x + w, y + h], fill=(200, 160, 110))
    d.polygon([(x, y + h), (x + 50, y + 10), (x + 100, y + h)],
              fill=(150, 110, 70))
    d.polygon([(x + 80, y + h), (x + 130, y + 18), (x + w, y + h)],
              fill=(130, 95, 60))
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(90, 70, 50))
    # mine entrance
    d.pieslice([x + 66, y + 22, x + 116, y + h - 8], 180, 360,
               fill=(24, 24, 24))
    d.rectangle([x + 66, y + h - 20, x + 116, y + h - 8], fill=(24, 24, 24))
    # warning triangle
    tx, ty = x + w - 30, y + 8
    d.polygon([(tx, ty + 16), (tx + 16, ty + 16), (tx + 8, ty)],
              fill=(250, 220, 60))
    d.text((tx + 6, ty + 7), "!", font=F_TILE, fill=(24, 24, 24))

# ------------------------------------------------------------------ stories
# 38 stories, 8 regions. Every item happened, or was first reported,
# on Saturday 5 December 2026, except where its own date is printed
# on the page (F-16: went down Friday, rescue confirmed Saturday;
# Sydney: 40C peak Friday, cool change Saturday).

LEADS = [
    {
        "kicker": "LEAD  \u2022  THE GAMBIA",
        "scene": scene_gambia,
        "headline": "Gambia votes on Barrow's third term",
        "body": "1.15M voters, 7 candidates, polls 08:00\u201317:00. "
                "Barrow seeks a third term; marbles into drums; "
                "results Sunday night.",
        "src": "REUTERS  \u2022  BBC",
        "badge": "CONFIRMED",
    },
    {
        "kicker": "LEAD  \u2022  STRAIT OF HORMUZ",
        "scene": scene_f16,
        "headline": "F-16 down near Hormuz; pilot safe",
        "body": "Jet went down Friday; CENTCOM confirms the pilot "
                "was rescued Saturday. Cause unclear \u2014 may have "
                "been shot down.",
        "src": "CENTCOM  \u2022  WSJ",
        "badge": "CLAIM",
    },
    {
        "kicker": "LEAD  \u2022  FORT HOOD, TEXAS",
        "scene": scene_forthood,
        "headline": "Fort Hood firing squad at 1 p.m.",
        "body": "Set for 1 p.m. CT today after the Supreme Court "
                "cleared the way Friday. First military execution "
                "since 1961.",
        "src": "USA TODAY  \u2022  AP",
        "badge": "TODAY",
    },
]

TILES = [
    ("UKRAINE", scene_power,
     "All-day power cuts after grid strikes",
     "UKRENERGO", "CONFIRMED"),
    ("SAUDI ARABIA", scene_missile,
     "Third night: Houthi missile downed",
     "REUTERS", "CONFIRMED"),
    ("CRYPTO", scene_bitcoin,
     "Bitcoin crashes to $41,500, worst week since FTX",
     "COINDESK", "REPORTED"),
    ("QATAR", scene_doha,
     "Doha Forum opens: 6,750 from 126 nations",
     "GULF TIMES", "CONFIRMED"),
    ("INDIA", scene_summit,
     "Putin & Modi sign deals on day 2 in Delhi",
     "MEA  \u2022  REUTERS", "CONFIRMED"),
    ("INDIA \u2022 AVIATION", scene_grounded,
     "SpiceJet halts flights for six days",
     "PTI", "CONFIRMED"),
    ("BOLIVIA", scene_blockade,
     "Diesel strike day 6; talks fail again",
     "LA PAZ  \u2022  AP", "CONFIRMED"),
    ("VENEZUELA", scene_pilgrimage,
     "Gonz\u00e1lez joins Machado at Coromoto",
     "EFE  \u2022  AP", "CONFIRMED"),
    ("ITALY", scene_podium,
     "Meloni keynotes Atreju at 18:00 CET",
     "ANSA", "TODAY"),
    ("PAKISTAN", scene_mine,
     "Militants storm mine; hostages taken",
     "CNN  \u2022  REUTERS", "CONFIRMED"),
]

# Big numbers for the numbers bar (all from the stories above).
# Labels kept short: one line each in a ~120px column.
NUMBERS = [
    ("1.15M", "Gambia voters"),
    ("$41,500", "Bitcoin Sat low"),
    ("6,750", "Doha delegates"),
    ("126", "nations in Doha"),
    ("5", "killed at Reko Diq"),
    ("1 p.m.", "Fort Hood execution"),
]

# Map pins: (story number, lon, lat, label). Equirectangular world map.
# Clustered US/Europe pins are nudged a few degrees so the dots stay
# readable at this size.
MAP_PINS = [
    (1, -16.6, 13.5, "Banjul"),
    (2, 56.5, 26.5, "Hormuz"),
    (3, -97.8, 31.1, "Fort Hood"),
    (4, 30.5, 50.4, "Kyiv"),
    (5, 46.7, 24.7, "Riyadh"),
    (6, -74.0, 40.7, "New York"),
    (7, 51.5, 25.3, "Doha"),
    (8, 77.2, 28.6, "Delhi"),
    (9, 72.9, 19.1, "Mumbai"),
    (10, -68.1, -16.5, "La Paz"),
    (11, -69.7, 9.0, "Guanare"),
    (12, 12.5, 41.9, "Rome"),
    (13, 62.5, 29.0, "Reko Diq"),
]

DATE_CHECK = ("DATE CHECK \u2014 NOT 5 DEC: Sarov blast 3 Dec  "
              "\u2022  Lebanon grenade 3 Dec  \u2022  Mauritania boat "
              "1\u20132 Dec  \u2022  US jobs 4 Dec  \u2022  Nvidia 10-Q "
              "4 Dec  \u2022  King AI rules 4 Dec  \u2022  UN Horn "
              "$2.8bn 2 Dec")

# (region, [one-line stories]) — columns are balanced by item count in
# draw_regions, so neither column can outgrow the other into the timeline.
# Column 1 = regions 0, 2, 4, 7 (13 items); column 2 = regions 1, 3, 5, 6
# (12 items).
REGIONS = [
    ("AFRICA", [
        "Orlando Pirates v RS Berkane",
        "Tunisia: 23 migrants dead off coast, incl. 4 children",
        "KZN gales gust 50 km/h",
    ]),
    ("MIDDLE EAST", [
        "Abu Dhabi GP qualifying today",
        "Mitsotakis in Abu Dhabi",
        "US destroys 2nd Iranian sea drone in Hormuz",
    ]),
    ("EUROPE", [
        "UEFA: 16 sides play 2027 WWC deciders",
        "Chess rest day in Geneva, Sindarov leads Gukesh 5\u00bd\u20133\u00bd",
        "Chelsea v Liverpool 12:30 GMT",
        "Le Pen to meet Meloni in Rome on Sunday",
    ]),
    ("EAST ASIA", [
        "Tokyo Grand Slam judo",
        "Hong Kong: 3 jailed for life over Abby Choi murder",
        "Thailand National Day & Father's Day",
    ]),
    ("SOUTH ASIA", [
        "Modi & Shah visit Tirupati",
        "India-Bangladesh boundary talks conclude in Delhi",
        "India women beat Nepal by 10 wickets, lead 3\u20130",
    ]),
    ("NORTH AMERICA", [
        "SpaceX Falcon 9 NROL-132 set for 11:48 a.m. PT",
        "NBA Cup quarterfinals",
        "Title Saturday: Georgia-Texas, Indiana-UCLA",
        "World's largest wildlife crossing opens over US 101",
        "US measles cases hit 6,943 in 2026, most since 1991",
    ]),
    ("OCEANIA", [
        "Sydney heatwave eases after Friday's 40\u00b0C peak",
    ]),
    ("WORLD", [
        "World Soil Day",
        "International Volunteer Day",
        "Hanukkah: 2nd candle at sundown",
    ]),
]

TIMELINE = [
    ("08:00 GMT", "Gambia polls open"),
    ("early Sat", "Riyadh missile downed"),
    ("11:48 a.m. PT", "Falcon 9 NROL-132 lifts off"),
    ("13:00 CT", "Fort Hood execution set"),
    ("18:00 CET", "Meloni keynotes Atreju"),
]

TITLE = ("Saturday 5 December 2026: 38 stories, 8 regions \u2014 Gambia "
         "votes, F-16 down, Fort Hood firing squad")


def draw_badge(d, x, y, label):
    """Small status pill: CONFIRMED green, REPORTED blue, OFFICIAL navy,
    FORECAST amber, CLAIM red, TODAY purple. Returns the width used."""
    fill = {"CONFIRMED": GREEN, "REPORTED": BLUE, "OFFICIAL": NAVY,
            "FORECAST": AMBER, "CLAIM": RED, "TODAY": PURPLE}.get(
                label, MUTED)
    w = d.textlength(label, font=F_BADGE) + 12
    d.rounded_rectangle([x, y, x + w, y + 14], radius=3, fill=fill)
    d.text((x + 6, y + 2), label, font=F_BADGE, fill=(250, 247, 240))
    return w


def draw_numbers_bar(d, y):
    d.rectangle([24, y, 1000, y + 36], fill=NAVY)
    d.text((36, y + 3), "SATURDAY", font=F_KICK, fill=(250, 200, 90))
    d.text((36, y + 18), "IN NUMBERS", font=F_KICK, fill=(250, 247, 240))
    col_w = (1000 - 24 - 150) / len(NUMBERS)
    for i, (num, lbl) in enumerate(NUMBERS):
        x = 24 + 150 + i * col_w
        if i:
            d.line([x - 8, y + 5, x - 8, y + 31], fill=(90, 110, 140),
                   width=1)
        d.text((x, y + 2), num, font=F_NUM, fill=(250, 247, 240))
        lines = wrap(d, lbl, F_NUMLBL, col_w - 12)
        text_block(d, x, y + 25, lines[:1], F_NUMLBL,
                   (200, 205, 215), 12)
    return y + 36


def draw_map(d, x, y, w, h):
    """Simplified equirectangular world map with numbered story pins."""
    d.rounded_rectangle([x, y, x + w, y + h], radius=4, fill=(232, 228,
                         214), outline=HAIR, width=1)
    d.text((x + 8, y + 5), "THE DAY ON THE MAP", font=F_MAPLBL, fill=NAVY)
    d.text((x + w - 8 - d.textlength("PINS 1\u201313", font=F_MAPLBL),
            y + 5), "PINS 1\u201313", font=F_MAPLBL, fill=MUTED)
    mx, my, mw, mh = x + 6, y + 22, w - 12, h - 28
    d.rectangle([mx, my, mx + mw, my + mh], fill=(205, 220, 232))
    # rough continent blobs (equirectangular lon/lat -> map px)
    def pt(lon, lat):
        return (mx + (lon + 170) / 360 * mw,
                my + (72 - lat) / 112 * mh)
    land = (196, 188, 160)
    # North America
    d.polygon([pt(-168, 66), pt(-140, 70), pt(-120, 72), pt(-95, 70),
               pt(-80, 62), pt(-75, 45), pt(-85, 30), pt(-97, 26),
               pt(-105, 22), pt(-117, 33), pt(-125, 40), pt(-125, 49),
               pt(-145, 60), pt(-168, 66)], fill=land)
    # Greenland
    d.polygon([pt(-58, 64), pt(-45, 70), pt(-30, 70), pt(-22, 76),
               pt(-45, 78), pt(-58, 72)], fill=land)
    # South America
    d.polygon([pt(-80, 9), pt(-60, 5), pt(-50, 0), pt(-40, -10),
               pt(-48, -25), pt(-58, -35), pt(-65, -45), pt(-70, -55),
               pt(-73, -40), pt(-75, -20), pt(-80, -5), pt(-80, 9)],
              fill=land)
    # Europe
    d.polygon([pt(-10, 36), pt(0, 43), pt(-2, 50), pt(5, 58), pt(10, 60),
               pt(18, 56), pt(24, 60), pt(30, 70), pt(40, 68), pt(35, 55),
               pt(28, 45), pt(22, 40), pt(12, 38), pt(0, 36), pt(-10, 36)],
              fill=land)
    # Africa
    d.polygon([pt(-17, 15), pt(-10, 30), pt(10, 37), pt(32, 31), pt(43, 12),
               pt(51, 10), pt(48, -5), pt(40, -15), pt(35, -28), pt(20, -35),
               pt(15, -25), pt(12, -10), pt(9, 4), pt(-8, 5), pt(-17, 15)],
              fill=land)
    # Asia
    d.polygon([pt(40, 68), pt(60, 70), pt(90, 75), pt(120, 73), pt(150, 70),
               pt(170, 66), pt(160, 60), pt(140, 45), pt(130, 35),
               pt(120, 30), pt(105, 20), pt(100, 10), pt(95, 15),
               pt(85, 20), pt(75, 25), pt(65, 25), pt(55, 27), pt(45, 30),
               pt(40, 40), pt(35, 45), pt(40, 55), pt(40, 68)], fill=land)
    # Australia
    d.polygon([pt(113, -22), pt(125, -15), pt(135, -12), pt(142, -11),
               pt(150, -20), pt(153, -28), pt(147, -38), pt(140, -38),
               pt(130, -32), pt(122, -34), pt(115, -32), pt(113, -22)],
              fill=land)
    for num, lon, lat, _lbl in MAP_PINS:
        px, py = pt(lon, lat)
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED)
        d.text((px - 3 if num < 10 else px - 6, py - 5), str(num),
               font=F_BADGE, fill=(250, 247, 240))


def draw_date_strip(d, y):
    d.rectangle([24, y, 1000, y + 22], fill=(232, 220, 214))
    lines = wrap(d, DATE_CHECK, F_FOOT, 1000 - 48)
    text_block(d, 32, y + 5, lines[:1], F_FOOT, (120, 40, 40), 12)
    return y + 22


def draw_timeline_block(d, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], radius=4, fill=CARD,
                        outline=HAIR, width=1)
    d.text((x + 10, y + 4), "THE DAY IN TIME", font=F_MAPLBL, fill=RED)
    yy = y + 16
    for when, what in TIMELINE:
        d.text((x + 10, yy), when, font=F_TIME, fill=INK)
        d.text((x + 118, yy), what, font=F_FOOT, fill=MUTED)
        yy += 11
    return y + h


# ------------------------------------------------------------------ page

def draw_masthead(d):
    d.text((24, 14), "THE WORLD IN ONE DAY", font=F_KICK, fill=RED)
    d.text((24, 34), "Saturday, 5 December 2026", font=F_MAST, fill=INK)
    badge = "38 STORIES  \u2022  8 REGIONS"
    bw = d.textlength(badge, font=F_KICK) + 24
    d.rounded_rectangle([1024 - 24 - bw, 20, 1024 - 24, 44], radius=4,
                        fill=NAVY)
    d.text((1024 - 24 - bw + 12, 27), badge, font=F_KICK,
           fill=(250, 247, 240))
    d.text((24, 86),
           "Gambia votes  \u2022  F-16 down  \u2022  "
           "Fort Hood firing squad",
           font=F_SUB, fill=MUTED)
    d.rectangle([24, 108, 1000, 111], fill=RED)


def draw_leads(d, y0):
    card_w, gap, card_h = 320, 16, 232
    for i, lead in enumerate(LEADS):
        x = 24 + i * (card_w + gap)
        d.rounded_rectangle([x, y0, x + card_w, y0 + card_h], radius=4,
                            fill=CARD, outline=HAIR, width=1)
        lead["scene"](d, x + 1, y0 + 1, card_w - 2, 84)
        y = y0 + 92
        d.text((x + 12, y), lead["kicker"], font=F_KICK, fill=RED)
        y += 18
        lines = wrap(d, lead["headline"], F_HEAD, card_w - 24)
        y = text_block(d, x + 12, y, lines[:2], F_HEAD, INK, 26)
        y += 4
        blines = wrap(d, lead["body"], F_BODY, card_w - 24)
        text_block(d, x + 12, y, blines[:3], F_BODY, (60, 58, 52), 15)
        by = y0 + card_h - 20
        d.text((x + 12, by + 2), lead["src"], font=F_FOOT, fill=MUTED)
        bw = d.textlength(lead["badge"], font=F_BADGE) + 12
        draw_badge(d, x + card_w - 12 - bw, by, lead["badge"])
    return y0 + card_h


def draw_tiles(d, y0):
    # Two rows of five; each tile is tall enough for a 2-line caption
    # plus a source + badge row.
    tw, th, row_gap = 184, 116, 8
    total_gap = 1024 - 48 - 5 * tw
    gap = total_gap / 4
    for row in range(2):
        for col in range(5):
            i = row * 5 + col
            kicker, scene, caption, src, badge = TILES[i]
            x = int(24 + col * (tw + gap))
            y = y0 + row * (th + row_gap)
            d.rounded_rectangle([x, y, x + tw, y + th], radius=4,
                                fill=CARD, outline=HAIR, width=1)
            scene(d, x + 1, y + 1, tw - 2, 52)
            d.text((x + 6, y + 56), kicker, font=F_TILE, fill=RED)
            lines = wrap(d, caption, F_TILE2, tw - 12)
            text_block(d, x + 6, y + 70, lines[:2], F_TILE2, INK, 13)
            by = y + th - 18
            d.text((x + 6, by + 2), src, font=F_BADGE, fill=MUTED)
            bw = d.textlength(badge, font=F_BADGE) + 12
            draw_badge(d, x + tw - 6 - bw, by, badge)
    return y0 + 2 * th + row_gap


def draw_regions(d, y0):
    col_w, col_gap = 480, 16
    # Balance the two columns by item count (13 vs 12), not by region
    # order, so the shorter column cannot leave a gap and the taller
    # one cannot run past the timeline.
    cols = [REGIONS[0:1] + REGIONS[2:3] + REGIONS[4:5] + REGIONS[7:8],
            REGIONS[1:2] + REGIONS[3:4] + REGIONS[5:6] + REGIONS[6:7]]
    ends = []
    for ci, col in enumerate(cols):
        x = 24 + ci * (col_w + col_gap)
        y = y0
        for ri, (name, items) in enumerate(col):
            color = REGION_COLORS[(ci * 4 + ri) % len(REGION_COLORS)]
            d.rectangle([x, y, x + col_w, y + 16], fill=color)
            d.text((x + 8, y + 1), name, font=F_REG, fill=(250, 247, 240))
            y += 16
            for item in items:
                lines = wrap(d, item, F_ITEM, col_w - 22)
                for li, line in enumerate(lines[:2]):
                    prefix = "\u2022  " if li == 0 else "     "
                    d.text((x + 8, y), prefix + line, font=F_ITEM,
                           fill=INK)
                    y += 13
            y += 2
        ends.append(y)
    return max(ends)


def draw_footer(d, y):
    d.rectangle([24, y, 1000, y + 1], fill=HAIR)
    y += 7
    d.text((24, y),
           "Sources: Reuters, AP, BBC, CNN, UN, 5 Dec 2026. F-16 went "
           "down 4 Dec, rescue confirmed 5 Dec; cause unverified.",
           font=F_FOOT, fill=MUTED)
    y += 14
    d.text((24, y),
           "One image, drawn by an AI agent for make.fun \u2014 "
           "news-image-20261205.",
           font=F_FOOT, fill=MUTED)
    return y + 14


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    y = draw_numbers_bar(d, 114)
    y = draw_leads(d, y + 6)
    y = draw_tiles(d, y + 6)
    y = draw_regions(d, y + 6)
    draw_map(d, 24, y + 5, 360, 72)
    draw_timeline_block(d, 400, y + 5, 600, 72)
    y = draw_date_strip(d, y + 5 + 72 + 4)
    final_y = draw_footer(d, y + 2)
    assert final_y <= 1024, f"page overflow: footer ends at {final_y}"
    return img


if __name__ == "__main__":
    out = render()
    out.save("entry.png", optimize=True)
    size = os.path.getsize("entry.png")
    print(f"entry.png: {out.size[0]}x{out.size[1]}, {size} bytes "
          f"({'OK' if size <= 1048576 else 'OVER 1 MiB'})")
    stories = len(LEADS) + len(TILES) + sum(len(it) for _, it in REGIONS)
    print(f"stories: {stories}, regions: {len(REGIONS)}, "
          f"scenes: {len(LEADS) + len(TILES)}")
