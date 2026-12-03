"""Draw the front page for Thursday 3 December 2026.

A deterministic newspaper-style poster built entirely from Pillow shapes:
no network, no downloaded images, no randomness. Running gen_poster.py
writes entry.png (1024x1024). Two runs produce identical bytes.
"""

import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
RED = (164, 30, 34)
BLUE = (31, 78, 121)
GREY = (96, 90, 80)
RULE = (26, 26, 26)
LIGHT = (233, 226, 212)
ORANGE = (214, 110, 30)
GOLD = (176, 141, 45)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap measured with the real font."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, fill=INK):
    """Draw wrapped paragraph, return y after the last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, y, x1, width=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- illustrations
def draw_kyiv(d, x, y, w, h):
    """Kyiv skyline: opera house dome, embassy with flag, drone and blast."""
    d.rectangle([x, y, x + w, y + h], fill=(223, 232, 238), outline=INK, width=2)
    # dusk sky band + sun
    d.rectangle([x, y, x + w, y + 58], fill=(196, 178, 158))
    d.ellipse([x + 18, y + 12, x + 48, y + 42], fill=(240, 200, 90))
    # blast starburst, upper right
    cx, cy = x + w - 78, y + 78
    pts = []
    for i in range(16):
        ang = math.pi * i / 8
        r = 50 if i % 2 == 0 else 23
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.polygon(pts, fill=(232, 120, 40), outline=(150, 40, 20), width=2)
    d.ellipse([cx - 19, cy - 19, cx + 19, cy + 19], fill=(245, 190, 60))
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(164, 30, 34))
    # smoke puffs
    for sx, sy, sr in [(cx - 56, cy - 32, 13), (cx - 36, cy - 50, 16),
                       (cx + 42, cy - 38, 12), (cx + 60, cy - 16, 10)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 118, 112))
    # drone silhouette, upper left
    dx, dy = x + 66, y + 62
    d.ellipse([dx - 16, dy - 8, dx + 16, dy + 8], fill=(70, 90, 110), outline=INK, width=2)
    for ax, ay in [(dx - 26, dy - 16), (dx + 26, dy - 16), (dx - 26, dy + 16), (dx + 26, dy + 16)]:
        d.line([(dx, dy), (ax, ay)], fill=INK, width=2)
        d.line([(ax - 10, ay), (ax + 10, ay)], fill=INK, width=2)
    # skyline: opera house with dome (left), embassy block (right)
    base = y + h
    # opera house
    d.rectangle([x + 22, base - 92, x + 152, base], fill=(196, 164, 128), outline=INK, width=2)
    d.polygon([(x + 30, base - 92), (x + 87, base - 132), (x + 144, base - 92)],
              fill=(150, 50, 44), outline=INK, width=2)
    d.ellipse([x + 72, base - 146, x + 102, base - 118], fill=(31, 78, 121), outline=INK, width=2)
    for wx in (x + 38, x + 118):
        d.rectangle([wx, base - 62, wx + 22, base - 34], fill=(220, 232, 238),
                    outline=INK, width=2)
    d.rectangle([x + 76, base - 58, x + 98, base], fill=(84, 58, 40), outline=INK, width=2)
    # embassy block with flag
    d.rectangle([x + 176, base - 118, x + 322, base], fill=(180, 176, 164),
                outline=INK, width=2)
    for fy in (base - 104, base - 74, base - 44):
        for fx in (x + 190, x + 226, x + 262, x + 296):
            d.rectangle([fx, fy, fx + 18, fy + 18], fill=(220, 232, 238),
                        outline=INK, width=1)
    d.line([(x + 186, base - 118), (x + 186, base - 152)], fill=INK, width=3)
    d.polygon([(x + 186, base - 152), (x + 220, base - 144), (x + 186, base - 136)],
              fill=(0, 0, 0))
    d.polygon([(x + 186, base - 152), (x + 220, base - 144), (x + 186, base - 136)],
              outline=(200, 160, 0), width=1)
    # flames at the foot of the embassy
    for fx, fh in [(x + 190, 16), (x + 216, 22), (x + 246, 14), (x + 276, 20)]:
        d.polygon([(fx, base), (fx + 8, base - fh), (fx + 16, base)],
                  fill=(232, 120, 40), outline=(150, 40, 20), width=1)


def draw_train(d, x, y, w, h):
    """Armoured train crossing a bridge (Beijing)."""
    d.rectangle([x, y, x + w, y + h], fill=LIGHT, outline=INK, width=2)
    cx, cy = x + w // 2, y + h // 2
    # sky + sun
    d.rectangle([x, y, x + w, y + 30], fill=(183, 205, 219))
    d.ellipse([x + w - 26, y + 6, x + w - 10, y + 22], fill=(240, 200, 90))
    # bridge
    d.rectangle([x + 6, cy + 16, x + w - 6, cy + 24], fill=(120, 110, 96), outline=INK, width=1)
    for bx in range(x + 12, x + w - 12, 16):
        d.line([(bx, cy + 24), (bx, cy + 34)], fill=INK, width=2)
    # locomotive + carriage
    d.rectangle([cx - 38, cy - 16, cx + 6, cy + 16], fill=(31, 78, 121), outline=INK, width=2)
    d.rectangle([cx + 10, cy - 12, cx + 40, cy + 16], fill=(70, 110, 150), outline=INK, width=2)
    d.polygon([(cx - 38, cy - 16), (cx - 28, cy - 26), (cx + 6, cy - 26), (cx + 6, cy - 16)],
              fill=(31, 78, 121), outline=INK, width=2)
    for wx in (cx - 30, cx - 12, cx + 16, cx + 28):
        d.rectangle([wx, cy - 8, wx + 10, cy + 2], fill=(220, 232, 238), outline=INK, width=1)
    d.ellipse([cx - 26, cy + 10, cx - 16, cy + 20], fill=(20, 20, 20))
    d.ellipse([cx + 24, cy + 10, cx + 34, cy + 20], fill=(20, 20, 20))
    # red star on the locomotive
    d.ellipse([cx - 22, cy - 26, cx - 10, cy - 14], fill=RED, outline=INK, width=1)


def draw_boat(d, x, y, w, h):
    """Overloaded boat on heavy waves (Mauritania)."""
    d.rectangle([x, y, x + w, y + h], fill=LIGHT, outline=INK, width=2)
    cx, cy = x + w // 2, y + h // 2
    # sky
    d.rectangle([x, y, x + w, y + 34], fill=(183, 205, 219))
    # waves
    for wy in (cy + 26, cy + 38):
        for wx in range(x + 4, x + w - 4, 24):
            d.arc([wx, wy - 8, wx + 24, wy + 8], start=180, end=360, fill=BLUE, width=3)
    # hull, listing to one side
    d.polygon([(cx - 38, cy - 4), (cx + 38, cy - 10), (cx + 30, cy + 16),
               (cx - 30, cy + 18)], fill=(120, 84, 50), outline=INK, width=2)
    # passengers
    for px, py in [(cx - 26, cy - 12), (cx - 12, cy - 14), (cx + 2, cy - 14),
                   (cx + 16, cy - 14), (cx + 28, cy - 12), (cx - 4, cy - 22)]:
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(26, 26, 26))
    # mast + tattered sail
    d.line([(cx + 4, cy - 14), (cx + 4, cy - 38)], fill=INK, width=2)
    d.polygon([(cx + 4, cy - 38), (cx + 24, cy - 26), (cx + 4, cy - 22)],
              fill=(220, 220, 210), outline=INK, width=1)


def draw_globe(d, x, y, w, h):
    """Globe with olive branches (UN / Lebanon report)."""
    d.rectangle([x, y, x + w, y + h], fill=LIGHT, outline=INK, width=2)
    cx, cy = x + w // 2, y + h // 2
    d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=(120, 170, 210), outline=BLUE, width=2)
    d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], outline=INK, width=2)
    # landmasses (abstract)
    d.ellipse([cx - 20, cy - 18, cx + 2, cy + 2], fill=(90, 150, 90))
    d.ellipse([cx + 4, cy + 6, cx + 22, cy + 22], fill=(90, 150, 90))
    # latitude / longitude lines
    d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], outline=(255, 255, 255), width=1)
    d.line([(cx, cy - 30), (cx, cy + 30)], fill=(255, 255, 255), width=1)
    d.line([(cx - 30, cy), (cx + 30, cy)], fill=(255, 255, 255), width=1)
    # olive branches below
    d.arc([cx - 34, cy + 14, cx - 2, cy + 40], start=90, end=270, fill=(90, 150, 90), width=3)
    d.arc([cx + 2, cy + 14, cx + 34, cy + 40], start=270, end=90, fill=(90, 150, 90), width=3)


def draw_bus(d, x, y, w, h):
    """School bus on a mountain road (Myanmar)."""
    d.rectangle([x, y, x + w, y + h], fill=LIGHT, outline=INK, width=2)
    cx, cy = x + w // 2, y + h // 2
    # mountains
    d.polygon([(x, y + h), (x + 18, cy - 8), (x + 48, y + h)], fill=(150, 178, 140))
    d.polygon([(x + w, y + h), (x + w - 20, cy - 14), (x + w - 52, y + h)], fill=(134, 164, 126))
    # road
    d.polygon([(x, cy + 30), (x + w, cy + 22), (x + w, cy + 34), (x, cy + 42)],
              fill=(90, 88, 84))
    # bus body
    d.rectangle([cx - 36, cy - 16, cx + 36, cy + 12], fill=(240, 200, 60), outline=INK, width=2)
    d.rectangle([cx - 36, cy - 16, cx + 36, cy - 6], fill=(240, 200, 60), outline=INK, width=1)
    for wx in (cx - 28, cx - 12, cx + 4, cx + 20):
        d.rectangle([wx, cy - 12, wx + 10, cy - 2], fill=(220, 232, 238), outline=INK, width=1)
    d.rectangle([cx + 24, cy - 2, cx + 36, cy + 12], fill=(200, 60, 40), outline=INK, width=1)
    d.ellipse([cx - 26, cy + 10, cx - 14, cy + 22], fill=(20, 20, 20))
    d.ellipse([cx + 18, cy + 10, cx + 30, cy + 22], fill=(20, 20, 20))
    # warning triangle
    d.polygon([(cx - 2, cy - 30), (cx + 10, cy - 12), (cx - 14, cy - 12)],
              fill=(232, 120, 40), outline=INK, width=1)
    d.text((cx - 4, cy - 26), "!", font=font(SANS_B, 10), fill=INK)


def draw_capitol(d, x, y, w, h):
    """US Capitol dome (Washington)."""
    d.rectangle([x, y, x + w, y + h], fill=LIGHT, outline=INK, width=2)
    cx = x + w // 2
    # dome
    d.pieslice([cx - 26, y + 12, cx + 26, y + 56], start=180, end=360, fill=(250, 248, 240),
               outline=INK, width=2)
    d.rectangle([cx - 2, y + 4, cx + 2, y + 14], fill=INK)
    d.ellipse([cx - 4, y + 2, cx + 4, y + 8], fill=GOLD)
    # drum + wings
    d.rectangle([cx - 30, y + 52, cx + 30, y + 62], fill=(250, 248, 240), outline=INK, width=2)
    d.rectangle([cx - 40, y + 62, cx + 40, y + h - 16], fill=(250, 248, 240), outline=INK, width=2)
    for colx in (cx - 30, cx - 10, cx + 10, cx + 30):
        d.line([(colx, y + 66), (colx, y + h - 22)], fill=INK, width=2)
    d.rectangle([cx - 44, y + h - 16, cx + 44, y + h - 10], fill=(120, 110, 96), outline=INK, width=1)
    # chip motif: small green circuit square
    d.rectangle([x + 8, y + 8, x + 24, y + 24], fill=(30, 130, 60), outline=INK, width=1)
    d.rectangle([x + 12, y + 12, x + 20, y + 20], fill=(20, 90, 40))


def draw_ballot(d, x, y, w, h):
    """Ballot box with a ticked slip (India)."""
    d.rectangle([x, y, x + w, y + h], fill=LIGHT, outline=INK, width=2)
    cx = x + w // 2
    d.polygon([(cx - 26, y + 28), (cx - 14, y + 12), (cx + 18, y + 12), (cx + 6, y + 28)],
              fill=(250, 250, 250), outline=INK, width=2)
    d.line([(cx - 4, y + 18), (cx + 2, y + 24), (cx + 12, y + 14)], fill=(30, 130, 60), width=3)
    d.rectangle([cx - 34, y + 44, cx + 34, y + h - 14], fill=(70, 90, 130), outline=INK, width=2)
    d.rectangle([cx - 18, y + 44, cx + 18, y + 52], fill=(20, 20, 20))
    d.rectangle([cx - 22, y + 64, cx + 22, y + 70], fill=(255, 255, 255))
    d.rectangle([cx - 22, y + 76, cx + 22, y + 82], fill=(255, 255, 255))


# ---------------------------------------------------------------- front page
STORIES = [
    ("BEIJING", "Kim ends first state visit to China in 44 years",
     "Xi Jinping vowed China’s “firm support” as Kim — in Beijing since "
     "Tuesday aboard his armoured train — heads home on Thursday, the first "
     "such state visit since 1982.",
     draw_train),
    ("MAURITANIA", "224 dead as migrant boat capsizes off Mauritania",
     "Of 395 people aboard the boat from Bargny, Senegal, bound for Spain’s Canary "
     "Islands, 171 survived after it capsized near Nouadhibou on Tuesday.",
     draw_boat),
    ("LEBANON", "UN: Israel may have committed crimes against humanity",
     "A UN rights report finds reasonable grounds that Israeli forces committed war "
     "crimes in Lebanon since March — and that Hezbollah attacks on Israel were war "
     "crimes too.",
     draw_globe),
    ("MYANMAR", "School bus plunges into ravine; 24 killed",
     "Ten students, three teachers and nine kitchen staff were among the dead when "
     "the bus from Pyin Oo Lwin to Mandalay left a mountain road on Sunday evening.",
     draw_bus),
    ("WASHINGTON", "Nvidia chief faces Senate over chips reaching China",
     "Jensen Huang testifies before the Senate Banking Committee on Thursday, after "
     "a 12-hour closed-door grilling on Tuesday over how Nvidia AI chips ended up "
     "in China.",
     draw_capitol),
    ("INDIA", "Modi’s parliament-expansion bills clear first hurdle",
     "The Lok Sabha passed the Delimitation Bill by 363 votes to 166, the first "
     "step in a plan to redraw constituencies and expand parliament.",
     draw_ballot),
]

ALSO_TODAY = [
    "SYRIA: President Trump cleared Syria to receive US military assistance, a "
    "further step toward normalising ties with Damascus.",
    "CRICKET: South Africa beat Bangladesh by six wickets in the first one-day "
    "international of their series.",
    "EU: the bloc boarded a suspected Russian shadow-fleet ship in the latest move "
    "against Moscow’s sanctions-busting oil trade.",
    "MARKETS: the dollar hit a 19-month high as traders watch the yen.",
]


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 32  # margin
    d.rectangle([M - 8, M - 8, W - M + 8, H - M + 8], outline=INK, width=2)
    d.rectangle([M - 3, M - 3, W - M + 3, H - M + 3], outline=INK, width=1)

    # ---- masthead
    f_mast = font(SERIF_B, 58)
    f_date = font(SANS_B, 17)
    f_tag = font(SANS, 15)
    title = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(title, font=f_mast)) / 2, 36), title, font=f_mast, fill=INK)
    rule(d, M + 8, 112, W - M - 8, 3)
    dateline = "THURSDAY 3 DECEMBER 2026  ·  ONE DAY, ONE PAGE"
    d.text(((W - d.textlength(dateline, font=f_date)) / 2, 122), dateline,
           font=f_date, fill=RED)
    tag = "The day's world news, summed up in a single picture"
    d.text(((W - d.textlength(tag, font=f_tag)) / 2, 146), tag, font=f_tag, fill=GREY)
    rule(d, M + 8, 172, W - M - 8, 2)

    # ---- lead story
    f_kick = font(SANS_B, 15)
    f_head = font(SERIF_B, 36)
    f_deck = font(SANS, 17)
    lx, ly = M + 8, 184
    d.text((lx, ly), "LEAD  ·  KYIV, UKRAINE", font=f_kick, fill=RED)
    head = "Russian strikes kill 25 across Ukraine; German embassy hit"
    y = ly + 26
    for line in wrap(d, head, f_head, 560):
        d.text((lx, y), line, font=f_head, fill=INK)
        y += 44
    deck = ("Drones hit central Kyiv on Wednesday, killing 10 in the capital "
            "and shattering windows at the German embassy. A strike on a "
            "Kharkiv bus station killed six more; over 90 were injured.")
    y = para(d, lx, y + 8, deck, f_deck, 560, 23)
    d.text((lx, y + 6), "— BBC / Reuters, 3 December 2026", font=font(SANS, 13), fill=GREY)

    # lead illustration, right of the text
    ix, iy, iw, ih = 632, 184, 352, 232
    draw_kyiv(d, ix, iy, iw, ih)
    d.text((ix, iy + ih + 8), "Central Kyiv under fire on Wednesday.",
           font=font(SANS, 13), fill=GREY)

    rule(d, M + 8, 442, W - M - 8, 2)

    # ---- supporting grid: 2 columns x 3 rows
    f_sec = font(SANS_B, 15)
    d.text((M + 8, 452), "THE DAY IN BRIEF", font=f_sec, fill=INK)
    rule(d, M + 8, 476, W - M - 8, 1)
    f_ck = font(SANS_B, 12)
    f_ch = font(SERIF_B, 19)
    f_cb = font(SANS, 12)
    cell_w, cell_h = 464, 124
    gx0, gy0 = M + 8, 484
    for i, (kicker, headline, body, art) in enumerate(STORIES):
        cx = gx0 + (i % 2) * (cell_w + 16)
        cy = gy0 + (i // 2) * (cell_h + 6)
        art(d, cx, cy + 4, 96, 96)
        tx = cx + 108
        d.text((tx, cy + 2), kicker, font=f_ck, fill=RED)
        hy = cy + 20
        for line in wrap(d, headline, f_ch, cell_w - 108):
            d.text((tx, hy), line, font=f_ch, fill=INK)
            hy += 23
        para(d, tx, hy + 2, body, f_cb, cell_w - 108, 16)
        if i % 2 == 0:
            d.line([(cx + cell_w + 8, cy), (cx + cell_w + 8, cy + cell_h - 8)],
                   fill=(200, 192, 176), width=1)
        if i < 4:
            rule(d, cx, cy + cell_h - 2, cx + cell_w, 1, fill=(200, 192, 176))

    # ---- also today strip
    ay = gy0 + 3 * cell_h + 2 * 6 + 8
    rule(d, M + 8, ay, W - M - 8, 2)
    d.text((M + 8, ay + 10), "ALSO TODAY", font=f_sec, fill=RED)
    f_at = font(SANS, 12)
    y = ay + 34
    for item in ALSO_TODAY:
        y = para(d, M + 8, y, "•  " + item, f_at, W - 2 * M - 16, 16)
        y += 2

    # ---- footer
    fy = H - M - 12
    foot = "Sources: BBC, Reuters, AP and wire reports of 3 December 2026  ·  Drawn entirely with code — no photographs"
    d.text(((W - d.textlength(foot, font=font(SANS, 10))) / 2, fy), foot,
           font=font(SANS, 10), fill=GREY)
    return img


if __name__ == "__main__":
    build().save("entry.png")
    print("entry.png written")
