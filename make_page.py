#!/usr/bin/env python3
"""Compose entry.png for make.fun bounty news-image-20261129.

Builds a one-page broadsheet front page for Sunday 29 November 2026:
a newspaper nameplate, a lead story, four illustrated stories, a world
map with numbered story locations beside six small illustrated stories,
a three-column text grid, an in-brief list, a sport and markets strip,
and a date-check panel that names what was verified and what was
deliberately left out. Illustrations live in assets/ as JPEG files and
are centre-cropped into their frames; the map is map.png in assets/.
Everything is drawn with Pillow at build time; the finished page is
written to entry.png beside this script (1024x1024, under the bounty's
1 MiB gate).

Run:  python3 make_page.py
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "assets"
OUT = HERE / "entry.png"

W = H = 1024
MARGIN = 24
RIGHT = W - MARGIN

WHITE = (255, 255, 255)
INK = (18, 15, 12)
GREY = (96, 90, 82)
RED = (163, 22, 33)
NAVY = (20, 51, 92)
TEAL = (15, 94, 92)
BLACK = (12, 10, 8)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


def wrap(draw: ImageDraw.ImageDraw, text: str, fnt, max_w: int, max_lines: int):
    """Greedy word wrap to max_w pixels; returns at most max_lines lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
        if len(lines) == max_lines:
            break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def crop_to(img: Image.Image, w: int, h: int) -> Image.Image:
    """Centre-crop img to cover a w x h frame, then resize to it."""
    scale = max(w / img.width, h / img.height)
    resized = img.resize((round(img.width * scale), round(img.height * scale)),
                         Image.LANCZOS)
    x = (resized.width - w) // 2
    y = (resized.height - h) // 2
    return resized.crop((x, y, x + w, y + h))


def paste_picture(page, draw, name, x, y, w, h):
    img = Image.open(ASSETS / name).convert("RGB")
    page.paste(crop_to(img, w, h), (x, y))
    draw.rectangle([x, y, x + w - 1, y + h - 1], outline=INK, width=1)


def section_bar(draw, x, y, w, label):
    draw.rectangle([x, y, x + w, y + 20], fill=BLACK)
    draw.text((x + 8, y + 3), label, font=font(SANS_B, 12), fill=WHITE)
    return y + 28


def story_head(draw, x, y, w, headline, summary, head_size=12, sum_size=10):
    """Text-grid story: one bold headline line, one summary line."""
    hf = font(SERIF_B, head_size)
    sf = font(SANS, sum_size)
    lines = wrap(draw, headline, hf, w, 1)
    y = draw_lines(draw, lines, x, y, hf, INK, head_size + 4)
    lines = wrap(draw, summary, sf, w, 1)
    y = draw_lines(draw, lines, x, y + 1, sf, (46, 40, 34), sum_size + 4)
    return y


def illustrated(draw, page, x, y, w, picture, kicker, colour, headline,
                summary, img_h=100, head_size=15, sum_size=11, sum_lines=2):
    """Picture on top, kicker, headline and summary below."""
    paste_picture(page, draw, picture, x, y, w, img_h)
    y += img_h + 5
    draw.text((x, y), kicker, font=font(SANS_B, 12), fill=colour)
    y += 16
    hf = font(SERIF_B, head_size)
    y = draw_lines(draw, wrap(draw, headline, hf, w, 2), x, y, hf, INK,
                   head_size + 4)
    sf = font(SANS, sum_size)
    y = draw_lines(draw, wrap(draw, summary, sf, w, sum_lines), x, y + 2, sf,
                   (46, 40, 34), sum_size + 4)
    return y


# ---------------------------------------------------------------- stories
# Every story was first reported on Sunday 29 November 2026, checked
# against wire and outlet datelines. Sources named in the README.
LEAD = {
    "kicker": "SPAIN  -  THE DAY'S TOP STORY",
    "headline": "Spain swings right: PP and Vox win a majority",
    "summary": ("Pedro Sanchez conceded after the People's Party won 133 seats "
                "and Vox 52, above the 176 needed for a majority. Turnout was "
                "the highest in decades. (Guardian, CBS)"),
    "img": "spain-election.jpg",
}

ROW_A = [
    {"img": "hormuz-tankers.jpg", "kicker": "STRAIT OF HORMUZ  -  CONFLICT",
     "colour": RED, "headline": "Two tankers hit mines in Hormuz",
     "summary": "Iran's Guards said two tankers struck mines; US forces disabled a ship breaching the blockade. (Middle East Eye, CBS)"},
    {"img": "ukraine-drones.jpg", "kicker": "UKRAINE  -  CONFLICT",
     "colour": RED, "headline": "Russia says 1,246 drones downed in a night",
     "summary": "Strikes across Ukraine killed at least 10 people, including in Zaporizhzhia, Odesa and Kharkiv. (CBS, Euronews)"},
    {"img": "taiwan-vote.jpg", "kicker": "TAIWAN  -  ASIA",
     "colour": TEAL, "headline": "DPP gains in local elections; KMT holds Taipei",
     "summary": "Voters backed ending the nuclear-free policy; Beijing said reunification cannot be stopped. (BBC)"},
    {"img": "pakistan-troops.jpg", "kicker": "SAUDI ARABIA  -  CONFLICT",
     "colour": RED, "headline": "Pakistan sends troops to defend Saudi Arabia",
     "summary": "First deployment under the August pact, after Houthi strikes on Jeddah. (PBS, BBC)"},
]

MAP_SMALL = [
    {"img": "afghan-school.jpg", "headline": "School blast toll rises to 10 students"},
    {"img": "georgia-rally.jpg", "headline": "Tens of thousands rally in Tbilisi for EU path"},
    {"img": "crete-migrants.jpg", "headline": "2,000 migrants reach Crete in a day"},
    {"img": "swiss-vote.jpg", "headline": "Swiss ease arms exports, ban loud fireworks"},
    {"img": "measles-vaccine.jpg", "headline": "Measles deaths hit a historic low, WHO says"},
    {"img": "qatar-gp.jpg", "headline": "Antonelli wins the Qatar Grand Prix"},
]

GRID = [
    ("Eisenkot ends unity talks with Netanyahu",
     "Rejected a rotating premiership. (Al Jazeera)"),
    ("Israel approves pilot Gaza stabilisation force",
     "First deployment under the US plan. (France 24)"),
    ("Duterte's ICC trial opens on Monday",
     "Faces charges over his drug war. (CBC, BBC)"),
    ("Myanmar airstrikes kill 60+, hit wedding",
     "Hit a wedding venue, a market and homes. (Al Jazeera)"),
    ("Drone attacks kill 14 in West Kordofan",
     "Blamed on army-operated drones. (The Hindu)"),
    ("11 coal miners killed in Balochistan",
     "No group has claimed responsibility. (Al Jazeera)"),
]

IN_BRIEF = [
    "Bangladesh clashes kill 2 ahead of Hasina return (Hindu)",
    "S&P cuts France's outlook to negative (France 24)",
    "Largest US bank failure since 2024 (Guardian)",
    "China: reunification cannot be stopped (Al Jazeera)",
    "SpaceX denies Iran used Starlink in attacks (CNBC)",
    "Europe plans first crewed spaceflights (Guardian)",
    "OPEC+ set to hold oil output steady (National)",
    "Qatar LNG still badly reduced; IEA warns on gas (BBC)",
    "Iran's rial hits 3 million to the dollar (BBC Persian)",
    "Laos leaves the UN least-developed list (SCMP)",
    "Japan's births rise for first time in 11 years (Japan Times)",
    "Dangote refinery plans Africa's biggest IPO (CNBC)",
    "Palmeiras win the Copa Libertadores (FIFA)",
    "France win the first Nations Championship (RFI)",
    "Bondi hero takes top bravery honour (BBC)",
    "100+ aftershocks rattle LA after M5.0 quake (BBC)",
    "Ebola deaths pass 6,000 in DR Congo (Africanews)",
    "Estonia closes last Russia bus link Dec. 1 (France 24)",
    "MSF demands action over Gaza clinic deaths (UN News)",
    "Israel seeks first death penalty under new law (SCMP)",
]

MAP_LEGEND = [
    "1 Madrid  2 Hormuz  3 Zaporizhzhia  4 Jeddah  5 Taipei  6 Asadabad  7 Tbilisi  8 Crete",
    "9 Switzerland  10 Bologna  11 The Hague  12 Kohlu  13 W. Kordofan  14 Melbourne  15 Gopalganj",
]

COVERAGE = "38 DATED STORIES  -  11 REGIONS  -  16 FIELDS  -  12 ILLUSTRATIONS  -  1 WORLD MAP  -  DATE CHECK"


def build() -> Path:
    page = Image.new("RGB", (W, H), WHITE)
    draw = ImageDraw.Draw(page)

    # ---- Nameplate -----------------------------------------------------
    draw.text((MARGIN, 6), "THE WORLD IN ONE DAY",
              font=font(SERIF_B, 38), fill=INK)
    date = "SUNDAY, 29 NOVEMBER 2026"
    df = font(SERIF_B, 17)
    draw.text((RIGHT - draw.textlength(date, font=df), 16), date, font=df,
              fill=RED)
    draw.text((MARGIN, 60), "One page. Every region. Nothing older than Sunday.",
              font=font(SANS, 14), fill=GREY)
    cf = font(SANS_B, 12)
    draw.text((MARGIN, 80), COVERAGE, font=cf, fill=INK)
    draw.line([MARGIN, 96, RIGHT, 96], fill=INK, width=3)
    draw.line([MARGIN, 101, RIGHT, 101], fill=INK, width=1)

    # ---- Lead story ----------------------------------------------------
    y = 110
    draw.text((MARGIN, y), LEAD["kicker"], font=font(SANS_B, 13), fill=RED)
    hf = font(SERIF_B, 27)
    ty = draw_lines(draw, wrap(draw, LEAD["headline"], hf, 500, 2), MARGIN,
                    y + 20, hf, INK, 32)
    sf = font(SANS, 14)
    ty = draw_lines(draw, wrap(draw, LEAD["summary"], sf, 500, 4), MARGIN,
                    ty + 6, sf, (46, 40, 34), 19)
    paste_picture(page, draw, LEAD["img"], 548, y, 452, 140)
    y = max(ty, y + 140) + 8
    draw.line([MARGIN, y, RIGHT, y], fill=INK, width=1)

    # ---- Four illustrated stories --------------------------------------
    y += 8
    col_w, gap = 238, 8
    xs = [MARGIN + i * (col_w + gap) for i in range(4)]
    ends = []
    for x, s in zip(xs, ROW_A):
        ends.append(illustrated(draw, page, x, y, col_w, s["img"],
                                s["kicker"], s["colour"], s["headline"],
                                s["summary"], img_h=80, head_size=15,
                                sum_size=11, sum_lines=3))
    y = max(ends) + 8
    draw.line([MARGIN, y, RIGHT, y], fill=INK, width=1)

    # ---- Map band ------------------------------------------------------
    y += 8
    y = section_bar(draw, MARGIN, y, RIGHT - MARGIN,
                    "WHERE IT HAPPENED  -  15 PLACES ON THE MAP")
    map_img = Image.open(ASSETS / "map.png").convert("RGB")
    page.paste(map_img.resize((420, 190), Image.LANCZOS), (MARGIN, y))
    draw.rectangle([MARGIN, y, MARGIN + 420, y + 190], outline=INK, width=1)
    lf = font(SANS, 10)
    ly = y + 194
    for line in MAP_LEGEND:
        draw.text((MARGIN, ly), line, font=lf, fill=GREY)
        ly += 10
    small_w = 158
    small_xs = [MARGIN + 432, MARGIN + 432 + small_w + 5,
                MARGIN + 432 + 2 * (small_w + 5)]
    small_ys = [y, y + 104]
    for i, s in enumerate(MAP_SMALL):
        sx = small_xs[i % 3]
        sy = small_ys[i // 3]
        paste_picture(page, draw, s["img"], sx, sy, small_w, 58)
        hf2 = font(SERIF_B, 11)
        draw_lines(draw, wrap(draw, s["headline"], hf2, small_w, 2), sx,
                   sy + 68, hf2, INK, 14)
    y = ly + 4
    draw.line([MARGIN, y, RIGHT, y], fill=INK, width=1)

    # ---- Text grid -----------------------------------------------------
    y += 8
    y = section_bar(draw, MARGIN, y, RIGHT - MARGIN, "THE REST OF THE DAY")
    col_w, gap = 312, 20
    gxs = [MARGIN + i * (col_w + gap) for i in range(3)]
    rows = [GRID[i:i + 3] for i in range(0, len(GRID), 3)]
    cy = y
    for row in rows:
        tops = []
        for x, (headline, summary) in zip(gxs, row):
            tops.append(story_head(draw, x, cy, col_w, headline, summary,
                                   head_size=12, sum_size=10))
        cy = max(tops) + 2
    y = cy + 1
    draw.line([MARGIN, y, RIGHT, y], fill=INK, width=1)

    # ---- In brief ------------------------------------------------------
    y += 8
    draw.text((MARGIN, y), "IN BRIEF", font=font(SANS_B, 12), fill=RED)
    y += 15
    bf = font(SANS, 10)
    for i in range(0, len(IN_BRIEF), 3):
        for j, item in enumerate(IN_BRIEF[i:i + 3]):
            draw.text((gxs[j], y), "- " + item, font=bf, fill=(46, 40, 34))
        y += 10
    y += 2
    draw.line([MARGIN, y, RIGHT, y], fill=INK, width=1)

    # ---- Sport & markets strip -----------------------------------------
    y += 6
    draw.rectangle([MARGIN, y, RIGHT, y + 36], fill=NAVY)
    paste_picture(page, draw, "davis-cup.jpg", MARGIN, y, 120, 36)
    sport = ("SPORT  Italy beat Spain 2-1 for a fourth straight Davis Cup  -  "
             "Palmeiras win the Libertadores  -  France take the Nations Championship")
    markets = ("MARKETS  S&P 500 +1.6%  -  Shanghai +3.73%  -  Brent $90.84, down 21% in a month")
    draw.text((MARGIN + 130, y + 3), sport, font=font(SANS_B, 11), fill=WHITE)
    draw.text((MARGIN + 130, y + 20), markets, font=font(SANS, 11),
              fill=WHITE)
    y += 40

    # ---- Date check + footer -------------------------------------------
    check = ("DATE CHECK  Every story above was first reported on Sunday 29 November 2026, "
             "checked against wire datelines (Reuters, AP, AFP, BBC, The Guardian, France 24, "
             "Al Jazeera). Left out: the Kunar blast itself (Sat 28 Nov), "
             "the Macy's parade (Thu 26 Nov).")
    cf2 = font(SANS_B, 10)
    y = draw_lines(draw, wrap(draw, check, cf2, RIGHT - MARGIN, 2), MARGIN,
                   y, cf2, RED, 13)
    foot = ("Sources: Reuters, AP, AFP, BBC, The Guardian, France 24, Al Jazeera, CBS, PBS, "
            "SCMP, The Hindu, UPI. Illustrations drawn for this page. One image, one day: "
            "Sunday 29 November 2026.")
    draw.text(((W - draw.textlength(foot, font=font(SANS, 10))) / 2, H - 14),
              foot, font=font(SANS, 10), fill=GREY)
    print(f"final content y = {y} (canvas {H})")

    page.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")
    return OUT


if __name__ == "__main__":
    build()
