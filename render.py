"""Front-page renderer for the news-image-20261205 entry.

Draws a one-page newspaper front page for Saturday 5 December 2026
using Pillow only. Layout is computed from a small data dict supplied
by main.py; nothing is read from disk here except the fonts, so the
render is fully deterministic.
"""

from PIL import Image, ImageDraw, ImageFont

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"

INK = (26, 26, 26)
PAPER = (247, 243, 234)
CARD = (255, 255, 255)
RED = (169, 30, 30)
NAVY = (30, 58, 95)
YELLOW = (250, 204, 60)
GRAY = (110, 110, 105)
FAINT = (205, 197, 180)
WHITE = (255, 255, 255)

BADGE_FILL = {
    "CONFIRMED": (30, 125, 50),
    "CLAIM": (198, 40, 40),
    "TODAY": (106, 27, 154),
    "REPORTED": (21, 101, 192),
}


def font(name, size):
    """Load a DejaVu font at the given pixel size."""
    try:
        return ImageFont.truetype(FONT_DIR + name, int(size))
    except OSError:
        return ImageFont.load_default(int(size))


def wrap_text(text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if not cur or fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, x, y, lines, fnt, fill, leading):
    """Draw stacked lines; returns the y just below the last line."""
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def pill_width(text, fnt, pad_x=7):
    """Width of a pill without drawing anything."""
    return int(fnt.getlength(text)) + pad_x * 2


def pill(d, x, y, text, bg, fnt, fg=WHITE, pad_x=7, h=16):
    """Draw a rounded pill with centered text at (x, y)."""
    w = pill_width(text, fnt, pad_x)
    d.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=bg)
    d.text((x + w / 2, y + h / 2), text, font=fnt, fill=fg, anchor="mm")
    return w


def fit_font(text, name, max_w, start):
    """Largest font size (<= start) at which text fits max_w."""
    size = start
    while size > 6 and font(name, size).getlength(text) > max_w:
        size -= 1
    return font(name, size)


# ---------------------------------------------------------------- scenes
# Every scene painter takes (draw, x, y, w, h) and draws with
# box-relative coordinates, so the same painter works for a wide lead
# scene and a small tile scene.

def scene_gambia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(246, 234, 208))
    d.ellipse([x + w * 0.80, y + h * 0.06, x + w * 0.93, y + h * 0.06 + w * 0.13],
              fill=YELLOW)
    d.rectangle([x, y + h * 0.74, x + w, y + h], fill=(201, 168, 106))
    bx, bw = x + w * 0.10, w * 0.30
    by, bh = y + h * 0.32, h * 0.42
    d.rectangle([bx, by, bx + bw, by + bh], fill=(46, 125, 50))
    d.ellipse([bx, by - h * 0.07, bx + bw, by + h * 0.07], fill=(67, 160, 71))
    d.rectangle([bx + bw * 0.30, by - 1, bx + bw * 0.70, by + 2],
                fill=(27, 94, 32))
    for i, c in enumerate([(198, 40, 40), (30, 80, 180), YELLOW, WHITE]):
        cx = bx + bw * (0.18 + 0.22 * i)
        cy = by - h * 0.13
        r = max(2, w * 0.022)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c,
                  outline=(120, 120, 120))
    vx, vw = x + w * 0.58, w * 0.34
    vy, vh = y + h * 0.40, h * 0.34
    d.rectangle([vx, vy, vx + vw, vy + vh], fill=WHITE,
                outline=(60, 60, 60), width=2)
    d.rectangle([vx + vw * 0.20, vy - 2, vx + vw * 0.80, vy + 2],
                fill=(30, 80, 180))
    f = font("DejaVuSans-Bold.ttf", max(9, int(h * 0.15)))
    d.text((vx + vw / 2, vy + vh / 2 + 1), "VOTE", font=f,
           fill=(20, 40, 90), anchor="mm")


def scene_f16(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(27, 42, 74))
    for fx, fy in [(0.08, 0.20), (0.20, 0.12), (0.35, 0.25),
                   (0.60, 0.10), (0.85, 0.30), (0.50, 0.38)]:
        r = max(1, w * 0.006)
        d.ellipse([x + w * fx - r, y + h * fy - r,
                   x + w * fx + r, y + h * fy + r], fill=WHITE)
    d.ellipse([x + w * 0.82, y + h * 0.08, x + w * 0.95,
               y + h * 0.08 + w * 0.13], fill=(250, 236, 160))
    jx, jy = x + w * 0.06, y + h * 0.30
    d.polygon([(jx, jy), (jx + w * 0.40, jy + h * 0.04),
               (jx + w * 0.34, jy + h * 0.10), (jx + w * 0.16, jy + h * 0.12),
               (jx + w * 0.20, jy + h * 0.24), (jx + w * 0.12, jy + h * 0.16),
               (jx + w * 0.02, jy + h * 0.20)],
              fill=(10, 12, 20))
    px, py = x + w * 0.58, y + h * 0.16
    d.pieslice([px, py, px + w * 0.20, py + h * 0.32], 180, 360,
               fill=(240, 120, 40))
    d.line([px + w * 0.02, py + h * 0.30, px + w * 0.10, py + h * 0.56],
           fill=WHITE, width=1)
    d.line([px + w * 0.18, py + h * 0.30, px + w * 0.10, py + h * 0.56],
           fill=WHITE, width=1)
    d.ellipse([px + w * 0.085, py + h * 0.55, px + w * 0.115, py + h * 0.63],
              fill=WHITE)
    d.rectangle([x + w * 0.55, y + h * 0.68, x + w * 0.85, y + h * 0.80],
                fill=(220, 110, 40))
    d.rectangle([x + w * 0.62, y + h * 0.58, x + w * 0.74, y + h * 0.68],
                fill=(245, 245, 245))
    for i in range(4):
        wx0 = x + w * (0.04 + 0.22 * i)
        d.line([wx0, y + h * 0.87, wx0 + w * 0.12, y + h * 0.87],
               fill=(90, 160, 220), width=2)
        d.line([wx0 + w * 0.06, y + h * 0.95, wx0 + w * 0.18, y + h * 0.95],
               fill=(90, 160, 220), width=2)


def scene_forthood(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 220, 195))
    px = x + w * 0.08
    d.line([px, y + h * 0.08, px, y + h * 0.80], fill=(60, 60, 60), width=2)
    fx, fy, fw, fh = px + 2, y + h * 0.10, w * 0.20, h * 0.22
    for i in range(7):
        d.rectangle([fx, fy + fh * i / 7, fx + fw, fy + fh * (i + 1) / 7],
                    fill=(178, 34, 52) if i % 2 == 0 else WHITE)
    d.rectangle([fx, fy, fx + fw * 0.45, fy + fh * 0.55], fill=(30, 50, 110))
    cx, cw = x + w * 0.44, w * 0.50
    cy = y + h * 0.30
    d.polygon([(cx, cy), (cx + cw, cy), (cx + cw / 2, cy - h * 0.14)],
              fill=(250, 250, 245))
    d.rectangle([cx, cy, cx + cw, y + h * 0.80], fill=(250, 250, 245))
    for i in range(4):
        colx = cx + cw * (0.12 + 0.24 * i)
        d.rectangle([colx, cy + 2, colx + w * 0.03, y + h * 0.80],
                    fill=(220, 220, 210))
    d.rectangle([cx, y + h * 0.80, cx + cw, y + h * 0.84],
                fill=(180, 180, 170))
    d.rectangle([x, y + h * 0.84, x + w, y + h], fill=(120, 120, 115))
    f = font("DejaVuSans-Bold.ttf", max(9, int(h * 0.12)))
    d.text((x + w * 0.97, y + h * 0.92), "1 P.M. CT", font=f, fill=WHITE,
           anchor="rm")


def scene_ukraine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(32, 36, 46))
    for fx in (0.15, 0.45, 0.75):
        tx = x + w * fx
        d.line([tx, y + h * 0.95, tx, y + h * 0.30], fill=(12, 12, 16), width=3)
        d.line([tx - w * 0.07, y + h * 0.42, tx + w * 0.07, y + h * 0.42],
               fill=(12, 12, 16), width=2)
        d.line([tx - w * 0.05, y + h * 0.58, tx + w * 0.05, y + h * 0.58],
               fill=(12, 12, 16), width=2)
    d.line([x, y + h * 0.32, x + w, y + h * 0.28], fill=(12, 12, 16), width=1)
    for fx, fy in [(0.25, 0.55), (0.55, 0.45), (0.85, 0.60), (0.35, 0.75)]:
        r = max(2, w * 0.02)
        d.ellipse([x + w * fx - r, y + h * fy - r,
                   x + w * fx + r, y + h * fy + r], fill=YELLOW)


def scene_saudi(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 26, 46))
    d.ellipse([x + w * 0.78, y + h * 0.10, x + w * 0.92,
               y + h * 0.10 + w * 0.14], fill=(240, 140, 50))
    for i in range(5):
        t = i / 4
        cx = x + w * (0.10 + 0.55 * t)
        cy = y + h * (0.78 - 0.45 * t)
        r = max(1, w * (0.012 + 0.01 * t))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 220, 120))
    d.line([x + w * 0.10, y + h * 0.78, x + w * 0.65, y + h * 0.33],
           fill=(255, 220, 120), width=2)
    for fx, fy in [(0.15, 0.18), (0.45, 0.12), (0.65, 0.55)]:
        r = max(1, w * 0.006)
        d.ellipse([x + w * fx - r, y + h * fy - r,
                   x + w * fx + r, y + h * fy + r], fill=WHITE)


def scene_crypto(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(23, 26, 33))
    cx, cy = x + w * 0.24, y + h * 0.52
    r = min(w * 0.15, h * 0.40)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(240, 185, 11))
    d.ellipse([cx - r * 0.78, cy - r * 0.78, cx + r * 0.78, cy + r * 0.78],
              outline=(180, 130, 10), width=2)
    f = font("DejaVuSans-Bold.ttf", max(10, int(r * 1.1)))
    d.text((cx, cy + 1), "B", font=f, fill=(120, 80, 5), anchor="mm")
    pts = [(x + w * (0.45 + 0.11 * i), y + h * (0.30 + 0.14 * i))
           for i in range(5)]
    d.line(pts, fill=(220, 60, 60), width=3, joint="curve")


def scene_qatar(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(201, 162, 39))
    d.ellipse([x + w * 0.80, y + h * 0.08, x + w * 0.92,
               y + h * 0.08 + w * 0.12], fill=(250, 230, 150))
    base = y + h * 0.92
    for i, (fx, fw, fh) in enumerate([(0.05, 0.14, 0.45), (0.22, 0.10, 0.62),
                                      (0.35, 0.16, 0.38), (0.54, 0.12, 0.55),
                                      (0.69, 0.14, 0.42), (0.86, 0.10, 0.60)]):
        d.rectangle([x + w * fx, base - h * fh, x + w * (fx + fw), base],
                    fill=(90, 70, 30) if i % 2 else (60, 48, 22))
    for fx, c in [(0.12, (140, 21, 21)), (0.40, (255, 255, 255)),
                  (0.62, (0, 90, 60)), (0.90, (30, 80, 180))]:
        px = x + w * fx
        d.line([px, base - h * 0.72, px, base - h * 0.95],
               fill=(40, 40, 40), width=1)
        d.rectangle([px, base - h * 0.95, px + w * 0.06, base - h * 0.82],
                    fill=c)


def scene_india(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(245, 242, 235))
    fw, fh = w * 0.42, h * 0.52
    fx, fy = x + w * 0.05, y + h * 0.12
    for i, c in enumerate([(255, 153, 51), WHITE, (19, 136, 8)]):
        d.rectangle([fx, fy + fh * i / 3, fx + fw, fy + fh * (i + 1) / 3],
                    fill=c, outline=(180, 180, 180))
    d.ellipse([fx + fw / 2 - w * 0.03, fy + fh / 2 - w * 0.03,
               fx + fw / 2 + w * 0.03, fy + fh / 2 + w * 0.03],
              outline=(0, 0, 128), width=1)
    gx = x + w * 0.53
    for i, c in enumerate([WHITE, (0, 57, 166), (213, 0, 50)]):
        d.rectangle([gx, fy + fh * i / 3, gx + fw, fy + fh * (i + 1) / 3],
                    fill=c, outline=(180, 180, 180))
    f = font("DejaVuSans-Bold.ttf", max(8, int(h * 0.13)))
    d.text((x + w * 0.05, y + h * 0.80), "23RD SUMMIT", font=f,
           fill=(40, 40, 40))


def scene_aviation(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(207, 227, 242))
    cx, cy = x + w * 0.42, y + h * 0.52
    d.ellipse([cx - w * 0.30, cy - h * 0.16, cx + w * 0.30, cy + h * 0.16],
              fill=WHITE)
    d.polygon([(cx + w * 0.05, cy - h * 0.10), (cx + w * 0.28, cy - h * 0.42),
               (cx + w * 0.34, cy - h * 0.38), (cx + w * 0.16, cy - h * 0.06)],
              fill=WHITE)
    d.polygon([(cx - w * 0.05, cy + h * 0.08), (cx - w * 0.22, cy + h * 0.42),
               (cx - w * 0.16, cy + h * 0.44), (cx + w * 0.02, cy + h * 0.10)],
              fill=WHITE)
    d.polygon([(cx + w * 0.28, cy - h * 0.05), (cx + w * 0.38, cy - h * 0.28),
               (cx + w * 0.40, cy - h * 0.10)], fill=WHITE)
    rx, ry = x + w * 0.82, y + h * 0.30
    r = w * 0.13
    d.ellipse([rx - r, ry - r, rx + r, ry + r], outline=(198, 40, 40),
              width=3)
    d.line([rx - r * 0.7, ry + r * 0.7, rx + r * 0.7, ry - r * 0.7],
           fill=(198, 40, 40), width=3)


def scene_bolivia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h * 0.45], fill=(180, 190, 200))
    d.rectangle([x, y + h * 0.45, x + w, y + h], fill=(120, 124, 128))
    d.rectangle([x, y + h * 0.62, x + w, y + h * 0.66], fill=WHITE)
    bx, bw = x + w * 0.18, w * 0.64
    by, bh = y + h * 0.18, h * 0.34
    for i in range(6):
        c = (198, 40, 40) if i % 2 == 0 else WHITE
        d.polygon([(bx + bw * i / 6, by), (bx + bw * (i + 1) / 6, by),
                   (bx + bw * (i + 1) / 6 - bw * 0.08, by + bh),
                   (bx + bw * i / 6 - bw * 0.08, by + bh)], fill=c)
    d.rectangle([bx, by, bx + bw, by + 2], fill=(60, 60, 60))
    d.rectangle([bx + w * 0.05, by + bh, bx + w * 0.08, y + h * 0.95],
                fill=(60, 60, 60))
    d.rectangle([bx + w * 0.87, by + bh, bx + w * 0.90, y + h * 0.95],
                fill=(60, 60, 60))


def scene_venezuela(d, x, y, w, h):
    for i, c in enumerate([(252, 209, 22), (0, 56, 147), (207, 20, 43)]):
        d.rectangle([x, y + h * i / 3, x + w, y + h * (i + 1) / 3], fill=c)
    for i in range(9):
        cx = x + w * (0.08 + 0.105 * i)
        cy = y + h * 0.82
        r = max(2, w * 0.028)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(30, 30, 30))


def scene_italy(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(43, 58, 103))
    px, pw = x + w * 0.38, w * 0.24
    d.rectangle([px, y + h * 0.55, px + pw, y + h * 0.92], fill=(120, 72, 20))
    d.line([px + pw / 2, y + h * 0.30, px + pw / 2, y + h * 0.55],
           fill=(200, 200, 200), width=2)
    d.ellipse([px + pw / 2 - 3, y + h * 0.28, px + pw / 2 + 3, y + h * 0.34],
              fill=(220, 220, 220))
    for i in range(9):
        cx = x + w * (0.06 + 0.11 * i)
        cy = y + h * 0.94
        r = max(2, w * 0.026)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(15, 15, 20))


def scene_pakistan(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(217, 195, 154))
    d.polygon([(x, y + h), (x + w * 0.30, y + h * 0.25),
               (x + w * 0.60, y + h)], fill=(150, 110, 70))
    d.polygon([(x + w * 0.45, y + h), (x + w * 0.75, y + h * 0.15),
               (x + w, y + h)], fill=(120, 85, 55))
    d.polygon([(x + w * 0.22, y + h * 0.38), (x + w * 0.30, y + h * 0.25),
               (x + w * 0.38, y + h * 0.38)], fill=WHITE)
    tx, ty = x + w * 0.78, y + h * 0.30
    s = w * 0.13
    d.polygon([(tx, ty - s), (tx + s, ty + s * 0.8), (tx - s, ty + s * 0.8)],
              fill=(250, 204, 60), outline=(30, 30, 30))
    f = font("DejaVuSans-Bold.ttf", max(10, int(s * 0.9)))
    d.text((tx, ty + s * 0.15), "!", font=f, fill=(30, 30, 30), anchor="mm")


SCENES = {
    "gambia": scene_gambia,
    "f16": scene_f16,
    "forthood": scene_forthood,
    "ukraine": scene_ukraine,
    "saudi": scene_saudi,
    "crypto": scene_crypto,
    "qatar": scene_qatar,
    "india": scene_india,
    "aviation": scene_aviation,
    "bolivia": scene_bolivia,
    "venezuela": scene_venezuela,
    "italy": scene_italy,
    "pakistan": scene_pakistan,
}


# ------------------------------------------------------------- page sections

def section_masthead(d, data, x, y, w):
    kick = font("DejaVuSans-Bold.ttf", 15)
    d.text((x, y), data["kicker"], font=kick, fill=RED)
    bf = font("DejaVuSans-Bold.ttf", 13)
    bw = pill_width(data["badge"], bf)
    bx = x + w - bw
    pill(d, bx, y - 2, data["badge"], NAVY, bf)
    title_f = font("DejaVuSerif-Bold.ttf", 54)
    d.text((x, y + 20), data["title"], font=title_f, fill=INK)
    sub_f = font("DejaVuSans.ttf", 19)
    d.text((x, y + 78), data["subtitle"], font=sub_f, fill=(70, 70, 66))
    d.rectangle([x, y + 102, x + w, y + 105], fill=RED)
    return y + 112


def section_numbers(d, data, x, y, w):
    h = 42
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    label_w = 118
    f1 = font("DejaVuSans-Bold.ttf", 15)
    f2 = font("DejaVuSans-Bold.ttf", 11)
    d.text((x + 10, y + 5), "SATURDAY", font=f1, fill=YELLOW)
    d.text((x + 10, y + 23), "IN NUMBERS", font=f2, fill=WHITE)
    stats = data["numbers"]
    cell_w = (w - label_w) / len(stats)
    num_f = font("DejaVuSans-Bold.ttf", 23)
    cap_f = font("DejaVuSans.ttf", 10)
    for i, (num, cap) in enumerate(stats):
        cx = x + label_w + i * cell_w
        d.line([cx, y + 6, cx, y + h - 6], fill=(70, 100, 140), width=1)
        d.text((cx + 10, y + 3), num, font=num_f, fill=WHITE)
        d.text((cx + 10, y + 27), cap, font=cap_f, fill=(200, 210, 225))
    return y + h + 4


def section_leads(d, data, x, y, w):
    gap = 12
    card_w = (w - 2 * gap) // 3
    card_h = 236
    scene_h = 88
    kick_f = font("DejaVuSans-Bold.ttf", 12)
    head_f = font("DejaVuSerif-Bold.ttf", 23)
    body_f = font("DejaVuSans.ttf", 12)
    src_f = font("DejaVuSans.ttf", 10)
    badge_f = font("DejaVuSans-Bold.ttf", 10)
    for i, lead in enumerate(data["leads"]):
        cx = x + i * (card_w + gap)
        d.rectangle([cx, y, cx + card_w, y + card_h], fill=CARD,
                    outline=FAINT, width=1)
        SCENES[lead["scene"]](d, cx + 1, y + 1, card_w - 2, scene_h)
        ty = y + scene_h + 8
        d.text((cx + 10, ty), "LEAD \u2022 " + lead["region"], font=kick_f,
               fill=RED)
        ty += 18
        head_lines = wrap_text(lead["headline"], head_f, card_w - 20)[:2]
        ty = draw_lines(d, cx + 10, ty, head_lines, head_f, INK, 26)
        body_lines = wrap_text(lead["body"], body_f, card_w - 20)[:3]
        ty = draw_lines(d, cx + 10, ty + 3, body_lines, body_f, (50, 50, 48),
                        15)
        d.text((cx + 10, y + card_h - 20), lead["sources"], font=src_f,
               fill=GRAY)
        bw = pill_width(lead["badge"], badge_f)
        pill(d, cx + card_w - 10 - bw, y + card_h - 22, lead["badge"],
             BADGE_FILL[lead["badge"]], badge_f)
    return y + card_h + 8


def section_tiles(d, data, x, y, w):
    gap = 8
    tile_w = (w - 4 * gap) // 5
    tile_h = 116
    scene_h = 48
    reg_f = font("DejaVuSans-Bold.ttf", 11)
    head_f = font("DejaVuSans-Bold.ttf", 11)
    src_f = font("DejaVuSans.ttf", 9)
    badge_f = font("DejaVuSans-Bold.ttf", 9)
    for row in range(2):
        for col in range(5):
            tile = data["tiles"][row * 5 + col]
            tx = x + col * (tile_w + gap)
            ty = y + row * (tile_h + gap)
            d.rectangle([tx, ty, tx + tile_w, ty + tile_h], fill=CARD,
                        outline=FAINT, width=1)
            SCENES[tile["scene"]](d, tx + 1, ty + 1, tile_w - 2, scene_h)
            d.text((tx + 7, ty + scene_h + 4), tile["region"], font=reg_f,
                   fill=RED)
            head_lines = wrap_text(tile["headline"], head_f,
                                   tile_w - 14)[:2]
            draw_lines(d, tx + 7, ty + scene_h + 19, head_lines, head_f,
                       INK, 13)
            d.text((tx + 7, ty + tile_h - 14), tile["sources"], font=src_f,
                   fill=GRAY)
            bw = pill_width(tile["badge"], badge_f)
            pill(d, tx + tile_w - 6 - bw, ty + tile_h - 16, tile["badge"],
                 BADGE_FILL[tile["badge"]], badge_f, h=14)
    return y + 2 * tile_h + gap + 8


def section_regions(d, data, x, y, w):
    gap = 12
    col_w = (w - gap) // 2
    head_f = font("DejaVuSans-Bold.ttf", 11)
    item_f = font("DejaVuSans.ttf", 11)
    bottom = y
    for ci in range(2):
        cx = x + ci * (col_w + gap)
        cy = y
        for region in data["regions"][ci * 4:(ci + 1) * 4]:
            d.rectangle([cx, cy, cx + col_w, cy + 16], fill=region["color"])
            d.text((cx + 6, cy + 8), region["name"], font=head_f, fill=WHITE,
                   anchor="lm")
            cy += 16
            for item in region["items"]:
                lines = wrap_text("\u2022  " + item, item_f, col_w - 8)
                cy = draw_lines(d, cx + 4, cy, lines, item_f, INK, 12)
            cy += 1
        bottom = max(bottom, cy)
    return bottom + 4


def section_bottom(d, data, x, y, w):
    gap = 12
    col_w = (w - gap) // 2
    title_f = font("DejaVuSans-Bold.ttf", 10)
    small_f = font("DejaVuSans.ttf", 9)
    # --- map panel
    mx = x
    d.text((mx, y), "THE DAY ON THE MAP", font=title_f, fill=RED)
    d.text((mx + col_w, y), "PINS 1\u201313", font=small_f, fill=GRAY,
           anchor="ra")
    map_x, map_y = mx, y + 14
    map_w, map_h = col_w, 48
    d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h],
                fill=(223, 233, 236), outline=FAINT)
    for outline in data["continents"]:
        pts = [(map_x + (lo + 180) / 360 * map_w,
                map_y + (90 - la) / 180 * map_h) for (lo, la) in outline]
        d.polygon(pts, fill=(216, 201, 163))
    pin_f = font("DejaVuSans-Bold.ttf", 8)
    for num, (lo, la) in enumerate(data["pins"], start=1):
        px = map_x + (lo + 180) / 360 * map_w
        py = map_y + (90 - la) / 180 * map_h
        r = 7
        d.ellipse([px - r, py - r, px + r, py + r], fill=(198, 40, 40),
                  outline=WHITE, width=1)
        d.text((px, py), str(num), font=pin_f, fill=WHITE, anchor="mm")
    # --- timeline panel
    tx = x + col_w + gap
    d.text((tx, y), "THE DAY IN TIME", font=title_f, fill=RED)
    time_f = font("DejaVuSans-Bold.ttf", 10)
    ev_f = font("DejaVuSans.ttf", 10)
    ty = y + 14
    for when, what in data["timeline"]:
        d.text((tx, ty), when, font=time_f, fill=RED)
        d.text((tx + 92, ty), what, font=ev_f, fill=INK)
        ty += 12
    return y + 14 + 48 + 4


def section_datecheck(d, data, x, y, w):
    h = 22
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 205))
    f = fit_font(data["datecheck"], "DejaVuSans-Bold.ttf", w - 16, 11)
    d.text((x + w / 2, y + h / 2), data["datecheck"], font=f,
           fill=(120, 40, 40), anchor="mm")
    return y + h + 4


def section_footer(d, data, x, y, w):
    f = font("DejaVuSans.ttf", 9)
    draw_lines(d, x, y, data["footer"], f, GRAY, 12)
    return y + 26


def render_page(data):
    """Build the 1024x1024 front page image from the data dict."""
    img = Image.new("RGB", (1024, 1024), PAPER)
    d = ImageDraw.Draw(img)
    mx = 24
    cw = 1024 - 2 * mx
    y = 8
    y = section_masthead(d, data, mx, y, cw)
    y = section_numbers(d, data, mx, y, cw)
    y = section_leads(d, data, mx, y, cw)
    y = section_tiles(d, data, mx, y, cw)
    y = section_regions(d, data, mx, y, cw)
    y = section_bottom(d, data, mx, y, cw)
    y = section_datecheck(d, data, mx, y, cw)
    section_footer(d, data, mx, y, cw)
    return img
