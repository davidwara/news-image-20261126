#!/usr/bin/env python3
"""Draw the 26 November 2026 world-news front page, 1024x1024, from zero.

Build-time only: needs Pillow. The shipped main.py never imports Pillow.
Every story below was first reported on Thursday 26 November 2026.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

BG = (13, 16, 24)
PANEL = (24, 29, 42)
PANEL2 = (30, 36, 52)
INK = (235, 238, 245)
MUT = (168, 178, 196)
GOLD = (232, 184, 74)
RED = (226, 74, 62)
BLUE = (86, 156, 232)
GREEN = (74, 196, 120)
TEAL = (64, 190, 178)
ORANGE = (240, 140, 52)
LINE = (64, 74, 96)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def f(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, font, color, max_w, lh):
    for ln in wrap(d, text, font, max_w):
        d.text((x, y), ln, font=font, fill=color)
        y += lh
    return y


def rrect(d, box, fill, outline=None, rad=6, width=1):
    d.rounded_rectangle(box, radius=rad, fill=fill,
                        outline=outline, width=width)


def tag(d, x, y, text, fg, bg):
    font = f(FB, 10)
    w = d.textlength(text, font=font) + 12
    rrect(d, [x, y, x + w, y + 17], fill=bg, rad=4)
    d.text((x + 6, y + 3), text, font=font, fill=fg)
    return w


img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- header
d.rectangle([0, 0, W, 86], fill=(10, 12, 19))
d.rectangle([0, 86, W, 89], fill=GOLD)
d.text((14, 8), "THE WORLD IN ONE DAY", font=f(FS, 42), fill=INK)
d.text((14, 58), "THURSDAY 26 NOVEMBER 2026  •  36 STORIES  •  ONE DAY'S NEWS",
       font=f(FB, 13), fill=GOLD)
d.text((W - 14, 14), "make.fun", font=f(FB, 15), fill=MUT, anchor="ra")
d.text((W - 14, 36), "news-image", font=f(FR, 12), fill=MUT, anchor="ra")
d.text((W - 14, 56), "26 NOV 2026", font=f(FB, 12), fill=MUT, anchor="ra")

# ---------------------------------------------------------------- KPI strip
kpis = [
    ("31", "DEAD — CAIRO TANKER FIRE", RED),
    ("~900,000", "WITHOUT POWER — STORM", ORANGE),
    ("50,000", "DOW TOPS IT, FIRST TIME", GREEN),
    ("77,000", "UK NET MIGRATION", BLUE),
    ("2M+ BARRELS", "SUPERTANKER HIT — HORMUZ", TEAL),
    ("1.6M", "RUSSIAN TROOPS LOST", GOLD),
]
kx, kw, gap = 14, 160, 4
for i, (num, lab, col) in enumerate(kpis):
    x = kx + i * (kw + gap)
    rrect(d, [x, 96, x + kw, 132], fill=PANEL, outline=LINE, rad=5)
    d.rectangle([x, 96, x + 4, 132], fill=col)
    d.text((x + 10, 100), num, font=f(FB, 17), fill=col)
    d.text((x + 10, 121), lab, font=f(FB, 8), fill=MUT)

# ---------------------------------------------------------------- leads
def lead_art(kind, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 22, 34))
    if kind == "fire":
        # road + tanker + fireball
        d.polygon([(x, y + h), (x + w, y + h), (x + w, y + h - 26),
                   (x, y + h - 26)], fill=(40, 44, 54))
        d.rectangle([x + 30, y + h - 52, x + 150, y + h - 30], fill=(120, 126, 138))
        d.ellipse([x + 155, y + h - 58, x + 185, y + h - 28], fill=(150, 156, 168))
        d.ellipse([x + 95, y + 8, x + 175, y + 78], fill=ORANGE)
        d.ellipse([x + 115, y + 22, x + 160, y + 66], fill=(250, 210, 80))
        d.ellipse([x + 128, y + 34, x + 150, y + 56], fill=(255, 240, 180))
        for cx in (x + 60, x + 200, x + 240):
            d.ellipse([cx, y + 4, cx + 42, y + 34], fill=(90, 96, 112))
        d.text((x + w - 8, y + h - 20), "31 DEAD", font=f(FB, 13),
               fill=(255, 255, 255), anchor="ra")
    elif kind == "storm":
        d.ellipse([x + 30, y + 6, x + 150, y + 56], fill=(70, 80, 100))
        d.ellipse([x + 110, y + 18, x + 230, y + 62], fill=(58, 68, 88))
        d.ellipse([x + 190, y + 2, x + 290, y + 48], fill=(70, 80, 100))
        d.polygon([(x + 150, y + 52), (x + 130, y + 92), (x + 148, y + 92),
                   (x + 128, y + 118)], fill=(250, 220, 90))
        for rx in range(x + 20, x + w - 10, 26):
            d.line([(rx, y + 78), (rx - 6, y + 104)], fill=BLUE, width=2)
        # grounded parade balloon, deflated
        d.ellipse([x + 210, y + 84, x + 300, y + 112], fill=(190, 90, 120))
        d.text((x + 10, y + 8), "PARADE POSTPONED", font=f(FB, 11), fill=INK)
    else:  # football
        d.rectangle([x, y, x + w, y + h], fill=(16, 60, 32))
        for i in range(1, 7):
            lx = x + i * w // 7
            d.line([(lx, y), (lx, y + h)], fill=(200, 220, 200), width=1)
        d.line([(x + 40, y + 12), (x + 40, y + 58)], fill=(250, 220, 90), width=3)
        d.line([(x + 40, y + 12), (x + 64, y + 12)], fill=(250, 220, 90), width=3)
        d.line([(x + 40, y + 12), (x + 16, y + 12)], fill=(250, 220, 90), width=3)
        d.ellipse([x + 150, y + 44, x + 196, y + 76], fill=(150, 90, 40))
        d.line([(x + 150, y + 60), (x + 196, y + 60)], fill=(255, 255, 255), width=2)
        d.rectangle([x + w - 108, y + 6, x + w - 8, y + 34], fill=(10, 12, 19))
        d.text((x + w - 58, y + 11), "39–38", font=f(FB, 15), fill=GOLD,
               anchor="ma")
        d.text((x + 10, y + h - 22), "FINAL KICK WINS IT", font=f(FB, 11),
               fill=(255, 255, 255))


leads = [
    ("1", "CAIRO TANKER FIRE", "fire", RED,
     "Fuel tanker overturns and explodes on Cairo's Ring Road, Giza — "
     "31 dead, 27 vehicles charred. Driver held for speeding at 110 km/h."),
    ("2", "THANKSGIVING STORM", "storm", ORANGE,
     "Severe storm leaves ~900,000 without power and delays 2,000+ flights. "
     "Macy's Parade postponed — first time in 100 years — to Sat 28 Nov."),
    ("3", "NFL THANKSGIVING THRILLERS", "ball", GREEN,
     "Eagles 39–38 Cowboys on a 59-yd FG with 2s left; Bears 39–35 Lions; "
     "Bills 13–10 Chiefs — all three won on the final kick."),
]
lx, lw, lgap = 14, 328, 4
for i, (num, head, art, col, body) in enumerate(leads):
    x = lx + i * (lw + lgap)
    rrect(d, [x, 140, x + lw, 344], fill=PANEL, outline=LINE, rad=6)
    lead_art(art, x + 6, 146, lw - 12, 108)
    d.text((x + 10, 260), num + "  " + head, font=f(FB, 14), fill=col)
    para(d, x + 10, 282, body, f(FR, 11), INK, lw - 20, 15)

# ---------------------------------------------------------------- map + regions
# crude equirectangular continents (lon, lat) -> panel coords
MAP = (14, 352, 640, 520)  # x0, y0, x1, y1
mx0, my0, mx1, my1 = MAP
def proj(lon, lat):
    return (mx0 + (lon + 180) / 360.0 * (mx1 - mx0),
            my0 + (90 - lat) / 180.0 * (my1 - my0))

CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 70), (-80, 73),
     (-70, 62), (-55, 52), (-60, 45), (-75, 35), (-80, 26), (-90, 21),
     (-97, 16), (-105, 20), (-115, 30), (-125, 40), (-125, 49),
     (-140, 60), (-158, 58), (-168, 66)],
    # South America
    [(-80, 9), (-72, 12), (-60, 8), (-52, 5), (-40, -5), (-35, -8),
     (-40, -20), (-48, -28), (-58, -38), (-65, -45), (-70, -52),
     (-73, -40), (-72, -25), (-77, -12), (-80, 9)],
    # Africa
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31),
     (35, 28), (43, 12), (51, 11), (48, 0), (40, -10), (36, -20),
     (32, -29), (20, -35), (15, -27), (12, -18), (9, -2), (9, 4),
     (-8, 5), (-17, 15)],
    # Eurasia
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (18, 56),
     (21, 55), (28, 59), (30, 62), (40, 68), (55, 68), (70, 72), (90, 75),
     (110, 76), (130, 72), (150, 70), (170, 67), (178, 65), (162, 60),
     (158, 52), (142, 50), (135, 43), (127, 40), (122, 31), (118, 25),
     (109, 18), (105, 10), (100, 8), (98, 12), (92, 16), (88, 22),
     (80, 15), (76, 8), (72, 20), (66, 25), (61, 25), (57, 26),
     (52, 28), (48, 30), (44, 29), (40, 32), (36, 36), (30, 36),
     (26, 40), (22, 40), (19, 42), (12, 44), (3, 43), (-2, 37), (-10, 36)],
    # Australia
    [(114, -22), (122, -14), (130, -12), (136, -12), (142, -11), (146, -19),
     (150, -23), (153, -27), (150, -37), (145, -38), (140, -38),
     (135, -35), (129, -32), (124, -33), (118, -35), (114, -31), (114, -22)],
]
rrect(d, [mx0, my0, mx1, my1], fill=(16, 22, 36), outline=LINE, rad=6)
d.text((mx0 + 10, my0 + 6), "WHERE IT HAPPENED — PINS 1–15 = STORIES 1–15",
       font=f(FB, 11), fill=GOLD)
for poly in CONTINENTS:
    d.polygon([proj(lo, la) for lo, la in poly], fill=(44, 62, 84),
              outline=(90, 110, 140))
PINS = [  # (story no, lon, lat)
    (1, 31, 30), (2, -74, 40), (3, -87, 41), (4, 30, 50), (5, -77, 39),
    (6, 56, 26), (7, 34, 31), (8, 7, 51), (9, 107, -6), (10, -1, 52),
    (11, -74, 41), (12, 42, 17), (13, 126, 39), (14, -122, 37),
    (15, 116, 40),
]
for n, lo, la in PINS:
    px, py = proj(lo, la)
    d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED,
              outline=(255, 255, 255), width=1)
    d.text((px, py - 1), str(n), font=f(FB, 9), fill=(255, 255, 255),
           anchor="mm")

# region bar + timeline, right column
RX0, RX1 = 652, 1010
rrect(d, [RX0, 352, RX1, 436], fill=PANEL, outline=LINE, rad=6)
d.text((RX0 + 10, 358), "THE DAY BY REGION — 36 STORIES", font=f(FB, 11),
       fill=GOLD)
REGIONS = [("Americas", 10, BLUE), ("Europe", 9, GREEN),
           ("Asia-Pacific", 8, TEAL), ("Middle East", 7, ORANGE),
           ("Africa", 2, RED)]
bx = RX0 + 10
for name, n, col in REGIONS:
    wseg = (RX1 - RX0 - 20) * n / 36.0
    d.rectangle([bx, 380, bx + wseg, 396], fill=col)
    bx += wseg
d.text((RX0 + 10, 404), "Americas 10   •   Europe 9   •   Asia-Pacific 8",
       font=f(FB, 10), fill=INK)
d.text((RX0 + 10, 420),
       "Middle East 7   •   Africa 2 — Cairo fire, Guinea-Bissau vote delay",
       font=f(FR, 9), fill=MUT)

rrect(d, [RX0, 444, RX1, 520], fill=PANEL, outline=LINE, rad=6)
d.text((RX0 + 10, 450), "THE DAY IN UTC", font=f(FB, 11), fill=GOLD)
TL = [
    ("NIGHT", "Kyiv barrage: 113 drones; Gaza strikes, 3rd night"),
    ("MORNING", "Cairo tanker fire; UK migration 77,000; Dow 50,000"),
    ("AFTERNOON", "US tariffs unveiled; Hormuz tanker hit; ECB pick"),
    ("EVENING", "NFL finales decided on final kicks; storm peaks"),
]
ty = 468
for lab, txt in TL:
    d.text((RX0 + 10, ty), lab, font=f(FB, 9), fill=GOLD)
    d.text((RX0 + 82, ty), txt, font=f(FR, 9), fill=INK)
    ty += 13

# ---------------------------------------------------------------- grid stories
GRID = [
    (4, "KYIV HIT", "Missiles hit a Kyiv shopping centre, 7 wounded; 113 drones "
     "launched overnight; grain ships damaged near Odesa.", "rocket", RED),
    (5, "US TARIFFS", "US unveils proposed tariffs on 14 economies, China capped "
     "at 20%; public hearing set for 25 January.", "pct", BLUE),
    (6, "HORMUZ TANKER", "IRGC: supertanker carrying 2M+ barrels hit by a mine "
     "near Khasab, Strait of Hormuz; blast west of Dubai.", "ship", TEAL),
    (7, "GAZA STRIKES", "Israeli strikes in Deir al-Balah kill 9, incl. a "
     "Hamas-appointed deputy education minister; 3rd straight night.", "blast", RED),
    (8, "GERMANY ARRESTS", "Two Iraqi suspects arrested in Cologne and Heidelberg "
     "over a late-March plot to attack synagogues.", "cuffs", GREEN),
    (9, "BOGOR MINE FLOOD", "Illegal gold mine floods in Bogor, Indonesia: 13 dead, "
     "13 missing about 100 m underground after heavy rain.", "helmet", ORANGE),
    (10, "UK MIGRATION", "UK net migration falls to 77,000 in the year to June "
     "2026 — lowest since 1997 outside the pandemic.", "down", BLUE),
    (11, "DOW 50,000", "Dow Jones tops 50,000 for the first time; Wall Street "
     "wavers as Nvidia and tech stocks retreat.", "chart", GREEN),
    (12, "HOUTHIS STRIKE", "Houthis strike Saudi Red Sea port of Jizan; coalition "
     "intercepts a drone near Jeddah, missiles over Riyadh.", "drone", ORANGE),
    (13, "KIM'S NUCLEAR VOW", "Kim Jong Un vows irreversible nuclear buildup, "
     "accuses the US of escalating threats; tours nuclear plants.", "nuke", RED),
    (14, "HUAWEI GUILTY", "US court finds Huawei guilty of violating Iran "
     "sanctions and IP theft.", "gavel", BLUE),
    (15, "SHENZHOU-24", "China sends Shenzhou-24 with a historic Pakistani "
     "astronaut to the Tiangong space station.", "rocket2", TEAL),
]


def picto(kind, cx, cy, col):
    r = 13
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(18, 22, 34),
              outline=col, width=2)
    if kind in ("rocket", "rocket2"):
        d.polygon([(cx, cy - 8), (cx + 5, cy + 6), (cx, cy + 2),
                   (cx - 5, cy + 6)], fill=col)
        d.polygon([(cx - 3, cy + 5), (cx, cy + 10), (cx + 3, cy + 5)],
                  fill=ORANGE)
    elif kind == "pct":
        d.text((cx, cy), "%", font=f(FB, 14), fill=col, anchor="mm")
    elif kind == "ship":
        d.polygon([(cx - 9, cy + 2), (cx + 9, cy + 2), (cx + 6, cy + 8),
                   (cx - 6, cy + 8)], fill=col)
        d.rectangle([cx - 4, cy - 7, cx + 4, cy + 2], fill=col)
    elif kind == "blast":
        for a in range(8):
            import math
            x2 = cx + 9 * math.cos(a * math.pi / 4)
            y2 = cy + 9 * math.sin(a * math.pi / 4)
            d.line([(cx, cy), (x2, y2)], fill=col, width=2)
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=col)
    elif kind == "cuffs":
        d.ellipse([cx - 9, cy - 4, cx - 1, cy + 4], outline=col, width=2)
        d.ellipse([cx + 1, cy - 4, cx + 9, cy + 4], outline=col, width=2)
        d.line([(cx - 2, cy), (cx + 2, cy)], fill=col, width=2)
    elif kind == "helmet":
        d.arc([cx - 8, cy - 6, cx + 8, cy + 8], 180, 360, fill=col, width=3)
        d.line([(cx - 9, cy + 5), (cx + 9, cy + 5)], fill=col, width=3)
    elif kind == "down":
        d.line([(cx - 7, cy - 7), (cx + 7, cy + 7)], fill=col, width=3)
        d.line([(cx + 7, cy - 1), (cx + 7, cy + 7)], fill=col, width=3)
        d.line([(cx + 1, cy + 7), (cx + 7, cy + 7)], fill=col, width=3)
    elif kind == "chart":
        d.line([(cx - 8, cy + 6), (cx - 3, cy - 1), (cx + 2, cy + 3),
                (cx + 8, cy - 6)], fill=col, width=2)
        d.polygon([(cx + 8, cy - 6), (cx + 4, cy - 6), (cx + 8, cy - 2)],
                  fill=col)
    elif kind == "drone":
        d.ellipse([cx - 9, cy - 3, cx - 3, cy + 3], outline=col, width=2)
        d.ellipse([cx + 3, cy - 3, cx + 9, cy + 3], outline=col, width=2)
        d.rectangle([cx - 3, cy - 2, cx + 3, cy + 2], fill=col)
    elif kind == "nuke":
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], outline=col, width=2)
        d.pieslice([cx - 7, cy - 7, cx + 7, cy + 7], 300, 360, fill=col)
        d.pieslice([cx - 7, cy - 7, cx + 7, cy + 7], 60, 120, fill=col)
        d.pieslice([cx - 7, cy - 7, cx + 7, cy + 7], 180, 240, fill=col)
    elif kind == "gavel":
        d.line([(cx - 7, cy + 7), (cx + 7, cy - 7)], fill=col, width=3)
        d.rectangle([cx - 2, cy - 9, cx + 8, cy - 3], fill=col)
        d.line([(cx - 8, cy + 8), (cx + 8, cy + 8)], fill=col, width=2)


gx, gy = 14, 528
gw, gh, ggap = 242, 76, 4
for i, (n, head, body, kind, col) in enumerate(GRID):
    x = gx + (i % 4) * (gw + ggap)
    y = gy + (i // 4) * (gh + ggap)
    rrect(d, [x, y, x + gw, y + gh], fill=PANEL, outline=LINE, rad=5)
    picto(kind, x + 20, y + 20, col)
    d.text((x + 38, y + 6), f"{n}  {head}", font=f(FB, 10), fill=col)
    para(d, x + 8, y + 30, body, f(FR, 9), INK, gw - 16, 12)

# ---------------------------------------------------------------- also list
ALSO = [
    (16, "Second judge blocks Trump's revised birthright citizenship order."),
    (17, "Duran Duran guitarist Andy Taylor dies at 65."),
    (18, "FCC authorises SpaceX plan for 1 million satellites."),
    (19, "Bank of Korea raises rates to 3.25%."),
    (20, "Spain's Pablo Hernandez de Cos picked as new ECB chief."),
    (21, "Guinea-Bissau military rulers delay elections to 2028."),
    (22, "Bangkok refinery blast injures nine."),
    (23, "Attack in Kuwait kills two Italian technicians, blamed on Iranian drones."),
    (24, "Five European nations buy 430 CV90 combat vehicles."),
    (25, "Myanmar rejects parts of the ICJ Rohingya genocide ruling."),
    (26, "Abrego Garcia lands in Spain after his US case was dismissed."),
    (27, "Trump disputes Q3 GDP revised up to 4.3%."),
    (28, "Judge blocks early FCC review of eight ABC station licences."),
    (29, "ESA images stadium-size crater left by NASA's DART impact."),
    (30, "Hong Kong warns against 'disorder' on fire anniversary (168 killed)."),
    (31, "26/11 Mumbai attacks, 18th anniversary: tributes in India."),
    (32, "CIA public infrastructure hacked; no classified data breached."),
    (33, "Russia has lost 1.6M+ troops in Ukraine since Feb 2022."),
    (34, "Zelenskyy rejects Lukashenko's offer of talks in Moscow."),
    (35, "London Met Police faces demands to dissolve over racial bias."),
    (36, "Italy rebukes Ukraine over strikes on Russian ships in Libyan waters."),
]
d.rectangle([14, 768, 1010, 770], fill=GOLD)
d.text((14, 774), "ALSO ON THURSDAY 26 NOVEMBER", font=f(FB, 13), fill=GOLD)
d.text((1010, 774), "21 MORE STORIES  •  36 IN TOTAL", font=f(FB, 10),
       fill=MUT, anchor="ra")
colw = 328
for i, (n, txt) in enumerate(ALSO):
    x = 14 + (i // 7) * (colw + 4)
    y = 796 + (i % 7) * 22
    d.text((x, y), f"{n}.", font=f(FB, 9), fill=GOLD)
    para(d, x + 20, y, txt, f(FR, 9), INK, colw - 22, 11)

# ---------------------------------------------------------------- footer
rrect(d, [14, 952, 560, 1002], fill=(24, 20, 16), outline=ORANGE, rad=5)
d.text((24, 957), "DATE CHECK — WHAT WAS LEFT OUT, AND WHY", font=f(FB, 10),
       fill=ORANGE)
para(d, 24, 972,
     "Rams 26–13 Packers was Wed 25 Nov, not Thu. The Spanish election "
     "guide is a preview, not a 26 Nov event. 26/11 Mumbai anniversary "
     "IS 26 Nov — counted as story 31.",
     f(FR, 9), INK, 526, 11)
rrect(d, [568, 952, 1010, 1002], fill=PANEL, outline=LINE, rad=5)
d.text((578, 957), "CERTAINTY", font=f(FB, 10), fill=GOLD)
d.text((578, 972), "REPORTED — confirmed by outlets  •  CLAIM — one side's "
       "account (e.g. Hormuz, story 6)", font=f(FR, 9), fill=INK)
d.text((578, 985), "FORECAST — announced plan, not yet done (e.g. tariffs, "
       "story 5)", font=f(FR, 9), fill=INK)
d.text((14, 1008),
       "Sources: AP, Reuters, NY Post, TSN, Bleacher Report, New Straits "
       "Times, webindia123, investsolutions.eu, The Russell Record. "
       "All 36 stories first reported Thu 26 Nov 2026.",
       font=f(FR, 9), fill=MUT)

img.save(OUT, optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
