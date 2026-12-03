#!/usr/bin/env python3
"""Draw the front page for 3 December 2026: "The World in One Day".

Every mark on the page is drawn from plain shapes with Pillow. There are no
photographs, no downloaded assets and no network access anywhere in this
file. Run it and it rebuilds ``entry.png`` (1024 x 1024) next to itself.
"""

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------------------
# Canvas and palette
# ---------------------------------------------------------------------------

SIZE = 1024
OUT_PATH = Path(__file__).resolve().parent / "entry.png"

PAPER = (245, 240, 225)      # newsprint cream
INK = (26, 26, 26)           # near-black for rules and text
RED = (164, 30, 34)          # dateline red
GREY = (96, 92, 84)          # secondary text
FAINT = (122, 118, 110)      # captions and footer
SKY = (216, 231, 240)        # pale blue used in the pictures
TAN = (216, 203, 178)        # dusty top band of the lead picture
SUN = (250, 205, 80)
ORANGE = (240, 120, 30)
DEEP_RED = (200, 40, 30)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")


def load_font(name, size):
    """Load a DejaVu face; fall back to Pillow's built-in font if missing."""
    try:
        return ImageFont.truetype(str(FONT_DIR / name), size)
    except OSError:
        return ImageFont.load_default()


class Fonts:
    """All the typefaces the page uses, loaded once."""

    def __init__(self):
        self.masthead = load_font("DejaVuSerif-Bold.ttf", 66)
        self.dateline = load_font("DejaVuSans-Bold.ttf", 21)
        self.subtitle = load_font("DejaVuSerif.ttf", 17)
        self.kicker = load_font("DejaVuSans-Bold.ttf", 18)
        self.headline = load_font("DejaVuSerif-Bold.ttf", 40)
        self.body = load_font("DejaVuSerif.ttf", 17)
        self.source = load_font("DejaVuSerif.ttf", 14)
        self.caption = load_font("DejaVuSerif.ttf", 14)
        self.section = load_font("DejaVuSerif-Bold.ttf", 20)
        self.place = load_font("DejaVuSans-Bold.ttf", 16)
        self.brief_head = load_font("DejaVuSerif-Bold.ttf", 19)
        self.brief_body = load_font("DejaVuSerif.ttf", 13)
        self.also = load_font("DejaVuSans-Bold.ttf", 18)
        self.bullet_lead = load_font("DejaVuSans-Bold.ttf", 15)
        self.bullet = load_font("DejaVuSerif.ttf", 15)
        self.footer = load_font("DejaVuSerif.ttf", 12)


# ---------------------------------------------------------------------------
# Text helpers
# ---------------------------------------------------------------------------

def text_width(draw, text, font):
    return draw.textlength(text, font=font)


def wrap_words(draw, text, font, max_width):
    """Greedy word wrap; returns a list of lines that fit in max_width."""
    lines = []
    current = ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if text_width(draw, trial, font) <= max_width or not current:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_lines(draw, x, y, lines, font, leading, fill=INK):
    """Draw stacked lines; returns the y just below the last line."""
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def draw_wrapped(draw, x, y, text, font, max_width, leading, fill=INK):
    """Wrap and draw a paragraph; returns the y just below it."""
    return draw_lines(draw, x, y, wrap_words(draw, text, font, max_width),
                      font, leading, fill)


def draw_centred(draw, cx, y, text, font, fill=INK):
    draw.text((cx - text_width(draw, text, font) / 2, y), text,
              font=font, fill=fill)


def draw_rule(draw, x0, x1, y, width=1, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------------------
# Small pictures (all shapes, no photos)
# ---------------------------------------------------------------------------

def starburst(draw, cx, cy, outer, inner, points, fill):
    """A jagged explosion star centred on (cx, cy)."""
    verts = []
    for i in range(points * 2):
        radius = outer if i % 2 == 0 else inner
        angle = math.pi * i / points - math.pi / 2
        verts.append((cx + radius * math.cos(angle),
                      cy + radius * math.sin(angle)))
    draw.polygon(verts, fill=fill)


def draw_lead_picture(draw, x, y, w, h):
    """Central Kyiv under fire: houses, a drone, smoke and an explosion."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY, outline=INK, width=2)
    # Dusty sky band along the top.
    draw.rectangle([x, y, x + w, y + 52], fill=TAN)
    # Sun, top left.
    draw.ellipse([x + 22, y + 14, x + 54, y + 46], fill=SUN)
    # Smoke puffs drifting over the rooftops.
    for sx, sy, r in [(x + 268, y + 34, 17), (x + 296, y + 20, 13),
                      (x + 330, y + 42, 12), (x + 240, y + 48, 10)]:
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(150, 148, 142))
    # Explosion over the tower block.
    starburst(draw, x + 302, y + 78, 44, 20, 10, ORANGE)
    starburst(draw, x + 302, y + 78, 28, 13, 10, DEEP_RED)
    draw.ellipse([x + 290, y + 66, x + 314, y + 90], fill=(250, 205, 80))
    # Drone, upper left.
    dx, dy = x + 96, y + 62
    draw.ellipse([dx - 16, dy - 5, dx + 16, dy + 5], fill=(70, 78, 88))
    draw.ellipse([dx - 5, dy - 4, dx + 5, dy + 4], fill=(40, 46, 54))
    for arm in (-1, 1):
        draw.line([(dx + arm * 14, dy), (dx + arm * 34, dy - 8)],
                  fill=INK, width=2)
        draw.ellipse([dx + arm * 34 - 12, dy - 12, dx + arm * 34 + 12, dy - 4],
                     fill=(120, 128, 136))
    draw.line([(dx, dy + 5), (dx, dy + 16)], fill=INK, width=2)
    # House with a red roof and a blue dome, left.
    draw.rectangle([x + 28, y + 132, x + 148, y + h], fill=(198, 164, 120))
    draw.polygon([(x + 18, y + 132), (x + 158, y + 132), (x + 88, y + 92)],
                 fill=(150, 50, 45))
    draw.ellipse([x + 74, y + 72, x + 102, y + 100], fill=(50, 70, 110))
    draw.rectangle([x + 78, y + 168, x + 98, y + h], fill=(90, 60, 40))
    for wx in (x + 40, x + 118):
        draw.rectangle([wx, y + 148, wx + 18, y + 172], fill=(210, 228, 238),
                       outline=INK, width=1)
    # Grey tower block with a flag, right.
    draw.rectangle([x + 182, y + 108, x + 340, y + h], fill=(172, 170, 162))
    draw.line([(x + 316, y + 82), (x + 316, y + 108)], fill=INK, width=2)
    draw.polygon([(x + 316, y + 82), (x + 338, y + 89), (x + 316, y + 96)],
                 fill=INK)
    for row in range(3):
        for col in range(3):
            wx = x + 196 + col * 48
            wy = y + 122 + row * 28
            draw.rectangle([wx, wy, wx + 26, wy + 18], fill=(214, 230, 240),
                           outline=INK, width=1)
    # Flames licking the bottom edge.
    for fx in (x + 160, x + 196, x + 232, x + 268, x + 304):
        draw.polygon([(fx - 12, y + h), (fx, y + h - 26), (fx + 12, y + h)],
                     fill=ORANGE)


def frame_thumb(draw, x, y, size, bg):
    draw.rectangle([x, y, x + size, y + size], fill=bg, outline=INK, width=2)


def thumb_train(draw, x, y, s):
    """Kim's armoured train, Beijing."""
    frame_thumb(draw, x, y, s, (222, 235, 242))
    draw.ellipse([x + 74, y + 10, x + 92, y + 28], fill=SUN)
    # Track.
    draw.rectangle([x + 6, y + 74, x + s - 6, y + 76], fill=INK)
    draw.rectangle([x + 6, y + 82, x + s - 6, y + 84], fill=INK)
    # Two carriages.
    for cx in (x + 10, x + 54):
        draw.rectangle([cx, y + 40, cx + 40, y + 74], fill=(46, 92, 150),
                       outline=INK, width=1)
        draw.rectangle([cx + 6, y + 48, cx + 16, y + 60], fill=(214, 230, 240))
        draw.rectangle([cx + 24, y + 48, cx + 34, y + 60], fill=(214, 230, 240))
    draw.ellipse([x + 20, y + 50, x + 30, y + 60], fill=DEEP_RED)
    for wx in (x + 20, x + 44, x + 64, x + 86):
        draw.ellipse([wx - 5, y + 76, wx + 5, y + 86], fill=INK)


def thumb_boat(draw, x, y, s):
    """A crowded migrant boat on the Atlantic, Mauritania."""
    frame_thumb(draw, x, y, s, (214, 232, 240))
    draw.rectangle([x, y + 58, x + s, y + s], fill=(170, 205, 225))
    # Hull and mast.
    draw.polygon([(x + 12, y + 48), (x + 88, y + 48), (x + 78, y + 66),
                  (x + 22, y + 66)], fill=(150, 105, 60))
    draw.line([(x + 50, y + 48), (x + 50, y + 22)], fill=INK, width=2)
    draw.polygon([(x + 50, y + 22), (x + 68, y + 30), (x + 50, y + 38)],
                 fill=(245, 245, 240))
    # People aboard.
    for px in range(x + 20, x + 84, 9):
        draw.ellipse([px, y + 38, px + 7, y + 45], fill=INK)
    # Waves.
    for wy in (y + 76, y + 86):
        for wx in range(x + 4, x + s - 8, 16):
            draw.arc([wx, wy, wx + 16, wy + 10], start=180, end=360,
                     fill=(30, 80, 130), width=2)


def thumb_globe(draw, x, y, s):
    """The globe and a laurel, Lebanon / the UN report."""
    frame_thumb(draw, x, y, s, (240, 236, 220))
    cx, cy, r = x + 50, y + 42, 30
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 180, 210),
                 outline=INK, width=1)
    for gx, gy, gr in [(cx - 12, cy - 8, 9), (cx + 12, cy + 10, 8),
                       (cx + 6, cy - 16, 6)]:
        draw.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], fill=(90, 160, 90))
    draw.arc([x + 14, y + 62, x + 46, y + 92], start=90, end=270,
             fill=(90, 160, 90), width=3)
    draw.arc([x + 54, y + 62, x + 86, y + 92], start=270, end=90,
             fill=(90, 160, 90), width=3)


def thumb_bus(draw, x, y, s):
    """A yellow school bus leaving a mountain road, Myanmar."""
    frame_thumb(draw, x, y, s, (238, 234, 214))
    draw.polygon([(x, y + 78), (x + s, y + 62), (x + s, y + s), (x, y + s)],
                 fill=(140, 180, 120))
    draw.polygon([(x, y + 84), (x + s, y + 68), (x + s, y + 80), (x, y + 96)],
                 fill=(90, 90, 90))
    # Bus body.
    draw.rectangle([x + 14, y + 34, x + 86, y + 66], fill=(245, 200, 40),
                   outline=INK, width=2)
    draw.polygon([(x + 40, y + 22), (x + 60, y + 22), (x + 50, y + 34)],
                 fill=ORANGE)
    for wx in (x + 20, x + 38, x + 56, x + 72):
        draw.rectangle([wx, y + 40, wx + 12, y + 52], fill=(214, 230, 240),
                       outline=INK, width=1)
    for wx in (x + 26, x + 70):
        draw.ellipse([wx - 6, y + 62, wx + 6, y + 74], fill=INK)


def thumb_capitol(draw, x, y, s):
    """The US Capitol dome, Washington."""
    frame_thumb(draw, x, y, s, (238, 234, 220))
    draw.rectangle([x + 14, y + 76, x + 86, y + 84], fill=(250, 250, 246),
                   outline=INK, width=1)
    draw.rectangle([x + 18, y + 62, x + 82, y + 76], fill=(250, 250, 246),
                   outline=INK, width=1)
    for cx in (x + 26, x + 40, x + 54, x + 68):
        draw.rectangle([cx, y + 62, cx + 6, y + 76], fill=(210, 205, 190))
    draw.pieslice([x + 32, y + 26, x + 68, y + 62], start=180, end=360,
                  fill=(250, 250, 246), outline=INK, width=1)
    draw.rectangle([x + 48, y + 16, x + 52, y + 28], fill=INK)
    draw.line([(x + 50, y + 16), (x + 50, y + 8)], fill=INK, width=1)
    draw.rectangle([x + 50, y + 8, x + 58, y + 14], fill=(60, 140, 80))


def thumb_ballot(draw, x, y, s):
    """A ballot box with a ticked paper, India."""
    frame_thumb(draw, x, y, s, (240, 236, 222))
    # Paper slip going in.
    draw.polygon([(x + 30, y + 18), (x + 62, y + 18), (x + 58, y + 44),
                  (x + 34, y + 44)], fill=(250, 250, 246), outline=INK)
    draw.line([(x + 38, y + 32), (x + 44, y + 38), (x + 56, y + 24)],
              fill=(60, 140, 80), width=3)
    # Box.
    draw.rectangle([x + 22, y + 46, x + 78, y + 84], fill=(46, 92, 150),
                   outline=INK, width=2)
    draw.rectangle([x + 38, y + 52, x + 62, y + 56], fill=(20, 40, 70))
    draw.rectangle([x + 22, y + 84, x + 78, y + 88], fill=(30, 50, 80))


THUMB_ARTISTS = {
    "train": thumb_train,
    "boat": thumb_boat,
    "globe": thumb_globe,
    "bus": thumb_bus,
    "capitol": thumb_capitol,
    "ballot": thumb_ballot,
}

# ---------------------------------------------------------------------------
# The stories
# ---------------------------------------------------------------------------

LEAD = {
    "kicker": "LEAD  \u00b7  KYIV, UKRAINE",
    "headline": "Russian strikes kill 25 across Ukraine; German embassy hit",
    "body": ("Drones hit central Kyiv on Wednesday, killing 10 in the "
             "capital and shattering windows at the German embassy. A strike "
             "on a Kharkiv bus station killed six more; over 90 were injured."),
    "source": "\u2014 BBC / Reuters, 3 December 2026",
    "caption": "Central Kyiv under fire on Wednesday.",
}

BRIEFS = [
    {
        "place": "BEIJING",
        "art": "train",
        "headline": "Kim ends first state visit to China in 44 years",
        "body": ("Xi Jinping vowed China\u2019s \u201cfirm support\u201d as Kim \u2014 "
                 "in Beijing since Tuesday aboard his armoured train \u2014 "
                 "heads home on Thursday after arriving on Tuesday."),
    },
    {
        "place": "MAURITANIA",
        "art": "boat",
        "headline": "224 dead as migrant boat capsizes off Mauritania",
        "body": ("Of 395 people aboard the boat from Bargny, Senegal, bound "
                 "for Spain\u2019s Canary Islands, 171 survived after it "
                 "capsized near Nouadhibou on Tuesday."),
    },
    {
        "place": "LEBANON",
        "art": "globe",
        "headline": "UN: Israel may have committed crimes against humanity",
        "body": ("A UN rights report finds Israeli forces committed war crimes "
                 "in Lebanon since March \u2014 and that Hezbollah attacks on "
                 "Israel were war crimes too."),
    },
    {
        "place": "MYANMAR",
        "art": "bus",
        "headline": "School bus plunges into ravine; 24 killed",
        "body": ("Ten students, three teachers and nine kitchen staff were "
                 "among the dead when the bus left a mountain road near "
                 "Mandalay."),
    },
    {
        "place": "WASHINGTON",
        "art": "capitol",
        "headline": "Nvidia chief faces Senate over chips reaching China",
        "body": ("Jensen Huang testifies before the Senate Banking Committee "
                 "on Thursday, after a 12-hour closed-door grilling on "
                 "Tuesday."),
    },
    {
        "place": "INDIA",
        "art": "ballot",
        "headline": "Modi\u2019s parliament-expansion bills clear first hurdle",
        "body": ("The Lok Sabha passed the Delimitation Bill by 363 votes to "
                 "166, the first step in a plan to redraw constituencies."),
    },
]

ALSO_TODAY = [
    ("SYRIA: ", "Trump cleared Syria for US military assistance, a further "
                "step toward normalising ties with Damascus."),
    ("CRICKET: ", "South Africa beat Bangladesh by six wickets in the first "
                  "one-day international of their series."),
    ("EU: ", "The bloc boarded a suspected Russian shadow-fleet ship in the "
             "latest move against Moscow\u2019s oil trade."),
    ("MARKETS: ", "The dollar hit a 19-month high as traders watch the yen."),
]

FOOTER = ("Sources: BBC, Reuters, AP and wire reports of 3 December 2026"
          "  \u00b7  Drawn entirely with code \u2014 no photographs")

# ---------------------------------------------------------------------------
# Page assembly
# ---------------------------------------------------------------------------

MARGIN = 36
RIGHT = SIZE - MARGIN


def draw_masthead(draw, fonts):
    draw_centred(draw, SIZE // 2, 24, "THE WORLD IN ONE DAY",
                 fonts.masthead)
    draw_rule(draw, MARGIN, RIGHT, 100, width=3)
    draw_centred(draw, SIZE // 2, 108,
                 "THURSDAY 3 DECEMBER 2026  \u00b7  ONE DAY, ONE PAGE",
                 fonts.dateline, fill=RED)
    draw_centred(draw, SIZE // 2, 134,
                 "The day\u2019s world news, summed up in a single picture",
                 fonts.subtitle, fill=GREY)
    draw_rule(draw, MARGIN, RIGHT, 160)


def draw_lead(draw, fonts):
    top = 168
    draw.text((MARGIN, top), LEAD["kicker"], font=fonts.kicker, fill=RED)
    y = draw_wrapped(draw, MARGIN, top + 24, LEAD["headline"],
                     fonts.headline, 560, 46)
    y = draw_wrapped(draw, MARGIN, y + 8, LEAD["body"], fonts.body, 560, 22)
    draw.text((MARGIN, y + 8), LEAD["source"], font=fonts.source, fill=GREY)
    # Picture on the right of the lead story.
    pic_x, pic_y, pic_w, pic_h = 620, top, 368, 210
    draw_lead_picture(draw, pic_x, pic_y, pic_w, pic_h)
    draw.text((pic_x, pic_y + pic_h + 6), LEAD["caption"],
              font=fonts.caption, fill=GREY)


def draw_brief(draw, fonts, item, x, y, col_w):
    thumb = 100
    THUMB_ARTISTS[item["art"]](draw, x, y, thumb)
    tx = x + thumb + 12
    tw = col_w - thumb - 12 - 8
    draw.text((tx, y), item["place"], font=fonts.place, fill=RED)
    y2 = draw_wrapped(draw, tx, y + 20, item["headline"],
                      fonts.brief_head, tw, 23)
    draw_wrapped(draw, tx, y2 + 4, item["body"], fonts.brief_body, tw, 15)


def draw_also_today(draw, fonts, y):
    draw.text((MARGIN, y), "ALSO TODAY", font=fonts.also, fill=RED)
    y += 26
    for lead_in, rest in ALSO_TODAY:
        # First line starts after the bold lead-in; later lines use the
        # full width. Wrap the remainder word by word by hand.
        lead_w = text_width(draw, lead_in, fonts.bullet_lead)
        first_w = RIGHT - MARGIN - lead_w
        words = rest.split()
        lines = []
        current = ""
        limit = first_w
        for word in words:
            trial = word if not current else current + " " + word
            if text_width(draw, trial, fonts.bullet) <= limit or not current:
                current = trial
            else:
                lines.append(current)
                current = word
                limit = RIGHT - MARGIN
        if current:
            lines.append(current)
        draw.text((MARGIN, y), "\u2022  " + lead_in, font=fonts.bullet_lead,
                  fill=INK)
        bullet_x = MARGIN + text_width(draw, "\u2022  ", fonts.bullet_lead)
        draw.text((bullet_x + lead_w, y), lines[0], font=fonts.bullet,
                  fill=INK)
        y += 19
        for extra in lines[1:]:
            draw.text((bullet_x, y), extra, font=fonts.bullet, fill=INK)
            y += 19
    return y


def build_poster():
    fonts = Fonts()
    img = Image.new("RGB", (SIZE, SIZE), PAPER)
    draw = ImageDraw.Draw(img)

    # Double rule frame around the whole page.
    draw.rectangle([10, 10, SIZE - 11, SIZE - 11], outline=INK, width=3)
    draw.rectangle([18, 18, SIZE - 19, SIZE - 19], outline=INK, width=1)

    draw_masthead(draw, fonts)
    draw_lead(draw, fonts)

    # "The day in brief": six stories in two columns, three rows.
    draw_rule(draw, MARGIN, RIGHT, 458, width=2)
    draw.text((MARGIN, 466), "THE DAY IN BRIEF", font=fonts.section, fill=INK)
    draw_rule(draw, MARGIN, RIGHT, 494)
    col_w = (RIGHT - MARGIN) // 2
    row_y = [502, 620, 738]
    for i, item in enumerate(BRIEFS):
        col = i % 2
        row = i // 2
        draw_brief(draw, fonts, item, MARGIN + col * col_w, row_y[row], col_w)

    draw_rule(draw, MARGIN, RIGHT, 864)
    end_y = draw_also_today(draw, fonts, 872)
    draw_centred(draw, SIZE // 2, end_y + 8, FOOTER, fonts.footer, fill=FAINT)
    return img


def main():
    poster = build_poster()
    poster.save(OUT_PATH, format="PNG", optimize=True)
    print(f"Wrote {OUT_PATH} ({poster.size[0]}x{poster.size[1]})")


if __name__ == "__main__":
    main()
