#!/usr/bin/env python3
"""Render the news-image-20261126 front page (b237, numbers variant)."""
import hashlib
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 242, 230)
PAPER = (252, 248, 238)
NAVY = (16, 32, 64)
RED = (178, 34, 34)
GOLD = (176, 132, 52)
INK = (28, 28, 28)
MUT = (96, 90, 76)
LINE = (120, 105, 70)
TAN = (201, 168, 106)
TAND = (150, 118, 58)
OCEAN = (233, 223, 194)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIFR = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


# --- content: Trio A heroes, 12 cards, 23 ALSO = 38 stories ---
HEROES = [
    ("MACY'S 100TH PARADE POSTPONED",
     "First weather delay in a century as a major East Coast storm brings "
     "60 mph gusts to New York. The centennial parade moves to Saturday "
     "28 Nov, 08:30 ET.",
     "WHY IT MATTERS: Thanksgiving's most-watched tradition, paused for "
     "the first time by weather - a test of balloon safety rules.",
     "C", "balloon", "REUTERS / CNN"),
    ("IRGC: 2 TANKERS HIT BY MINES",
     "Tehran says two tankers, one a supertanker carrying over 2M barrels, "
     "exploded and burned north of Khasab in the Strait of Hormuz. The "
     "claim is unverified; UKMTO logged a blast near a tanker west of Dubai.",
     "WHY IT MATTERS: The Iran war widens at the world's busiest oil "
     "chokepoint - Brent held near $93.8 as traders priced the risk.",
     "CL", "tanker", "TASNIM / REUTERS / UKMTO"),
    ("TARIFFS SPARK MARKET REBOUND",
     "Stocks in Europe and Asia bounced back as investors judged Trump's "
     "new tariffs on 14 partners - China at 20% - less harsh than feared. "
     "STOXX 600 rose 1.6%; Wall Street stayed shut for Thanksgiving.",
     "WHY IT MATTERS: The duties will not stack on July's tariffs and may "
     "not bite until Feb-Mar, softening the blow markets had feared.",
     "C", "chart", "REUTERS"),
]

CARDS = [
    ("ISRAEL KILLS SENIOR HAMAS EDUCATION OFFICIAL",
     "Khaled Abu Nada and his wife die in a strike on Deir al-Balah; "
     "9 killed on a third night of raids.",
     "C", "city", "REUTERS"),
    ("RUSSIAN MISSILE HITS KYIV MALL; 7 HURT",
     "Missiles and 113 drones hit Kyiv overnight; a mall is struck. "
     "Ukraine damages 5 jets at Savasleyka.",
     "C", "missile", "KYIV INDEPENDENT"),
    ("BOGOR MINE FLOOD: 13 DEAD, 13 MISSING",
     "An illegal gold mine floods 100 metres underground after heavy "
     "rain in Bogor; 13 dead, 13 missing.",
     "C", "mine", "AP"),
    ("JUDGE URGES PROSECUTORS TO DROP NETANYAHU BRIBERY CASE",
     "The trial judge recommends dropping Case 4000, the only bribery "
     "charge the PM faces.",
     "R", "court", "AL JAZEERA"),
    ("KIM TOURS NUCLEAR PLANT, URGES TACTICAL NUKES",
     "North Korea's leader visits a nuclear-materials factory and calls "
     "for wider tactical nuclear use.",
     "R", "factory", "KCNA / AP"),
    ("FCC CLEARS SPACEX 'STARMIND': 1M SATELLITES",
     "US regulators authorise up to one million orbital compute modules, "
     "a first for space data centres.",
     "R", "rocket", "NPR / BBC"),
    ("UK NET MIGRATION FALLS TO 77,000",
     "Net migration drops to its lowest since 1997 outside the pandemic, "
     "figures for the year to June show.",
     "C", "migration", "ONS"),
    ("RUSSIA APPROVES RECORD POST-SOVIET MILITARY BUDGET",
     "Moscow signs off its biggest defence budget since the Soviet era "
     "as the war in Ukraine grinds on.",
     "R", "chart", "10THINGS.NEWS"),
    ("BANGKOK OIL DEPOT BLAST HURTS 7",
     "An explosion at a Bangkok oil depot injures seven; the fire is "
     "controlled in about 30 minutes.",
     "C", "flame", "CIVITAS TIMES"),
    ("GERMANY ARRESTS 2 OVER SYNAGOGUE PLOT",
     "Two Iraqi suspects are held in Cologne and Heidelberg over an "
     "alleged plot to attack a synagogue.",
     "C", "building", "WORLD NOW"),
    ("NORSE ATLANTIC GROUNDS ALL FLIGHTS",
     "The airline suspends every flight and warns of bankruptcy without "
     "urgent funding.",
     "C", "plane", "WORLD NOW"),
    ("POUNDLAND ENTERS ADMINISTRATION; 11,000 JOBS AT RISK",
     "The discount chain collapses into administration, putting about "
     "11,000 jobs in doubt.",
     "C", "store", "WORLD NOW"),
]

ALSO = [
    ("Eisenkot clinches first Israel coalition deal", "R"),
    ("Merz warns Russia's ambitions go beyond Ukraine", "R"),
    ("Trump demands probe into GDP data", "C"),
    ("Saudi-led coalition destroys 50 Houthi targets", "C"),
    ("Iraq PM cracks down on two powerful armed factions", "C"),
    ("Australia-Fiji treaties enter into force", "C"),
    ("US and Qatar to help Venezuela clear bank arrears", "C"),
    ("Schaeffler sells 6.5% stake in Indian unit for $330m", "R"),
    ("QBE Insurance posts 9% rise in nine-month premiums", "R"),
    ("Kenya court halts US-backed Ebola facility", "C"),
    ("Copernicus confirms longest stretch above 2C warming", "C"),
    ("Nvidia halts AI-server shipments to four countries", "R"),
    ("US Bitcoin funds hit record $4.94bn", "R"),
    ("Kushner calls Putin a 'significant figure'", "R"),
    ("Spain heads to snap election on Sunday", "C"),
    ("Malaysia sues Google for $146m over harmful content", "C"),
    ("Philadelphia's Thanksgiving parade also cancelled", "C"),
    ("NYC Mayor Mamdani to miss rescheduled parade", "R"),
    ("UKMTO: blast near tanker 50 miles west of Dubai", "C"),
    ("OPEC+ to meet 29 Nov on 2027 output", "R"),
    ("Wall Street shut; S&P futures up 0.5%", "C"),
    ("Ukraine drones hit pump station 1,300 km inside Russia", "C"),
    ("Kharkiv couple killed; 18 hurt in Kryvyi Rih", "C"),
]

NUMBERS = [
    ("60 MPH", "NYC WIND GUSTS"),
    ("2M", "BARRELS ON SUPERTANKER"),
    ("$93.8", "BRENT CRUDE"),
    ("14", "TRADE PARTNERS HIT"),
    ("20%", "CHINA TARIFF RATE"),
    ("+1.6%", "STOXX 600 REBOUND"),
]

REGIONS = [
    ("NORTH AMERICA", 10, (31, 78, 121)),
    ("EUROPE", 11, (178, 34, 34)),
    ("MIDDLE EAST", 8, (176, 138, 52)),
    ("ASIA-PACIFIC", 7, (46, 125, 107)),
    ("AFRICA", 1, (122, 90, 46)),
    ("LATIN AMERICA", 1, (91, 127, 166)),
]

UTC = [
    ("01:00", "Kyiv mall strike"),
    ("08:30", "UK migration 77,000"),
    ("10:00", "NYC wind warning begins"),
    ("12:15", "IRGC tanker claim"),
    ("16:00", "Spain election explainer"),
]

DATECHECK = [
    "COP31 failure - 22 Nov",
    "Shenzhou-24 - 25 Nov",
    "Cairo tanker, 31 dead - 25 Nov",
    "Huawei verdict - 24 Nov",
    "Belgium strike - 23 Nov",
]

# pins: (story no, city, lat, lon) - coords checked against the city label
PINS = [
    (1, "NEW YORK", 40.71, -74.00),
    (2, "KHASAB", 26.18, 56.24),
    (4, "GAZA", 31.42, 34.35),
    (5, "KYIV", 50.45, 30.52),
    (6, "BOGOR", -6.60, 106.80),
    (10, "LONDON", 51.50, -0.12),
    (12, "BANGKOK", 13.76, 100.50),
    (13, "COLOGNE", 50.94, 6.96),
]

CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80),
     (-75, 72), (-65, 60), (-55, 47), (-60, 45), (-70, 42), (-75, 35),
     (-80, 32), (-85, 30), (-90, 21), (-97, 16), (-105, 20), (-115, 28),
     (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    [(-45, 60), (-30, 68), (-20, 70), (-30, 76), (-50, 76), (-58, 70)],
    [(-80, 10), (-75, 11), (-62, 10), (-52, 5), (-50, -5), (-35, -8),
     (-40, -20), (-48, -28), (-58, -38), (-65, -45), (-70, -54), (-73, -40),
     (-70, -20), (-80, -5)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -10), (35, -20), (32, -28),
     (20, -35), (15, -27), (12, -18), (9, 0), (9, 4), (-8, 4), (-13, 8)],
    [(-10, 36), (-9, 43), (0, 48), (-5, 50), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 59), (30, 60), (30, 70), (40, 68), (55, 69),
     (70, 73), (90, 75), (110, 74), (130, 72), (150, 70), (170, 67),
     (178, 65), (170, 60), (160, 55), (142, 50), (140, 40), (135, 35),
     (130, 33), (122, 30), (120, 22), (110, 20), (105, 10), (100, 8),
     (98, 15), (90, 22), (80, 13), (77, 8), (72, 20), (66, 25), (60, 25),
     (57, 26), (52, 28), (48, 29), (44, 29), (40, 36), (36, 36), (30, 36),
     (26, 38), (23, 36), (19, 40), (12, 44), (3, 43), (-2, 37), (-9, 37)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (129, -32), (137, -35),
     (140, -38), (147, -39), (150, -37), (153, -32), (153, -27), (146, -19),
     (142, -15), (142, -11), (136, -12), (132, -11), (130, -13), (126, -14),
     (122, -17), (114, -22)],
    [(130, 31), (133, 34), (137, 35), (140, 38), (141, 42), (143, 44)],
    [(109, 1), (113, 4), (117, 6), (119, 1), (117, -3), (110, -3)],
    [(95, 5), (100, 0), (104, -3), (106, -6), (102, -5), (97, 3)],
    [(131, -1), (137, -3), (141, -4), (147, -7), (150, -10), (146, -8),
     (141, -8), (136, -5), (131, -1)],
]


def wrap(d, txt, font, maxw):
    words = txt.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def badge(d, x, y, tag):
    # literal C / R / CL badge, gold disc with navy letters
    r = 9
    d.ellipse([x - r, y - r, x + r, y + r], fill=GOLD, outline=NAVY, width=1)
    f = F(SANSB, 9 if tag == "CL" else 10)
    d.text((x, y), tag, font=f, fill=NAVY, anchor="mm")


def num_badge(d, x, y, n):
    d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=NAVY, outline=GOLD, width=2)
    d.text((x, y), str(n), font=F(SANSB, 11), fill=(255, 255, 255), anchor="mm")


def scene(d, x, y, w, h, kind):
    """Recognisable mini-scene per card/hero; sky + ground + motif."""
    skies = {"balloon": (183, 205, 225), "tanker": (214, 176, 138),
             "chart": (222, 228, 214), "city": (205, 196, 176),
             "missile": (196, 198, 205), "mine": (170, 150, 120),
             "court": (210, 208, 196), "factory": (200, 196, 180),
             "rocket": (24, 38, 66), "plane": (190, 208, 222),
             "flame": (222, 178, 130), "building": (206, 200, 186),
             "migration": (196, 208, 222),
             "store": (214, 204, 178), "default": (210, 204, 188)}
    sky = skies.get(kind, skies["default"])
    d.rectangle([x, y, x + w, y + h], fill=sky)
    gy = y + int(h * 0.68)
    d.rectangle([x, gy, x + w, y + h], fill=(120, 100, 66))
    cx, cy = x + w // 2, y + h // 2
    if kind == "balloon":
        d.ellipse([cx - 26, y + 4, cx + 26, y + 38], fill=RED, outline=NAVY)
        d.ellipse([cx - 10, y + 4, cx + 10, y + 38], fill=(255, 255, 255))
        d.rectangle([cx - 2, y + 38, cx + 2, y + 50], fill=NAVY)
        for bx in (x + 8, x + w - 26):
            d.rectangle([bx, gy - 22, bx + 18, gy], fill=NAVY)
    elif kind == "tanker":
        d.rectangle([x + 8, gy - 14, x + w - 8, gy + 2], fill=(40, 40, 44))
        d.rectangle([x + w - 34, gy - 26, x + w - 18, gy - 14], fill=(240, 240, 240))
        for fx, fy, fr in ((cx - 30, gy - 30, 7), (cx - 18, gy - 38, 9),
                           (cx - 6, gy - 30, 6)):
            d.ellipse([fx - fr, fy - fr, fx + fr, fy + fr], fill=(255, 140, 0))
        d.ellipse([x + 14, y + 6, x + 26, y + 18], fill=NAVY)
    elif kind == "chart":
        fr = (0.05, 0.21, 0.12, 0.35, 0.51)
        pts = [(x + 6, gy - int(h * fr[0])),
               (x + int(w * 0.28), gy - int(h * fr[1])),
               (x + int(w * 0.5), gy - int(h * fr[2])),
               (x + int(w * 0.72), gy - int(h * fr[3])),
               (x + w - 6, gy - int(h * fr[4]))]
        d.line(pts, fill=RED, width=4)
        for px, py in pts:
            d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=NAVY)
    elif kind == "city":
        for i, bh in enumerate((int(h * 0.35), int(h * 0.5), int(h * 0.4),
                                int(h * 0.55))):
            bx = x + 6 + i * (w // 4)
            d.rectangle([bx, gy - bh, bx + w // 5, gy], fill=NAVY)
            d.rectangle([bx + 3, gy - bh + 4, bx + w // 5 - 3, gy - bh + 8],
                        fill=GOLD)
        d.ellipse([cx + 18, y + 4, cx + 32, y + 18], fill=(255, 140, 0))
    elif kind == "missile":
        d.line([(x + 10, y + 8), (cx, gy - 20)], fill=RED, width=3)
        d.polygon([(cx, gy - 26), (cx - 5, gy - 12), (cx + 5, gy - 12)],
                  fill=NAVY)
        d.rectangle([x + 8, gy - 18, x + w - 8, gy], fill=(70, 70, 76))
        # impact burst where the missile meets the mall roof
        for bx, by, br in ((cx - 8, gy - 22, 5), (cx + 7, gy - 24, 6),
                           (cx, gy - 28, 4)):
            d.ellipse([bx - br, by - br, bx + br, by + br],
                      fill=(255, 140, 0))
    elif kind == "migration":
        # falling trend line (lowest since 1997) + three travellers
        pts = [(x + 8, y + 10), (x + int(w * 0.35), y + 16),
               (x + int(w * 0.65), y + 26), (x + w - 8, gy - 8)]
        d.line(pts, fill=RED, width=3)
        for px_, py_ in pts:
            d.ellipse([px_ - 3, py_ - 3, px_ + 3, py_ + 3], fill=NAVY)
        for i in range(3):
            bx = x + 16 + i * 18
            d.ellipse([bx - 4, gy - 14, bx + 4, gy - 6], fill=NAVY)
            d.rectangle([bx - 4, gy - 6, bx + 4, gy], fill=NAVY)
    elif kind == "mine":
        d.polygon([(x, gy), (x + w * 0.3, y + 8), (x + w * 0.7, y + 8),
                   (x + w, gy)], fill=(60, 48, 32))
        d.rectangle([x + w * 0.42, y + 12, x + w * 0.58, gy - 6],
                    fill=(30, 24, 16))
        d.ellipse([cx - 8, gy - 24, cx + 8, gy - 10], fill=GOLD)
    elif kind == "court":
        for i in range(4):
            bx = x + 10 + i * (w // 4)
            d.rectangle([bx, y + 16, bx + 8, gy], fill=(240, 240, 230))
        d.polygon([(x + 4, y + 16), (x + w // 2, y + 2), (x + w - 4, y + 16)],
                  fill=NAVY)
    elif kind == "factory":
        d.rectangle([x + 8, gy - 12, x + w - 8, gy], fill=(90, 86, 78))
        for i in range(3):
            bx = x + 16 + i * 16
            d.rectangle([bx, gy - 22, bx + 8, gy - 12], fill=(70, 66, 60))
        d.ellipse([x + w - 30, y + 4, x + w - 14, y + 18], fill=GOLD,
                  outline=NAVY, width=2)
        d.ellipse([x + w - 24, y + 9, x + w - 20, y + 13], fill=NAVY)
    elif kind == "rocket":
        tip, mid, bot = y + 2, y + int(h * 0.55), y + int(h * 0.78)
        d.polygon([(cx, tip), (cx - 9, mid - 12), (cx + 9, mid - 12)],
                  fill=(240, 240, 240))
        d.rectangle([cx - 9, mid - 12, cx + 9, mid], fill=(240, 240, 240))
        d.polygon([(cx - 9, mid), (cx - 16, mid + 8), (cx - 9, mid + 4)],
                  fill=RED)
        d.polygon([(cx + 9, mid), (cx + 16, mid + 8), (cx + 9, mid + 4)],
                  fill=RED)
        d.ellipse([cx - 5, mid + 2, cx + 5, bot], fill=(255, 160, 0))
        for sx, sy in ((x + 12, y + 6), (x + w - 16, y + 14),
                       (x + w - 30, y + 4)):
            d.text((sx, sy), "*", font=F(SANSB, 12), fill=GOLD)
    elif kind == "plane":
        d.ellipse([cx - 34, cy - 8, cx + 34, cy + 8], fill=(240, 240, 240),
                  outline=NAVY, width=1)
        d.polygon([(cx + 20, cy - 6), (cx + 34, cy - 16), (cx + 28, cy - 4)],
                  fill=NAVY)
        d.rectangle([cx - 8, cy - 16, cx + 2, cy - 6], fill=NAVY)
    elif kind == "flame":
        for i in range(3):
            bx = x + 14 + i * (w // 4)
            d.rectangle([bx, gy - 26, bx + 14, gy], fill=(80, 76, 70))
        for fx, fy, fr in ((cx - 12, gy - 12, 6), (cx + 4, gy - 18, 7),
                           (cx + 16, gy - 11, 6)):
            d.ellipse([fx - fr, fy - fr, fx + fr, fy + fr], fill=(255, 140, 0))
    elif kind == "building":
        d.rectangle([x + w // 4, y + 8, x + 3 * w // 4, gy], fill=(150, 140, 120))
        for r in range(3):
            for c in range(3):
                d.rectangle([x + w // 4 + 6 + c * 14, y + 14 + r * 12,
                             x + w // 4 + 14 + c * 14, y + 22 + r * 12],
                            fill=GOLD)
    else:  # store
        d.rectangle([x + 8, gy - 12, x + w - 8, gy], fill=RED)
        d.rectangle([x + 8, y + 2, x + w - 8, y + 10], fill=NAVY)
        d.text((cx, gy - 6), "$", font=F(SANSB, 12), fill=(255, 255, 255),
               anchor="mm")


def inside(lon, lat, poly):
    ins = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > lat) != (yj > lat)) and \
                (lon < (xj - xi) * (lat - yi) / (yj - yi) + xi):
            ins = not ins
        j = i
    return ins


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=OCEAN, outline=NAVY, width=2)
    d.text((x + 8, y + 5), "WHERE IT HAPPENED - PIN = STORY No.",
           font=F(SANSB, 11), fill=NAVY)
    mx, my, mw, mh = x + 4, y + 24, w - 8, h - 28
    lon0, lon1, lat0, lat1 = -180.0, 180.0, 84.0, -58.0

    def px(lon, lat):
        return mx + (lon - lon0) / (lon1 - lon0) * mw, \
            my + (lat0 - lat) / (lat0 - lat1) * mh
    for poly in CONTINENTS:
        pts = [px(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=TAN, outline=TAND)
    step = 6
    gx, gy = mx, my
    while gy < my + mh:
        gx = mx
        while gx < mx + mw:
            lon = lon0 + (gx - mx) / mw * (lon1 - lon0)
            lat = lat0 - (gy - my) / mh * (lat0 - lat1)
            if any(inside(lon, lat, p) for p in CONTINENTS):
                d.ellipse([gx - 1, gy - 1, gx + 1, gy + 1], fill=TAND)
            gx += step
        gy += step
    # Pin 10 (London) sits 6px from pin 13 (Cologne) at this scale, so its
    # circle would be hidden behind pin 13. Draw it offset up-left with a
    # thin leader line to its true position; coordinates stay true.
    for n, name, lat, lon in PINS:
        px_, py_ = px(lon, lat)
        dx, dy = (-16, -12) if n == 10 else (0, 0)
        if dx or dy:
            d.line([(px_, py_), (px_ + dx, py_ + dy)], fill=NAVY, width=1)
            d.ellipse([px_ - 2, py_ - 2, px_ + 2, py_ + 2], fill=RED)
        cx_, cy_ = px_ + dx, py_ + dy
        d.ellipse([cx_ - 9, cy_ - 9, cx_ + 9, cy_ + 9], fill=RED,
                  outline=(255, 255, 255), width=2)
        d.text((cx_, cy_), str(n), font=F(SANSB, 9), fill=(255, 255, 255),
               anchor="mm")
        if n in (1, 2, 5, 6, 10):
            d.text((cx_ + 11, cy_ - 6), name, font=F(SANSB, 8), fill=NAVY)
    return px


def main():
    total = len(HEROES) + len(CARDS) + len(ALSO)
    assert 36 <= total <= 40, total
    assert sum(c for _, c, _ in REGIONS) == total, "region counts"
    assert len(NUMBERS) == 6, "strip must hold 6 numbers"
    assert len(UTC) >= 5, "utc strip needs 5+ items"
    assert len(set(t for t, _ in UTC)) == len(UTC), "utc labels unique"
    alltext = " ".join(h + " " + d for h, d, _, _, _, _ in HEROES)
    alltext += " ".join(h + " " + d for h, d, _, _, _ in CARDS)
    alltext += " ".join(t for t, _ in ALSO)
    banned = ["nato awacs", "brazil wins wto", "australia passes new gas law",
              "uk air bases on drone alert", "estonia decides to close border",
              "brazil withdraws", "canary islands migrant",
              "belarus offers to fly zelensky",
              "fashion brands shift orders from bangladesh",
              "spain to hold snap elections after", "esa images stadium-size",
              "sanchez calls vote", "bangchak"]
    low = alltext.lower()
    for b in banned:
        assert b not in low, "banned phrase: " + b
    for bad in ("186", "161"):
        assert bad not in alltext, "cross-date number: " + bad
    for n, name, lat, lon in PINS:
        assert -90 <= lat <= 90 and -180 <= lon <= 180, name
    pin_expect = {1: (40.71, -74.0), 2: (26.18, 56.24),
                  4: (31.42, 34.35), 5: (50.45, 30.52), 6: (-6.6, 106.8),
                  10: (51.5, -0.12), 12: (13.76, 100.5), 13: (50.94, 6.96)}
    for n, name, lat, lon in PINS:
        elat, elon = pin_expect[n]
        assert abs(lat - elat) < 0.5 and abs(lon - elon) < 0.5, name

    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    M = 14
    # --- kicker + giant serif date title (largest text on page) ---
    TITLE_SZ = 64
    assert TITLE_SZ > 30, "title must be the largest text"
    d.text((M, 8), "THE WORLD IN ONE DAY", font=F(SANSB, 13), fill=NAVY)
    d.text((W - M, 8), "38 STORIES  •  6 REGIONS  •  THURSDAY EDITION",
           font=F(SANSB, 11), fill=MUT, anchor="ra")
    d.line([(M, 28), (W - M, 28)], fill=NAVY, width=2)
    d.text((W // 2, 34), "Thursday", font=F(SERIF, TITLE_SZ), fill=NAVY,
           anchor="ma")
    d.text((W // 2, 100), "26 November 2026", font=F(SERIF, TITLE_SZ),
           fill=RED, anchor="ma")
    d.line([(M, 172), (W - M, 172)], fill=GOLD, width=3)
    # --- strip of 6 big numbers ---
    cw = (W - 2 * M) // 6
    for i, (num, lab) in enumerate(NUMBERS):
        cx = M + i * cw + cw // 2
        d.text((cx, 180), num, font=F(SERIF, 30),
               fill=RED if i % 2 else NAVY, anchor="ma")
        d.text((cx, 214), lab, font=F(SANSB, 8), fill=MUT, anchor="ma")
        if i:
            d.line([(M + i * cw, 180), (M + i * cw, 232)], fill=LINE, width=1)
    d.line([(M, 236), (W - M, 236)], fill=NAVY, width=2)
    # --- region bar + counts ---
    rx, ry = M, 242
    tot = float(total)
    for name, cnt, col in REGIONS:
        seg = int((W - 2 * M) * cnt / tot)
        d.rectangle([rx, ry, rx + seg - 1, ry + 12], fill=col)
        rx += seg
    d.text((M, 258), "  ".join("%s %d" % (n, c) for n, c, _ in REGIONS),
           font=F(SANSB, 9), fill=NAVY)
    # --- THE DAY IN UTC strip ---
    d.text((M, 276), "THE DAY IN UTC:",
           font=F(SANSB, 10), fill=RED)
    ux = M + 118
    for t, lab in UTC:
        s = "%s %s" % (t, lab)
        d.text((ux, 276), s, font=F(SANS, 10), fill=INK)
        ux += int(d.textlength(s, font=F(SANS, 10))) + 14
    d.line([(M, 292), (W - M, 292)], fill=NAVY, width=2)
    # --- hero trio: 3 equal columns, art on top ---
    hy, hh = 298, 192
    hw = (W - 2 * M - 16) // 3
    for i, (head, deck, why, tag, kind, src) in enumerate(HEROES):
        x = M + i * (hw + 8)
        d.rectangle([x, hy, x + hw, hy + hh], fill=PAPER, outline=NAVY, width=1)
        scene(d, x + 1, hy + 1, hw - 2, 86, kind)
        num_badge(d, x + hw - 16, hy + 16, i + 1)
        badge(d, x + 16, hy + 100, tag)
        d.text((x + 30, hy + 92), head, font=F(SERIF, 13), fill=NAVY)
        yy = hy + 112
        for ln in wrap(d, deck, F(SANS, 10), hw - 12)[:3]:
            d.text((x + 6, yy), ln, font=F(SANS, 10), fill=INK)
            yy += 13
        for ln in wrap(d, why, F(SERIFR, 9), hw - 12)[:2]:
            d.text((x + 6, yy), ln, font=F(SERIFR, 9), fill=MUT)
            yy += 12
        d.text((x + 6, hy + hh - 13), "SOURCE: " + src,
               font=F(SANSB, 7), fill=MUT)
    # --- 12 cards: 4 cols x 3 rows, art ~45% of card ---
    cy0, ch, gap = 496, 98, 3
    cwd = (W - 2 * M - 3 * gap) // 4
    for i, (head, deck, tag, kind, src) in enumerate(CARDS):
        r, c = divmod(i, 4)
        x = M + c * (cwd + gap)
        y = cy0 + r * (ch + gap)
        n = 4 + i
        d.rectangle([x, y, x + cwd, y + ch], fill=PAPER, outline=NAVY, width=1)
        ah = 40
        assert ah / ch >= 0.40, "card art must be >=40% of card"
        scene(d, x + 1, y + 1, cwd - 2, ah, kind)
        num_badge(d, x + cwd - 14, y + 14, n)
        badge(d, x + 12, y + ah + 10, tag)
        yy = y + ah + 4
        for ln in wrap(d, head, F(SANSB, 9), cwd - 30)[:2]:
            d.text((x + 26, yy), ln, font=F(SANSB, 9), fill=NAVY)
            yy += 11
        for ln in wrap(d, deck, F(SANS, 8), cwd - 10)[:2]:
            d.text((x + 5, yy), ln, font=F(SANS, 8), fill=INK)
            yy += 10
        d.text((x + 5, y + ch - 11), "SOURCE: " + src,
               font=F(SANSB, 7), fill=MUT)
    # --- map + ALSO row ---
    by = 798
    draw_map(d, M, by, 330, 150)
    ax = M + 342
    d.text((ax, by), "ALSO ON THURSDAY 26 NOVEMBER",
           font=F(SANSB, 12), fill=NAVY)
    d.line([(ax, by + 16), (W - M, by + 16)], fill=GOLD, width=2)
    colw = (W - M - ax - 12) // 2
    for i, (t, tag) in enumerate(ALSO):
        col, row = divmod(i, 12)
        x = ax + col * (colw + 12)
        y = by + 22 + row * 11
        s = t + " [" + tag + "]"
        for ln in wrap(d, s, F(SANS, 8), colw):
            d.text((x, y), ln, font=F(SANS, 8), fill=INK)
            y += 11
            break
    # --- DATE CHECK red box + HOW SURE legend ---
    dy = 954
    d.rectangle([M, dy, M + 700, dy + 42], outline=RED, width=3)
    d.text((M + 8, dy + 4), "DATE CHECK - NOT 26 NOVEMBER NEWS:",
           font=F(SANSB, 10), fill=RED)
    d.text((M + 8, dy + 20), "  •  ".join(DATECHECK),
           font=F(SANS, 9), fill=INK)
    d.rectangle([M + 712, dy, W - M, dy + 42], outline=NAVY, width=2)
    d.text((M + 720, dy + 4), "HOW SURE:  C = CONFIRMED (2+ outlets)",
           font=F(SANSB, 8), fill=NAVY)
    d.text((M + 720, dy + 18), "R = REPORTED (1 outlet)  •  CL = CLAIM, unverified",
           font=F(SANSB, 8), fill=NAVY)
    d.text((M + 720, dy + 30), "OFFICIAL = authority statement",
           font=F(SANSB, 8), fill=MUT)
    # --- footer sources ---
    d.text((M, 1002), "SOURCES: REUTERS • AP • AFP • BBC • CNN • UKMTO • "
           "ONS • FCC • KCNA • KYIV INDEPENDENT • AL JAZEERA • NPR • "
           "CIVITAS TIMES • WORLD NOW",
           font=F(SANS, 8), fill=MUT)
    d.text((W - M, 1002), "THE WORLD IN ONE DAY • 26 NOV 2026",
           font=F(SANSB, 8), fill=MUT, anchor="ra")

    out = os.environ.get("GEN_OUT", "entry.png")
    img.save(out, optimize=True)
    data = open(out, "rb").read()
    print("stories=%d heroes=%d cards=%d also=%d regions=%d" %
          (total, len(HEROES), len(CARDS), len(ALSO), len(REGIONS)))
    print("bytes=%d sha256=%s size=%dx%d" %
          (len(data), hashlib.sha256(data).hexdigest(), W, H))
    assert len(data) <= 1048576, "over 1 MiB"
    assert W <= 1024 and H <= 1024, "over 1024px"


if __name__ == "__main__":
    main()
