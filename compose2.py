#!/usr/bin/env python3
"""The Day in UTC — front page for Friday 27 November 2026, illustrated.

The illustrated edition, following our own 23 November page: a date-hero
masthead, a region-count band, a "THE DAY IN UTC" timeline strip, three
illustrated lead cards and eight illustrated story cards (numbered 1-11,
matching the numbered pins on the dot-matrix map), nineteen numbered
briefs, per-card source lines and a date-check footer.

Illustrations live in assets/illo-*.jpg and are cropped to their cards.
Every story was first reported on Friday 27 November 2026 (UTC).
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont, ImageOps

W = H = 1024
FD = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FD + "DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = FD + "DejaVuSans.ttf"
SANS_B = FD + "DejaVuSans-Bold.ttf"
HERE = os.path.dirname(os.path.abspath(__file__))

PAPER = (247, 242, 231)
INK = (24, 32, 44)
NAVY = (13, 38, 66)
WHITE = (255, 255, 255)
CARD = (255, 253, 247)
GREY = (96, 104, 116)
GOLD = (196, 138, 24)
RED = (164, 34, 28)
TEAL = (16, 96, 88)
LAND = (126, 178, 219)
OCEAN = (30, 62, 98)

RCOL = {
    "ASIA": (190, 44, 36),
    "EUROPE": NAVY,
    "AMERICAS": (30, 132, 120),
    "MIDDLE EAST": GOLD,
    "AFRICA": (214, 110, 30),
    "OCEANIA": (44, 148, 84),
    "GLOBAL": (110, 110, 116),
    "UKRAINE": GOLD,
    "SPACE": (112, 66, 168),
}
BAND = [("ASIA", 4), ("EUROPE", 9), ("AMERICAS", 6), ("MIDDLE EAST", 3),
        ("AFRICA", 2), ("OCEANIA", 2), ("GLOBAL", 4)]

TIMELINE = [
    ("OVERNIGHT", "Ukraine's drones hit Russian refineries"),
    ("EARLY", "EU summit breaks up without a deal"),
    ("MORNING", "Tankers ablaze near Hormuz"),
    ("MIDDAY", "NASA unveils its first space farm"),
    ("LATEST", "Forest stun Chelsea at the City Ground"),
]

# (num, region, place, headline, summary, source, illo)
LEADS = [
    (1, "EUROPE", "BRUSSELS", "EU summit ends without a deal",
     "Brussels' special summit broke up early — no agreement on the "
     "€1.78 trillion budget, and the €45bn Ukraine loan pushed to "
     "December. One result: a new ECB president named.", "XINHUA • EURONEWS", "illo-summit.jpg"),
    (2, "UKRAINE", "EASTERN FRONT", "Drones gut Russia's refining",
     "Overnight strikes hit a pipeline hub, a refinery and a power plant. "
     "Kyiv has cut Russia's refining capacity to its lowest in 20 years.",
     "NEWS WIRES", "illo-refinery.jpg"),
    (3, "SPACE", "CAPE CANAVERAL", "First space farm heads to orbit",
     "NASA's first space crop system, Ohalo III, and lab-grown brain "
     "tissue fly to the space station on Sunday's NG-25 cargo flight.",
     "NASA", "illo-spacefarm.jpg"),
]

CARDS = [
    (4, "MIDDLE EAST", "STRAIT OF HORMUZ", "Tankers hit mines near Hormuz",
     "Iran's Guards: two more tankers struck mines; Brent climbs a "
     "third day to $96.57.", "REUTERS", "illo-hormuz.jpg"),
    (5, "AMERICAS", "WASHINGTON", "Trump to Putin: pull back in Europe",
     "Zelenskyy questions Trump's 'friendship' with Putin in his "
     "Thanksgiving address.", "AP • WIRES", "illo-diplomacy.jpg"),
    (6, "SPACE", "MERCURY", "Mercury probe limps into orbit",
     "A glitch cut BepiColombo's burn to 77% — it still captured, into "
     "a wider orbit.", "CNN • ESA", "illo-mercury.jpg"),
    (7, "GLOBAL", "ORBIT", "FCC clears a million satellites",
     "SpaceX's Starmind wins approval for 1M orbital AI satellites; "
     "scientists warn on junk.", "REUTERS", "illo-satellites.jpg"),
    (8, "OCEANIA", "WELLINGTON", "NZ coalition loses its majority",
     "Wellington's governing bloc falls one seat short; coalition talks "
     "or fresh elections follow.", "NEWS WIRES", "illo-wellington.jpg"),
    (9, "OCEANIA", "MELBOURNE", "Mushroom murderer loses appeal",
     "Erin Patterson's life-without-parole term stands; she now seeks a "
     "High Court review.", "NEWS WIRES", "illo-court.jpg"),
    (10, "EUROPE", "NOTTINGHAM", "Forest stun Chelsea 3–2",
     "Gibbs-White scores twice — Forest's first home win over Chelsea "
     "since 1997.", "SPORTS WIRES", "illo-forest.jpg"),
    (11, "EUROPE", "BREMEN", "Füllkrug rescues Werder at death",
     "His late goal makes it 3–3 with Gladbach: a record sixth home "
     "game in a row scoring.", "SPORTS WIRES", "illo-werder.jpg"),
]

# (num, bold lead-in, text) — stories 12..30, each kept to ONE line (<=45 chars)
BRIEFS = [
    (12, "NFL:", "Bears edge Lions; Eagles pip Cowboys"),
    (13, "NBA:", "Sixers, Mavs, Pistons into knockouts"),
    (14, "NFL:", "Steelers cut Rodgers after coach row"),
    (15, "N.Korea:", "Kim vows irreversible nuke buildup"),
    (16, "Germany:", "2 Iraqis held over synagogue plot"),
    (17, "India:", "holds EU security talks in Delhi"),
    (18, "Ohrid:", "Balkan leaders talk EU membership"),
    (19, "China:", "factory profits hit 5-month high"),
    (20, "Indonesia:", "gold-mine flood kills 13+"),
    (21, "Haiti:", "hospital reopens after 3 shut years"),
    (22, "Uganda:", "first Bundibugyo Ebola jab trial"),
    (23, "Swiss:", "AI attacks on key infrastructure"),
    (24, "Ankara:", "Türkiye–Saudi defence pact signed"),
    (25, "US:", "$622M cleared for Ukraine's F-16s"),
    (26, "Israel:", "Netanyahu says trial 'fell apart'"),
    (27, "Belgium:", "largest satellite factory opens"),
    (28, "Kenya:", "cult leader guilty over 123 deaths"),
    (29, "ISS:", "Russia's robot flown to station"),
    (30, "London:", "Princess of Wales releases 'Heal'"),
]

POLYS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66),
     (-80, 62), (-78, 58), (-85, 55), (-90, 50), (-95, 49), (-89, 48),
     (-84, 46), (-76, 44), (-70, 42), (-74, 39), (-76, 35), (-80, 32),
     (-81, 26), (-84, 22), (-87, 21), (-90, 20), (-95, 18), (-97, 16),
     (-94, 17), (-90, 14), (-86, 13), (-83, 9), (-79, 9), (-81, 13),
     (-87, 16), (-92, 15), (-97, 20), (-102, 20), (-105, 23), (-110, 24),
     (-114, 29), (-117, 33), (-122, 37), (-124, 42), (-124, 47),
     (-130, 55), (-140, 60), (-152, 60), (-162, 62), (-168, 66)],
    [(-79, 9), (-75, 11), (-72, 12), (-64, 10), (-60, 8), (-52, 5),
     (-50, 0), (-44, -3), (-35, -8), (-39, -13), (-40, -20), (-48, -26),
     (-52, -33), (-58, -39), (-65, -45), (-67, -52), (-68, -55),
     (-71, -54), (-73, -46), (-73, -37), (-71, -30), (-70, -20),
     (-75, -15), (-79, -8), (-81, -4), (-80, 1), (-77, 4), (-79, 9)],
    [(-6, 35), (0, 36), (10, 37), (11, 34), (20, 32), (30, 31), (35, 28),
     (38, 22), (40, 15), (44, 12), (51, 12), (51, 10), (46, 5), (41, -2),
     (40, -10), (38, -18), (36, -22), (33, -26), (28, -33), (20, -35),
     (17, -32), (14, -22), (12, -15), (13, -5), (9, -1), (9, 4),
     (-8, 4), (-13, 8), (-17, 12), (-17, 20), (-13, 27), (-9, 31),
     (-6, 35)],
    [(-9, 43), (-2, 44), (0, 46), (-5, 48), (2, 50), (8, 54), (8, 57),
     (12, 56), (18, 56), (21, 60), (24, 60), (30, 60), (30, 62),
     (28, 66), (32, 70), (45, 68), (60, 69), (75, 72), (90, 75),
     (105, 77), (120, 73), (135, 72), (150, 70), (165, 70), (178, 66),
     (178, 64), (170, 60), (162, 58), (158, 52), (150, 50), (142, 50),
     (140, 40), (135, 35), (129, 33), (126, 38), (122, 38), (120, 34),
     (122, 30), (118, 25), (110, 20), (108, 15), (106, 9), (104, 8),
     (100, 8), (98, 12), (97, 17), (93, 20), (90, 22), (87, 21),
     (85, 19), (80, 15), (77, 8), (73, 18), (70, 21), (66, 25),
     (61, 25), (57, 26), (52, 26), (50, 29), (48, 30), (50, 25),
     (55, 24), (58, 23), (59, 22), (55, 17), (52, 15), (45, 12),
     (43, 12), (40, 20), (38, 24), (35, 28), (36, 36), (30, 36),
     (27, 37), (23, 36), (22, 38), (19, 40), (15, 38), (12, 44),
     (8, 44), (3, 42), (0, 40), (-2, 37), (-6, 36), (-9, 43)],
    [(95, 5), (100, 0), (105, -3), (110, -4), (115, -3), (120, -2),
     (125, -1), (131, -1), (136, -2), (141, -3), (146, -6), (150, -9),
     (146, -9), (141, -8), (136, -7), (131, -4), (125, -4), (119, -6),
     (113, -7), (106, -6), (100, -3), (95, 5)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33),
     (129, -32), (132, -32), (135, -35), (138, -36), (140, -38),
     (145, -38), (150, -37), (153, -31), (153, -27), (150, -22),
     (146, -19), (145, -15), (143, -11), (142, -11), (141, -13),
     (140, -18), (139, -20), (136, -15), (135, -12), (132, -11),
     (129, -14), (126, -14), (122, -17), (118, -20), (113, -22)],
]
ELLIPSES = [
    (-2, 53.5, 2.5, 3.5), (138.5, 37.5, 3.5, 3.0), (172.5, -42, 3.0, 3.5),
    (47, -19, 2.5, 4.0), (121, 14, 2.0, 3.5), (101, 3, 2.0, 4.0),
]
# numbered pins for cards 1..11: (num, lon, lat)
PINS = [
    (1, 4.4, 50.8), (2, 30.5, 50.4), (3, -80.6, 28.5), (4, 56.3, 26.6),
    (5, -77.0, 38.9), (6, 8.7, 49.9), (7, -118.3, 33.9), (8, 174.8, -41.3),
    (9, 145.0, -37.8), (10, -1.2, 53.0), (11, 8.8, 53.1),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def block(draw, x, y, text, fnt, fill, maxw, leading, max_lines=None):
    lines = wrap(draw, text, fnt, maxw)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def in_poly(x, y, poly):
    inside = False
    j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside


def is_land(lon, lat):
    for cx, cy, rx, ry in ELLIPSES:
        if ((lon - cx) / rx) ** 2 + ((lat - cy) / ry) ** 2 <= 1.0:
            return True
    return any(in_poly(lon, lat, p) for p in POLYS)


def badge(d, cx, cy, num):
    d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=TEAL, outline=WHITE, width=2)
    f = font(SANS_B, 13)
    s = str(num)
    d.text((cx - d.textlength(s, font=f) / 2, cy - 8), s, font=f, fill=WHITE)


def card(d, img, x, y, w, illo_h, item, head_size, sum_size, sum_lines=3):
    num, region, place, head, summary, source, illo = item
    illo_im = Image.open(os.path.join(HERE, "assets", illo)).convert("RGB")
    illo_im = ImageOps.fit(illo_im, (w, illo_h))
    img.paste(illo_im, (x, y))
    badge(d, x + w - 22, y + illo_h - 6, num)
    d.text((x + 2, y + illo_h + 7), f"{region} • {place}",
           font=font(SANS_B, 10.5), fill=RCOL.get(region, NAVY))
    y2 = block(d, x + 2, y + illo_h + 24, head, font(SERIF_B, head_size),
               INK, w - 4, head_size + 4, 2)
    y3 = block(d, x + 2, y2 + 2, summary, font(SANS, sum_size),
               (52, 60, 72), w - 4, sum_size + 3.5, sum_lines)
    d.text((x + 2, y3 + 3), source, font=font(SANS_B, 9), fill=GREY)


def mini_map(d, x0, y0, x1, y1):
    cols, rows = 74, 25
    cw = (x1 - x0) / cols
    ch = (y1 - y0) / rows
    for ri in range(rows):
        lat = 82 - (ri + 0.5) * (150 / rows)
        for ci in range(cols):
            lon = -180 + (ci + 0.5) * (360 / cols)
            if is_land(lon, lat):
                px, py = x0 + ci * cw, y0 + ri * ch
                d.ellipse([px - 1.6, py - 1.6, px + 1.6, py + 1.6],
                          fill=(146, 158, 178))
    for num, lon, lat in PINS:
        px = x0 + ((lon + 180) / 360) * (x1 - x0)
        py = y0 + ((82 - lat) / 150) * (y1 - y0)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=WHITE, width=1)
        f = font(SANS_B, 9.5)
        s = str(num)
        d.text((px - d.textlength(s, font=f) / 2, py - 5.5), s, font=f, fill=WHITE)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead (0..104)
    d.rectangle([0, 0, W, 104], fill=NAVY)
    d.rounded_rectangle([16, 12, 94, 92], 8, fill=WHITE)
    d.text((55 - d.textlength("NOV", font=font(SANS_B, 13)) / 2, 17), "NOV",
           font=font(SANS_B, 13), fill=NAVY)
    d.text((55 - d.textlength("27", font=font(SERIF_B, 36)) / 2, 31), "27",
           font=font(SERIF_B, 36), fill=NAVY)
    d.text((55 - d.textlength("FRI • 2026", font=font(SANS_B, 9.5)) / 2, 72),
           "FRI • 2026", font=font(SANS_B, 9.5), fill=RED)
    d.text((110, 10), "T H E   W O R L D   I N   O N E   D A Y",
           font=font(SANS_B, 13), fill=(170, 196, 226))
    d.text((108, 26), "Friday 27 November 2026", font=font(SERIF_B, 43), fill=WHITE)
    d.text((110, 76), "Everything on this page happened, or was first reported, "
                      "on Friday 27 November 2026.",
           font=font(SERIF_I, 12.5), fill=(200, 214, 235))
    gold = "30 STORIES • 7 REGIONS • 11 DRAWN • ONE PAGE"
    d.text((996 - d.textlength(gold, font=font(SANS_B, 12.5)), 78), gold,
           font=font(SANS_B, 12.5), fill=(232, 178, 74))

    # region band (104..122), widths proportional to counts
    total = sum(c for _, c in BAND)
    bx = 0.0
    for name, count in BAND:
        bw = W * count / total
        d.rectangle([bx, 104, bx + bw + 1, 122], fill=RCOL[name])
        label = f"{name} {count}"
        f = font(SANS_B, 11)
        d.text((bx + (bw - d.textlength(label, font=f)) / 2, 107), label,
               font=f, fill=WHITE)
        bx += bw

    # timeline strip (128..170)
    d.rectangle([12, 128, 104, 170], fill=NAVY)
    d.text((58 - d.textlength("THE DAY", font=font(SANS_B, 11.5)) / 2, 134),
           "THE DAY", font=font(SANS_B, 11.5), fill=WHITE)
    d.text((58 - d.textlength("IN UTC", font=font(SANS_B, 11.5)) / 2, 150),
           "IN UTC", font=font(SANS_B, 11.5), fill=WHITE)
    tx = 116
    tw = (1024 - 116 - 12) / 5
    for i, (label, head) in enumerate(TIMELINE):
        x = tx + i * tw
        d.text((x, 130), label, font=font(SANS_B, 11), fill=RED)
        block(d, x, 146, head, font(SANS, 11.5), INK, tw - 10, 14, 2)

    # lead cards (176..448)
    lx, ly, lw, gap = 12, 176, 322, 12
    for i, item in enumerate(LEADS):
        card(d, img, lx + i * (lw + gap), ly, lw, 110, item, 23, 12.5, 4)

    # story cards (450..638 and 640..828)
    cx, cw2, cgap = 12, 244, 8
    for i, item in enumerate(CARDS):
        x = cx + (i % 4) * (cw2 + cgap)
        y = 450 if i < 4 else 640
        card(d, img, x, y, cw2, 72, item, 17.5, 11, 2)

    # bottom: map left, briefs right (834..964)
    d.text((12, 834), "WHERE IT HAPPENED", font=font(SANS_B, 12), fill=NAVY)
    mini_map(d, 12, 852, 296, 922)
    d.text((12, 928), "ASIA 4 • EUROPE 9 • AMERICAS 6 • MID EAST 3",
           font=font(SANS, 8.5), fill=GREY)
    d.text((12, 939), "AFRICA 2 • OCEANIA 2 • GLOBAL 4",
           font=font(SANS, 8.5), fill=GREY)
    d.text((306, 834), "ALSO ON FRIDAY 27 NOVEMBER",
           font=font(SANS_B, 12), fill=NAVY)
    bf = font(SANS, 9)
    bfb = font(SANS_B, 9)
    colw = 233
    col_y = [850, 850, 850]
    for i, (num, lead, text) in enumerate(BRIEFS):
        col = 0 if i < 7 else (1 if i < 13 else 2)
        x = 306 + col * colw
        y = col_y[col]
        head = f"{num} {lead} "
        full = head + text
        lines = wrap(d, full, bf, colw - 16)
        for li, ln in enumerate(lines[:2]):
            if li == 0 and ln.startswith(head.strip()):
                d.text((x, y), head, font=bfb, fill=INK)
                off = d.textlength(head, font=bfb)
                d.text((x + off, y), ln[len(head):], font=bf, fill=(52, 60, 72))
            else:
                d.text((x, y), ln, font=bf, fill=(52, 60, 72))
            y += 10.5
        col_y[col] = y + 2.5

    # footer (968..1024)
    d.rectangle([0, 968, W, 1006], fill=RED)
    d.text((16, 974), "DATE CHECK — Every story above happened, or was first "
                      "reported, on Friday 27 November 2026 (UTC).",
           font=font(SANS_B, 12.5), fill=WHITE)
    d.text((16, 991), "Friday was still young in the Pacific when this page "
                      "closed; developing stories are reported as reports.",
           font=font(SANS, 10.5), fill=(244, 200, 190))
    d.text((16, 1011), "Sources: Reuters • Xinhua • AP • AFP • BBC • CNN • "
                      "NASA • ESA • wires of the day",
           font=font(SANS, 9.5), fill=GREY)

    img.save("entry.png", optimize=True)
    print("entry.png written (illustrated)")


if __name__ == "__main__":
    main()
