#!/usr/bin/env python3
"""The Day in UTC — front page for Friday 27 November 2026.

Composes a 1024x1024 newspaper page with PIL: navy masthead with a date
badge, a rainbow region band, three lead cards, a dot-matrix world map
built from continent polygons with pins where the day happened, eight
story rows, nineteen one-line briefs and a date-check footer.

Every story was first reported on Friday 27 November 2026 (UTC).
Sources: Reuters, Xinhua, AP, NASA, ESA and the day's sports wires.
"""
import math

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FD = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FD + "DejaVuSerif-Bold.ttf"
SANS = FD + "DejaVuSans.ttf"
SANS_B = FD + "DejaVuSans-Bold.ttf"

PAPER = (247, 242, 231)
INK = (24, 32, 44)
NAVY = (13, 38, 66)
WHITE = (255, 255, 255)
CARD = (255, 253, 247)
GREY = (96, 104, 116)
AMBER = (232, 164, 32)
LAND = (126, 178, 219)
OCEAN = (30, 62, 98)

REGIONS = {
    "EUROPE": (38, 92, 168),
    "UKRAINE": (196, 138, 24),
    "SPACE": (112, 66, 168),
    "MIDDLE EAST": (178, 54, 44),
    "DIPLOMACY": (30, 132, 120),
    "SPACE TECH": (66, 120, 190),
    "OCEANIA": (44, 148, 84),
    "AUSTRALIA": (214, 110, 30),
    "FOOTBALL": (40, 150, 60),
}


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


def text_block(draw, x, y, text, fnt, fill, maxw, leading, max_lines=None):
    lines = wrap(draw, text, fnt, maxw)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def ellipsize(draw, text, fnt, maxw):
    if draw.textlength(text, font=fnt) <= maxw:
        return text
    while text and draw.textlength(text + "…", font=fnt) > maxw:
        text = text[:-1]
    return text + "…"


# ---------------------------------------------------------------- the day
LEADS = [
    ("EUROPE", "EU SUMMIT ENDS WITHOUT A DEAL",
     "Brussels' special summit broke up early: no deal on the €1.78 "
     "trillion budget, the €45bn Ukraine loan pushed to December. New "
     "ECB president: Pablo Hernández de Cos."),
    ("UKRAINE", "DRONES GUT RUSSIA'S REFINING",
     "Overnight strikes hit a pipeline hub, a refinery and a power "
     "plant. Kyiv has cut Russia's refining capacity to its lowest in "
     "20 years; the IAEA seeks a ceasefire at Zaporizhzhia."),
    ("SPACE", "FIRST SPACE FARM HEADS TO ORBIT",
     "NASA announced the first space crop system, Ohalo III, and "
     "lab-grown brain tissue fly to the space station on Sunday's "
     "NG-25 cargo flight — research for Moon and Mars crews."),
]

ROWS = [
    ("MIDDLE EAST", "Tankers hit mines in the Strait of Hormuz",
     "Iran's Guards say two more tankers struck mines; Brent oil climbs a third day to $96.57."),
    ("DIPLOMACY", "Trump to Putin: pull back across Europe",
     "Zelenskyy questions Trump's 'friendship' with Putin in his Thanksgiving address."),
    ("SPACE", "Mercury probe limps into orbit",
     "A software glitch cut BepiColombo's burn to 77% — it still captured, into a wider 75-hour orbit."),
    ("SPACE TECH", "FCC clears a million satellites",
     "SpaceX's Starmind wins approval for up to 1M orbital AI satellites; scientists warn on space junk."),
    ("OCEANIA", "NZ ruling coalition loses its majority",
     "Wellington's governing bloc falls one seat short; coalition talks or fresh elections follow."),
    ("AUSTRALIA", "Mushroom murderer loses her appeal",
     "Erin Patterson's life-without-parole term stands; she now seeks a High Court review."),
    ("FOOTBALL", "Forest stun Chelsea 3–2 at the City Ground",
     "Gibbs-White scores twice — Forest's first home win over Chelsea since 1997."),
    ("FOOTBALL", "Füllkrug rescues Werder Bremen at the death",
     "His injury-time goal makes it 3–3 with Gladbach, a record sixth straight home scoring game."),
]

BRIEFS = [
    "Thanksgiving NFL: Bears edge Lions 39–35, Eagles pip Cowboys 39–38",
    "NBA Cup group play ends — Sixers, Mavericks, Pistons advance",
    "Steelers release QB Aaron Rodgers after clash with head coach",
    "Kim Jong Un vows 'irreversible' nuclear buildup, blames US",
    "Germany detains two Iraqis over a plot to attack a synagogue",
    "India and EU hold 12th security consultations in New Delhi",
    "Balkan leaders meet in Ohrid; Montenegro eyes EU treaty 2027",
    "China's industrial profit growth hits a five-month high",
    "Indonesia gold-mine flood kills 13+; search for trapped goes on",
    "Haiti's main hospital to reopen after 3 years shut by gangs",
    "Uganda launches Africa's first Bundibugyo Ebola vaccine trial",
    "Switzerland confirms AI-powered attacks on key infrastructure",
    "Türkiye and Saudi Arabia sign a defence cooperation pact",
    "US approves $622M deal to keep Ukraine's F-16 fleet flying",
    "Netanyahu: my corruption trial has 'fallen apart'",
    "Belgium opens Europe's biggest satellite factory (500 craft)",
    "Kenyan cult leader convicted over 123 more follower deaths",
    "Russia flies a humanoid robot to the ISS to help astronauts",
    "Princess of Wales releases cancer-recovery documentary 'Heal'",
]

# Continent outlines as (lon, lat) polygons, drawn as a dot matrix.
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
ELLIPSES = [  # (lon, lat, rx_deg, ry_deg): UK, Japan, NZ, Madagascar, PH, MY
    (-2, 53.5, 2.5, 3.5), (138.5, 37.5, 3.5, 3.0), (172.5, -42, 3.0, 3.5),
    (47, -19, 2.5, 4.0), (121, 14, 2.0, 3.5), (101, 3, 2.0, 4.0),
]
PINS = [  # (lon, lat) where the day happened
    (4.4, 50.8), (30.5, 50.4), (56.3, 26.6), (-80.6, 28.5), (174.8, -41.3),
    (145.0, -37.8), (-1.2, 53.0), (77.2, 28.6), (106.8, -6.2), (125.8, 39.0),
    (-72.3, 18.5), (32.6, 0.3),
]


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


def draw_map(d, x0, y0, x1, y1):
    d.rounded_rectangle([x0, y0, x1, y1], 14, fill=NAVY)
    cols, rows = 118, 26
    cw = (x1 - x0 - 24) / cols
    ch = (y1 - y0 - 40) / rows
    r = min(cw, ch) * 0.34
    for ri in range(rows):
        lat = 82 - (ri + 0.5) * (150 / rows)
        for ci in range(cols):
            lon = -180 + (ci + 0.5) * (360 / cols)
            px = x0 + 12 + ci * cw
            py = y0 + 8 + ri * ch
            if is_land(lon, lat):
                d.ellipse([px - r, py - r, px + r, py + r], fill=LAND)
            elif ci % 2 == 0 and ri % 2 == 0:
                d.ellipse([px - 0.9, py - 0.9, px + 0.9, py + 0.9], fill=OCEAN)
    for lon, lat in PINS:
        px = x0 + 12 + ((lon + 180) / 360) * cols * cw
        py = y0 + 8 + ((82 - lat) / 150) * rows * ch
        d.ellipse([px - 5.5, py - 5.5, px + 5.5, py + 5.5], fill=AMBER, outline=WHITE, width=2)
    cap = "● WHERE THE DAY HAPPENED — 12 PINNED STORIES"
    f = font(SANS_B, 14)
    d.text((x0 + (x1 - x0 - d.textlength(cap, font=f)) / 2, y1 - 26), cap,
           font=f, fill=(188, 210, 235))


def lead_icon(d, kind, x, y):
    # drawn inside a 40x40 box at the card's top-right corner
    if kind == "EUROPE":  # ring of twelve stars around a euro sign
        for i in range(12):
            a = 2 * math.pi * i / 12
            cx, cy = x + 20 + 15 * math.cos(a), y + 20 + 15 * math.sin(a)
            d.ellipse([cx - 2.4, cy - 2.4, cx + 2.4, cy + 2.4], fill=AMBER)
        d.text((x + 12, y + 10), "€", font=font(SERIF_B, 20), fill=REGIONS["EUROPE"])
    elif kind == "UKRAINE":  # flame
        d.polygon([(x + 20, y + 0), (x + 34, y + 25), (x + 29, y + 38),
                   (x + 11, y + 38), (x + 6, y + 25)], fill=(216, 84, 30))
        d.ellipse([x + 14, y + 22, x + 26, y + 38], fill=AMBER)
    else:  # rocket
        d.polygon([(x + 20, y + 0), (x + 29, y + 13), (x + 29, y + 28),
                   (x + 11, y + 28), (x + 11, y + 13)], fill=(150, 140, 190))
        d.ellipse([x + 15, y + 8, x + 25, y + 18], fill=WHITE)
        d.polygon([(x + 11, y + 25), (x + 3, y + 36), (x + 11, y + 33)], fill=AMBER)
        d.polygon([(x + 29, y + 25), (x + 37, y + 36), (x + 29, y + 33)], fill=AMBER)
        d.polygon([(x + 16, y + 33), (x + 24, y + 33), (x + 20, y + 41)], fill=(216, 84, 30))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead (0..96)
    d.rectangle([0, 0, W, 96], fill=NAVY)
    d.text((28, 18), "THE DAY IN UTC", font=font(SERIF_B, 46), fill=WHITE)
    d.text((30, 70), "One page of world news — drawn the day after, from the day itself",
           font=font(SANS, 15), fill=(170, 196, 226))
    d.rounded_rectangle([772, 12, 996, 84], 10, fill=WHITE)
    d.text((788, 18), "FRI", font=font(SANS_B, 16), fill=NAVY)
    d.text((788, 38), "27 NOV", font=font(SERIF_B, 29), fill=NAVY)
    yr = font(SANS_B, 24)
    d.text((996 - 14 - d.textlength("2026", font=yr), 40), "2026",
           font=yr, fill=REGIONS["MIDDLE EAST"])

    # rainbow region band (96..107)
    cols = list(REGIONS.values())
    seg = W / len(cols)
    for i, c in enumerate(cols):
        d.rectangle([i * seg, 96, (i + 1) * seg + 1, 107], fill=c)

    # date strip (107..136)
    d.text((28, 114), "FRIDAY 27 NOVEMBER 2026 — THE WORLD IN ONE PAGE • 30 STORIES",
           font=font(SANS_B, 20), fill=INK)

    # lead cards (146..418, h 272)
    lx, ly, lw, lh, gap = 24, 146, 314, 272, 15
    for i, (region, head, body) in enumerate(LEADS):
        x = lx + i * (lw + gap)
        d.rounded_rectangle([x, ly, x + lw, ly + lh], 10, fill=CARD, outline=INK, width=2)
        d.rectangle([x, ly, x + lw, ly + 12], fill=REGIONS[region])
        d.text((x + 16, ly + 22), region, font=font(SANS_B, 16), fill=REGIONS[region])
        lead_icon(d, region, x + lw - 56, ly + 14)
        y = text_block(d, x + 16, ly + 54, head, font(SERIF_B, 24), INK, lw - 32, 30, 3)
        text_block(d, x + 16, ly + 150, body, font(SANS, 14.5), (52, 60, 72), lw - 32, 19.5, 5)

    # map (424..568)
    draw_map(d, 24, 424, 1000, 568)

    # story rows (576..819): two columns of four, h 57
    rx, ry, rw, rh, rgap = 24, 576, 482, 57, 5
    for i, (region, head, sub) in enumerate(ROWS):
        x = rx + (i // 4) * (rw + 12)
        y = ry + (i % 4) * (rh + rgap)
        d.rounded_rectangle([x, y, x + rw, y + rh], 8, fill=CARD, outline=(198, 190, 170), width=1)
        d.rectangle([x, y, x + 8, y + rh], fill=REGIONS[region])
        d.text((x + 18, y + 5), ellipsize(d, head, font(SANS_B, 16.5), rw - 34),
               font=font(SANS_B, 16.5), fill=INK)
        text_block(d, x + 18, y + 27, sub, font(SANS, 12.5), GREY, rw - 34, 14.5, 2)

    # briefs (header 827, lines 851..968)
    by = 827
    d.text((28, by), "IN BRIEF — ALSO THIS DAY", font=font(SANS_B, 16), fill=NAVY)
    bf = font(SANS, 12.5)
    colw = 488
    for i, b in enumerate(BRIEFS):
        col = 0 if i < 10 else 1
        row = i if i < 10 else i - 10
        x = 28 + col * colw
        y = by + 24 + row * 13.4
        d.text((x, y), "• " + ellipsize(d, b, bf, colw - 22), font=bf, fill=(52, 60, 72))

    # footer (984..1024)
    d.rectangle([0, 984, W, 1024], fill=NAVY)
    d.text((28, 991), "DATE CHECK — every story above happened or was first reported on Friday 27 November 2026 (UTC).",
           font=font(SANS_B, 14), fill=WHITE)
    d.text((28, 1009), "Sources: Reuters • Xinhua • AP • NASA • ESA • sports wires of the day",
           font=font(SANS, 12), fill=(170, 196, 226))

    img.save("entry.png", optimize=True)
    print("entry.png written")


if __name__ == "__main__":
    main()
