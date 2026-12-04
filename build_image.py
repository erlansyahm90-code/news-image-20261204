#!/usr/bin/env python3
"""Build entry.png for news-image-20261204 (Friday 4 December 2026).

Draws a one-page newspaper front page, 1024x1024, deterministic:
same input -> same bytes (no timestamps, no randomness, fixed fonts).
Run: python3 build_image.py  (writes entry.png next to this file)
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FD = "/usr/share/fonts/truetype/dejavu"
FN = "/usr/share/fonts/truetype/noto"


def font(name, size):
    for p in (os.path.join(FD, name), os.path.join(FN, name)):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


SERIF = "DejaVuSerif-Bold.ttf"
SERIF_R = "DejaVuSerif.ttf"
SERIF_I = "NotoSerif-Italic.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"

PAPER = (247, 243, 232)
INK = (17, 17, 17)
RED = (179, 18, 46)
NAVY = (27, 58, 92)
GREY = (90, 90, 88)
LGREY = (226, 222, 210)
CARD = (255, 255, 255)
LINE = (120, 118, 110)
STATUS = {
    "OFFICIAL": (27, 94, 32),
    "CONFIRMED": (27, 58, 92),
    "REPORTED": (146, 96, 0),
    "CLAIM": (179, 18, 46),
}

# ---- data: (num, section, headline, line, source, status, keynum, scene, lon, lat)
CARDS = [
    (1, "World", "HUANG GRILLED OVER CHINA CHIPS",
     "Nvidia chief apologises for affair amid Senate probe",
     "Reuters AP AJ BBC", "CONFIRMED", "NVDA -1.3%", "hearing", -77.0, 38.9),
    (2, "Economy", "BITCOIN PLUNGES BELOW $2 TRILLION",
     "Crypto market sinks ~14% on encryption warnings",
     "Reuters AJ AP", "CONFIRMED", "BTC -14%", "bitcoin", -74.0, 40.7),
    (3, "Politics", "TRUMP SIGNS 63 PARDONS",
     "Drug + Clean Air Act cases; Chris Young freed",
     "AP AJ", "OFFICIAL", "63", "pardon", -76.1, 38.3),
    (4, "World", "HOUTHI STRIKE KILLS 4 SYRIAN OFFICERS",
     "Navy commander among dead in Saudi Arabia",
     "AP AJ", "CONFIRMED", "4 KILLED", "strike", 46.7, 24.7),
    (5, "World", "UN CHIEF CONDEMNS SUDAN AID-SITE STRIKE",
     "Guterres urges accountability for attacks on aid staff",
     "AJ", "OFFICIAL", "UN", "un", 32.5, 15.5),
    (6, "Politics", "NORWAY DROPS NOBEL PEACE PRIZE CHAIR",
     "125-year tradition broken in unprecedented move",
     "AP AJ", "CONFIRMED", "125 YRS", "medal", 10.7, 59.9),
    (7, "World", "HAITI FORCES RETAKE GANG-HELD SITES",
     "Salvadoran troops join push near Port-au-Prince",
     "AJ", "CONFIRMED", "2 NATIONS", "troops", -72.3, 18.5),
    (8, "Politics", "LE PEN: NO MORE BILLIONS FOR UKRAINE",
     "Debt risk her 'obsession'; France gave EUR 8bn",
     "Reuters", "CONFIRMED", "EUR 8BN", "podium", 2.35, 48.9),
    (9, "World", "GAZA HOSPITALS FACE FUEL CRISIS",
     "Patients' lives hang in balance as fuel runs out",
     "AJ", "REPORTED", "FUEL", "hospital", 34.45, 31.5),
    (10, "Technology", "MONASH IVF BREACH EXPOSES HEALTH DATA",
     "Sensitive treatment + bank details of patients",
     "Reuters", "CONFIRMED", "01:50 UTC", "lab", 145.0, -37.8),
    (11, "Technology", "BIG TECH: UPGRADE ENCRYPTION NOW",
     "OpenAI, Anthropic, Google, Microsoft sound alarm",
     "Reuters BBC AP", "CONFIRMED", "8 FIRMS", "lock", -122.4, 37.8),
    (12, "World", "KYIV TO MOURN FRIDAY AFTER 3 DAYS OF STRIKES",
     "5 killed, 36 hurt on Thursday, mayor says",
     "AJ Reuters", "OFFICIAL", "5 KILLED", "candle", 30.5, 50.45),
    (13, "World", "GONZALEZ RETURNS FROM EXILE",
     "Venezuela opposition figure back after 2024 vote",
     "AJ", "CONFIRMED", "2024", "plane", -66.9, 10.5),
    (14, "Culture", "UNESCO BACKS ALGERIA'S ZELLIGE ART",
     "Mosaic ruling reignites Morocco row",
     "AJ", "CONFIRMED", "00:06 UTC", "mosaic", 3.05, 36.75),
    (15, "Politics", "CARNEY: CANADA WILL MISS CLIMATE TARGETS",
     "Major projects Bill C-39 passes the House",
     "BBC", "CONFIRMED", "BILL C-39", "parliament", -75.7, 45.4),
    (16, "World", "ABIY TO BECOME ETHIOPIA'S PRESIDENT",
     "Presidential system from 2027 in overhaul",
     "AJ", "CONFIRMED", "2027", "flag", 38.75, 9.0),
]

# ---- data: (num, section, text, outlet, status_or_None)
LIST = [
    (17, "World", "Zelenskyy wants interceptors; Rubio seeks EU help", "AJ", "CONFIRMED"),
    (18, "World", "Tehran claims more tankers hit mines", "AJ", "CLAIM"),
    (19, "World", "Beirut clashes as Hezbollah protests enter day 3", "AJ", None),
    (20, "World", "US Muslim groups report bomb threat at NC mosques", "AJ", "REPORTED"),
    (21, "World", "FBI probes Texas mosque arson, >$1m damage", "AJ", None),
    (22, "World", "Germany's Taiwan ties 'not up to China'", "Reuters", None),
    (23, "World", "Four hurt in Riyadh as Houthi missile intercepted", "AJ", None),
    (24, "World", "50-vehicle pile-up in northern Italy", "AJ", None),
    (25, "World", "Israel kills four in Gaza; al-Hayya's son survives", "AJ", "REPORTED"),
    (26, "World", "500 intl troops to deploy to Gaza in two months", "AJ", "REPORTED"),
    (27, "World", "Boy, 5, drowns as Gaza floods displace thousands", "BBC AJ", None),
    (28, "World", "100+ feared dead on migrant boat from Senegal", "BBC", "REPORTED"),
    (29, "World", "UN warns famine risk in Horn of Africa, seeks $2.8bn aid", "AP", "OFFICIAL"),
    (30, "Politics", "Senate Democrats reelect Schumer as leader", "Reuters AP", None),
    (31, "Politics", "Vance lays out early 2028 pitch beyond Trump", "Reuters", None),
    (32, "Politics", "Senate unanimously passes Epstein files bill", "Reuters AP", None),
    (33, "Politics", "Trump secures 300th judge appointment", "Reuters", None),
    (34, "Politics", "State Dept legal adviser Brock Dahl to resign", "AP", None),
    (35, "Politics", "Trump signs permitting bill for development", "AJ", "OFFICIAL"),
    (36, "Politics", "Eisenkot push leaves Bennett isolated", "AJ Reuters", None),
    (37, "Politics", "Moscow demands release of journalist held by ICE", "AP", None),
    (38, "Politics", "Le Pen vows to revoke Palestine recognition", "AJ", None),
    (39, "Politics", "Burnham: govt 'not dragging our feet' over Rosebank", "BBC", None),
    (40, "Politics", "UK electricity grid operator boss resigns", "BBC", None),
    (41, "Economy", "Musk pledges 2 SpaceX shares per US child, $18bn", "Reuters", None),
    (42, "Economy", "US jobless claims drop to 57.5-year low", "Reuters", "OFFICIAL"),
    (43, "Economy", "Trump: phone call from Fed Chair Warsh", "Reuters", "REPORTED"),
    (44, "Economy", "US oil reserve lowest in 40+ years, 270.5m barrels", "AJ", None),
    (45, "Economy", "Audi, VW boards to meet on US plant", "Reuters", "REPORTED"),
    (46, "Economy", "Intesa EUR 33bn MPS takeover; Generali fix", "Reuters", None),
    (47, "Economy", "1 in 3 Americans skipped care over costs: Gallup", "AP AJ", None),
    (48, "Economy", "T. Rowe Price raises $880m for startups", "TechCrunch", None),
    (49, "Technology", "Nvidia lawyer: China giants fed US on chip rules", "Reuters", None),
    (50, "Technology", "China plans rules on robot romance", "BBC", "REPORTED"),
    (51, "Technology", "Warren: Huang lied, should face prosecution", "TechCrunch", "CLAIM"),
    (52, "Culture", "104th National Christmas Tree lighting in Washington", "AP", None),
    (53, "Culture", "Maceo Parker, James Brown saxophonist, dies at 83", "AP", None),
    (54, "Culture", "Sam Fender + Olivia Dean named Radio 1 song of the year", "BBC", None),
    (55, "Sport", "Judd Trump wins UK Championship QF, faces O'Sullivan", "BBC", None),
    (56, "Sport", "Deeney's Team of the Week: Wirtz, Fernandez, Barnes, Colwill", "BBC", None),
    (57, "Sport", "F1 finale opens in Abu Dhabi", "EssentiallySports", "REPORTED"),
    (58, "Sport", "Five college title games on Friday night", "EssentiallySports", "REPORTED"),
]

TIMELINE = [
    ("00:06", "UNESCO backs zellige"),
    ("00:38", "UN slams Sudan strike"),
    ("00:54", "Trump signs permits law"),
    ("01:00", "Tehran: tankers mined"),
    ("01:35", "Beirut clashes, day 3"),
    ("02:22", "63 pardons signed"),
]

# map pin offsets (badge centre dx, dy from true lon/lat) to avoid overlaps
PIN_OFF = {1: (-20, -8), 2: (16, -16), 3: (-2, 16), 4: (26, 4), 5: (-20, 10),
           6: (-16, -14), 7: (-4, 16), 8: (-18, 4), 9: (-4, 14), 12: (12, -12),
           13: (14, 6), 14: (-20, 14), 15: (25, -28), 16: (16, 10)}

SECTIONS = ["World", "Politics", "Economy", "Technology", "Culture", "Sport"]
N_STORIES, N_REGIONS, N_DRAWN = 58, 28, 16

# ---------- helpers ----------

def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def fit_text(d, text, f, maxw, maxlines):
    """Shorten with ellipsis so wrapped text fits maxlines."""
    lines = wrap(d, text, f, maxw)
    if len(lines) <= maxlines:
        return lines
    out = lines[:maxlines]
    while d.textlength(out[-1] + " ...", font=f) > maxw and len(out[-1]) > 3:
        out[-1] = out[-1][:-1]
    out[-1] = out[-1].rstrip() + " ..."
    return out


def badge(d, x, y, num, r=11):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=NAVY, outline=(255, 255, 255), width=2)
    t = str(num)
    f = font(SANS_B, 12 if len(t) < 2 else 11)
    tw = d.textlength(t, font=f)
    d.text((x + r - tw / 2, y + r - 7), t, font=f, fill=(255, 255, 255))


def chip(d, x, y, status, size=9):
    f = font(SANS_B, size)
    w_ = d.textlength(status, font=f) + 8
    d.rounded_rectangle([x, y, x + w_, y + size + 7], radius=3, fill=STATUS[status])
    d.text((x + 4, y + 1), status, font=f, fill=(255, 255, 255))
    return w_


# ---------- scenes (flat vector illustrations, drawn in code) ----------

def scene(d, kind, x, y, w, h):
    """Draw one coded scene inside box (x,y,w,h)."""
    if kind == "hearing":
        d.rectangle([x, y, x + w, y + h], fill=(58, 74, 96))
        d.rectangle([x, y + h - 26, x + w, y + h], fill=(140, 110, 70))
        d.rectangle([x + w * 0.30, y + h * 0.30, x + w * 0.70, y + h - 26], fill=(90, 60, 40))
        d.rectangle([x + w * 0.34, y + h * 0.42, x + w * 0.66, y + h * 0.52], fill=(240, 235, 220))
        d.ellipse([x + w * 0.44, y + h * 0.10, x + w * 0.56, y + h * 0.34], fill=(232, 190, 150))
        d.rectangle([x + w * 0.42, y + h * 0.32, x + w * 0.58, y + h * 0.44], fill=(30, 30, 34))
        d.rectangle([x + w - 34, y + h - 24, x + w - 6, y + h - 8], fill=(179, 18, 46))
        d.text((x + w - 31, y + h - 23), "LIVE", font=font(SANS_B, 10), fill=(255, 255, 255))
    elif kind == "bitcoin":
        d.rectangle([x, y, x + w, y + h], fill=(247, 147, 26))
        d.ellipse([x + w * 0.30, y + h * 0.12, x + w * 0.70, y + h * 0.88], fill=(255, 255, 255))
        d.text((x + w * 0.40, y + h * 0.28), "B", font=font(SANS_B, 26), fill=(247, 147, 26))
        d.line([(x + 6, y + h * 0.75), (x + w * 0.45, y + h * 0.30), (x + w - 6, y + h * 0.70)],
               fill=(179, 18, 46), width=4)
    elif kind == "pardon":
        d.rectangle([x, y, x + w, y + h], fill=(226, 222, 210))
        d.rectangle([x + w * 0.28, y + h * 0.14, x + w * 0.72, y + h * 0.86], fill=(255, 255, 255),
                    outline=(120, 118, 110))
        for i in range(4):
            yy = y + h * 0.28 + i * 9
            d.line([(x + w * 0.34, yy), (x + w * 0.66, yy)], fill=(120, 118, 110), width=2)
        d.ellipse([x + w * 0.40, y + h * 0.62, x + w * 0.60, y + h * 0.84], fill=(179, 18, 46))
    elif kind == "strike":
        d.rectangle([x, y, x + w, y + h], fill=(52, 48, 44))
        d.rectangle([x + w * 0.15, y + h * 0.55, x + w * 0.85, y + h], fill=(30, 30, 30))
        d.polygon([(x + w * 0.42, y + h * 0.15), (x + w * 0.58, y + h * 0.15),
                   (x + w * 0.66, y + h * 0.55), (x + w * 0.34, y + h * 0.55)], fill=(255, 140, 0))
        d.polygon([(x + w * 0.46, y + h * 0.30), (x + w * 0.54, y + h * 0.30),
                   (x + w * 0.58, y + h * 0.55), (x + w * 0.42, y + h * 0.55)], fill=(255, 220, 80))
    elif kind == "un":
        d.rectangle([x, y, x + w, y + h], fill=(0, 91, 172))
        d.rectangle([x + w * 0.55, y + h * 0.45, x + w * 0.75, y + h * 0.60], fill=(255, 255, 255))
        d.polygon([(x + w * 0.55, y + h * 0.45), (x + w * 0.65, y + h * 0.25),
                   (x + w * 0.75, y + h * 0.45)], fill=(240, 240, 240))
        d.ellipse([x + w * 0.12, y + h * 0.55, x + w * 0.32, y + h * 0.85], fill=(255, 255, 255))
        d.text((x + w * 0.17, y + h * 0.63), "UN", font=font(SANS_B, 12), fill=(0, 91, 172))
    elif kind == "medal":
        d.rectangle([x, y, x + w, y + h], fill=(240, 230, 200))
        d.ellipse([x + w * 0.32, y + h * 0.18, x + w * 0.68, y + h * 0.82], fill=(212, 175, 55),
                  outline=(140, 110, 20), width=2)
        d.text((x + w * 0.44, y + h * 0.38), "1", font=font(SANS_B, 22), fill=(255, 255, 255))
        d.polygon([(x + w * 0.38, y + h * 0.78), (x + w * 0.46, y + h * 0.78),
                   (x + w * 0.50, y + h), (x + w * 0.42, y + h)], fill=(179, 18, 46))
        d.polygon([(x + w * 0.54, y + h * 0.78), (x + w * 0.62, y + h * 0.78),
                   (x + w * 0.58, y + h), (x + w * 0.50, y + h)], fill=(27, 58, 92))
    elif kind == "troops":
        d.rectangle([x, y, x + w, y + h], fill=(110, 140, 90))
        d.rectangle([x, y + h * 0.65, x + w, y + h], fill=(90, 100, 60))
        d.rectangle([x + w * 0.35, y + h * 0.45, x + w * 0.65, y + h * 0.65], fill=(60, 70, 45))
        d.ellipse([x + w * 0.42, y + h * 0.30, x + w * 0.58, y + h * 0.48], fill=(232, 190, 150))
        d.rectangle([x + w * 0.30, y + h * 0.28, x + w * 0.70, y + h * 0.34], fill=(60, 70, 45))
        d.rectangle([x + w * 0.10, y + h * 0.20, x + w * 0.22, y + h * 0.26], fill=(255, 255, 255))
    elif kind == "podium":
        d.rectangle([x, y, x + w, y + h], fill=(27, 58, 92))
        d.rectangle([x + w * 0.30, y + h * 0.55, x + w * 0.70, y + h], fill=(90, 60, 40))
        d.ellipse([x + w * 0.42, y + h * 0.18, x + w * 0.58, y + h * 0.42], fill=(232, 190, 150))
        d.rectangle([x + w * 0.40, y + h * 0.40, x + w * 0.60, y + h * 0.58], fill=(220, 220, 220))
        d.rectangle([x + 6, y + 6, x + 26, y + 20], fill=(255, 255, 255))
        d.rectangle([x + 8, y + 8, x + 14, y + 18], fill=(0, 85, 164))
        d.rectangle([x + 18, y + 8, x + 24, y + 18], fill=(255, 255, 255))
    elif kind == "hospital":
        d.rectangle([x, y, x + w, y + h], fill=(220, 235, 245))
        d.rectangle([x + w * 0.20, y + h * 0.30, x + w * 0.80, y + h], fill=(255, 255, 255),
                    outline=(120, 118, 110))
        d.rectangle([x + w * 0.46, y + h * 0.38, x + w * 0.54, y + h * 0.62], fill=(179, 18, 46))
        d.rectangle([x + w * 0.38, y + h * 0.46, x + w * 0.62, y + h * 0.54], fill=(179, 18, 46))
        d.rectangle([x + w * 0.08, y + h * 0.60, x + w * 0.16, y + h * 0.85], fill=(255, 140, 0))
    elif kind == "lab":
        d.rectangle([x, y, x + w, y + h], fill=(200, 220, 235))
        d.polygon([(x + w * 0.40, y + h * 0.15), (x + w * 0.60, y + h * 0.15),
                   (x + w * 0.70, y + h * 0.60), (x + w * 0.30, y + h * 0.60)], fill=(255, 255, 255),
                  outline=(27, 58, 92))
        d.rectangle([x + w * 0.36, y + h * 0.60, x + w * 0.64, y + h * 0.88], fill=(120, 200, 120))
        d.rectangle([x + w * 0.78, y + h * 0.30, x + w * 0.86, y + h * 0.70], fill=(255, 255, 255),
                    outline=(27, 58, 92))
    elif kind == "lock":
        d.rectangle([x, y, x + w, y + h], fill=(30, 34, 44))
        d.rectangle([x + w * 0.32, y + h * 0.42, x + w * 0.68, y + h * 0.85], fill=(212, 175, 55))
        d.arc([x + w * 0.38, y + h * 0.12, x + w * 0.62, y + h * 0.50], 180, 360,
              fill=(212, 175, 55), width=5)
        d.ellipse([x + w * 0.46, y + h * 0.55, x + w * 0.54, y + h * 0.68], fill=(30, 34, 44))
        d.text((x + w * 0.76, y + h * 0.15), "AI", font=font(SANS_B, 14), fill=(120, 200, 255))
    elif kind == "candle":
        d.rectangle([x, y, x + w, y + h], fill=(40, 40, 48))
        d.rectangle([x + w * 0.42, y + h * 0.45, x + w * 0.58, y + h * 0.90], fill=(240, 235, 220))
        d.ellipse([x + w * 0.44, y + h * 0.15, x + w * 0.56, y + h * 0.42], fill=(255, 200, 60))
        d.ellipse([x + w * 0.47, y + h * 0.24, x + w * 0.53, y + h * 0.38], fill=(255, 140, 0))
    elif kind == "plane":
        d.rectangle([x, y, x + w, y + h], fill=(135, 180, 220))
        d.ellipse([x + 6, y + 6, x + w - 6, y + 22], fill=(255, 255, 255))
        d.polygon([(x + w * 0.25, y + h * 0.45), (x + w * 0.75, y + h * 0.45),
                   (x + w * 0.85, y + h * 0.55), (x + w * 0.15, y + h * 0.55)], fill=(255, 255, 255))
        d.polygon([(x + w * 0.45, y + h * 0.55), (x + w * 0.55, y + h * 0.55),
                   (x + w * 0.50, y + h * 0.75)], fill=(200, 200, 200))
        d.rectangle([x, y + h * 0.80, x + w, y + h], fill=(110, 140, 90))
    elif kind == "mosaic":
        d.rectangle([x, y, x + w, y + h], fill=(0, 120, 100))
        cols = [(255, 220, 80), (255, 255, 255), (0, 85, 164), (179, 18, 46)]
        s = 10
        for i in range(4):
            for j in range(3):
                d.rectangle([x + 8 + i * (s + 3), y + 8 + j * (s + 3),
                             x + 8 + i * (s + 3) + s, y + 8 + j * (s + 3) + s],
                            fill=cols[(i + j) % 4])
        d.rectangle([x + w * 0.62, y + h * 0.55, x + w * 0.92, y + h * 0.85], fill=(255, 255, 255))
        d.text((x + w * 0.66, y + h * 0.62), "Z", font=font(SANS_B, 14), fill=(0, 120, 100))
    elif kind == "parliament":
        d.rectangle([x, y, x + w, y + h], fill=(200, 60, 50))
        d.rectangle([x + w * 0.25, y + h * 0.40, x + w * 0.75, y + h * 0.85], fill=(240, 235, 220))
        d.polygon([(x + w * 0.20, y + h * 0.42), (x + w * 0.50, y + h * 0.15),
                   (x + w * 0.80, y + h * 0.42)], fill=(180, 40, 30))
        for i in range(3):
            xx = x + w * (0.32 + i * 0.18)
            d.rectangle([xx, y + h * 0.55, xx + 8, y + h * 0.85], fill=(120, 100, 80))
    elif kind == "flag":
        d.rectangle([x, y, x + w, y + h], fill=(120, 180, 120))
        d.rectangle([x + 8, y + 8, x + w * 0.55, y + h * 0.55], fill=(0, 120, 60))
        d.rectangle([x + 8, y + h * 0.55, x + w * 0.55, y + h - 8], fill=(255, 220, 0))
        d.rectangle([x + 8, y + h * 0.72, x + w * 0.55, y + h - 8], fill=(220, 40, 40))
        d.ellipse([x + w * 0.60, y + h * 0.30, x + w * 0.85, y + h * 0.70], fill=(255, 220, 0))


# ---------- world map (schematic, equirectangular, lon -180..180, lat -60..85) ----------

CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66), (-80, 62),
     (-75, 58), (-65, 60), (-55, 52), (-60, 47), (-70, 42), (-75, 35), (-80, 32),
     (-81, 25), (-90, 21), (-97, 26), (-105, 20), (-95, 16), (-85, 12), (-80, 8),
     (-92, 14), (-105, 22), (-117, 33), (-125, 40), (-125, 48), (-135, 58), (-155, 58),
     (-165, 60)],
    # South America
    [(-80, 9), (-75, 11), (-62, 11), (-52, 5), (-50, 0), (-44, -3), (-35, -8),
     (-40, -20), (-48, -28), (-58, -38), (-65, -45), (-68, -52), (-73, -50),
     (-73, -37), (-70, -20), (-77, -12), (-81, -5), (-80, 2)],
    # Africa
    [(-17, 15), (-16, 21), (-10, 31), (0, 36), (10, 37), (20, 32), (30, 31),
     (33, 27), (37, 22), (40, 15), (43, 11), (51, 11), (48, 2), (40, -5),
     (40, -15), (35, -25), (32, -29), (26, -34), (19, -35), (16, -28), (12, -18),
     (13, -10), (9, -1), (9, 4), (-8, 5), (-13, 8)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 48), (-5, 50), (0, 51), (5, 53), (8, 57),
     (10, 59), (5, 60), (5, 62), (12, 65), (18, 69), (25, 71), (30, 70),
     (35, 67), (40, 64), (30, 60), (28, 56), (24, 58), (21, 55), (18, 54),
     (12, 54), (8, 57), (3, 58), (-2, 58), (-6, 57), (-10, 54), (-10, 51),
     (-8, 43), (-9, 38), (-6, 36)],
    # Asia
    [(35, 66), (45, 68), (60, 69), (75, 72), (90, 75), (105, 77), (120, 73),
     (140, 72), (160, 70), (178, 66), (170, 60), (162, 56), (155, 52), (142, 50),
     (140, 40), (135, 35), (128, 33), (122, 30), (120, 25), (110, 20), (105, 10),
     (100, 8), (98, 15), (95, 22), (90, 22), (85, 19), (80, 13), (77, 8),
     (73, 16), (68, 22), (62, 25), (57, 26), (52, 28), (48, 30), (44, 29),
     (40, 32), (36, 36), (30, 36), (28, 40), (25, 40), (23, 36), (27, 41),
     (30, 46), (30, 52), (35, 55), (32, 60), (38, 64)],
    # Australia
    [(114, -22), (114, -32), (120, -34), (130, -32), (135, -35), (140, -38),
     (145, -38), (150, -37), (153, -32), (153, -27), (150, -23), (146, -19),
     (142, -11), (136, -12), (132, -11), (126, -14), (122, -17), (118, -20)],
]


def lonlat_to_xy(lon, lat, x0, y0, w, h):
    return (x0 + (lon + 180.0) / 360.0 * w, y0 + (85.0 - lat) / 145.0 * h)

# ---------- page ----------

def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- top strip (y 0-24) ---
    d.rectangle([0, 0, W, 24], fill=NAVY)
    f_top = font(SANS_B, 12)
    d.text((12, 5), "THE WORLD ON ONE PAGE", font=f_top, fill=(255, 255, 255))
    right = "%d DATED STORIES \u00b7 %d REGIONS \u00b7 6 FIELDS \u00b7 EVERY ONE FROM FRIDAY 4 DEC 2026, UTC" % (
        N_STORIES, N_REGIONS)
    f_top2 = font(SANS_B, 11)
    d.text((W - 12 - d.textlength(right, font=f_top2), 6), right, font=f_top2,
           fill=(255, 255, 255))

    # --- masthead (y 28-82) ---
    f_mast = font(SERIF, 52)
    mast = "FRIDAY 4 DECEMBER 2026"
    d.text(((W - d.textlength(mast, font=f_mast)) / 2, 26), mast, font=f_mast, fill=INK)
    d.line([(12, 84), (W - 12, 84)], fill=INK, width=2)

    # --- subhead (y 88-106) ---
    f_sub = font(SERIF_I, 17)
    sub = "Huang grilled over China chips \u00b7 Bitcoin plunges below $2 trillion \u00b7 Trump signs 63 pardons"
    d.text(((W - d.textlength(sub, font=f_sub)) / 2, 89), sub, font=f_sub, fill=RED)

    # --- timeline strip (y 110-130) ---
    d.rectangle([12, 110, W - 12, 130], fill=(232, 228, 216))
    f_tl_h = font(SANS_B, 9)
    d.text((18, 116), "FRIDAY IN UTC", font=f_tl_h, fill=NAVY)
    f_tl = font(SANS, 9)
    x = 18 + d.textlength("FRIDAY IN UTC  ", font=f_tl_h)
    for i, (hh, label) in enumerate(TIMELINE):
        if i:
            d.text((x, 116), "\u00b7", font=f_tl, fill=GREY)
            x += 12
        d.text((x, 116), hh, font=font(SANS_B, 9), fill=RED)
        x += d.textlength(hh, font=f_tl) + 5
        d.text((x, 116), label, font=f_tl, fill=INK)
        x += d.textlength(label, font=f_tl)
    assert x <= W - 12, "timeline overflows: %d" % x

    # --- lead card + map (y 136-326) ---
    lead_x, lead_y, lead_w, lead_h = 12, 136, 496, 190
    d.rectangle([lead_x, lead_y, lead_x + lead_w, lead_y + lead_h], fill=CARD,
                outline=LINE, width=1)
    c = CARDS[0]
    scene(d, "hearing", lead_x + 1, lead_y + 1, 210, lead_h - 2)
    badge(d, lead_x + 8, lead_y + 8, 1)
    chip(d, lead_x + 150, lead_y + 8, c[5])
    tx = lead_x + 222
    f_lh = font(SANS_B, 19)
    for j, ln in enumerate(fit_text(d, c[2], f_lh, lead_w - 234, 2)):
        d.text((tx, lead_y + 10 + j * 22), ln, font=f_lh, fill=INK)
    f_lb = font(SANS, 12)
    for j, ln in enumerate(fit_text(d, c[3], f_lb, lead_w - 234, 2)):
        d.text((tx, lead_y + 58 + j * 15), ln, font=f_lb, fill=INK)
    # data bars
    by = lead_y + 92
    bars = [("NVDA", "-1.3%", 0.35), ("BITCOIN", "-14%", 0.95), ("CRYPTO MKT", "< $2 TRILLION", 1.0)]
    for i, (lab, val, frac) in enumerate(bars):
        yy = by + i * 13
        d.text((tx, yy), lab, font=font(SANS, 10), fill=INK)
        d.rectangle([tx + 82, yy + 2, tx + 82 + 110, yy + 10], outline=GREY)
        d.rectangle([tx + 82, yy + 2, tx + 82 + int(110 * frac), yy + 10], fill=RED)
        d.text((tx + 198, yy), val, font=font(SANS_B, 10), fill=RED)
    f_wm = font(SANS, 11)
    d.text((tx, by + 44), "WHY IT MATTERS", font=font(SANS_B, 11), fill=RED)
    for j, ln in enumerate(fit_text(
            d, "An early 2028 flashpoint on AI and China.",
            f_wm, lead_w - 234, 1)):
        d.text((tx, by + 58 + j * 14), ln, font=f_wm, fill=INK)
    d.text((tx, lead_y + lead_h - 16), "Fri 4 Dec \u00b7 " + c[4], font=font(SANS, 9), fill=GREY)

    # --- map (y 136-326) ---
    map_x, map_y, map_w, map_h = 520, 136, 492, 190
    d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], fill=(214, 228, 240),
                outline=LINE, width=1)
    d.text((map_x + 10, map_y + 6), "WHERE IT HAPPENED \u2014 pins = story numbers",
           font=font(SANS_B, 11), fill=NAVY)
    for poly in CONTINENTS:
        pts = [lonlat_to_xy(lon, lat, map_x, map_y + 22, map_w, map_h - 22) for lon, lat in poly]
        d.polygon(pts, fill=(216, 222, 227), outline=(154, 165, 177))
    for (num, _s, _h, _l, _src, _st, _k, _sc, lon, lat) in CARDS:
        px, py = lonlat_to_xy(lon, lat, map_x, map_y + 22, map_w, map_h - 22)
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
        ox, oy = PIN_OFF.get(num, (0, 0))
        badge(d, px + ox - 9, py + oy - 9, num, r=9)
    d.text((map_x + 10, map_y + map_h - 15), "1 Washington \u00b7 2 New York \u00b7 10 Melbourne \u00b7 12 Kyiv \u00b7 16 Addis Ababa",
           font=font(SANS, 9), fill=GREY)

    # --- small cards grid (y 332-668): 5 cols x 3 rows ---
    gx, gy = 12, 332
    cw, ch, gap = 197, 108, 6
    for idx, c in enumerate(CARDS[1:]):
        col, row = idx % 5, idx // 5
        x = gx + col * (cw + gap)
        y = gy + row * (ch + gap)
        num, _sec, head, line, src, status, keynum, sc, _lon, _lat = c
        d.rectangle([x, y, x + cw, y + ch], fill=CARD, outline=LINE, width=1)
        scene(d, sc, x + 1, y + 1, cw - 2, 46)
        badge(d, x + 5, y + 5, num)
        kw = chip(d, x + cw - 8 - (d.textlength(status, font=font(SANS_B, 9)) + 8), y + 5, status)
        d.text((x + 6, y + 49), keynum, font=font(SANS_B, 10), fill=RED)
        f_ch = font(SANS_B, 11)
        for j, ln in enumerate(fit_text(d, head, f_ch, cw - 12, 2)):
            d.text((x + 6, y + 61 + j * 13), ln, font=f_ch, fill=INK)
        f_cl = font(SANS, 9)
        for j, ln in enumerate(fit_text(d, line, f_cl, cw - 12, 1)):
            d.text((x + 6, y + 87 + j * 11), ln, font=f_cl, fill=GREY)
        d.text((x + 6, y + ch - 9), "Fri 4 Dec \u00b7 " + src, font=font(SANS, 8), fill=GREY)

    # --- ALSO list (y 674-912): 3 columns x 14 items, sections in list order ---
    ly = 674
    d.text((12, ly), "ALSO ON FRIDAY 4 DECEMBER \u2014 42 MORE DATED STORIES, EACH WITH ITS OUTLET",
           font=font(SANS_B, 12), fill=NAVY)
    d.line([(12, ly + 18), (W - 12, ly + 18)], fill=INK, width=1)
    col_w = 330
    y0 = ly + 24
    for ci in range(3):
        cx = 12 + ci * (col_w + 6)
        yy = y0
        cur_sec = None
        for (num, sec, text, outlet, st) in LIST[ci * 14:(ci + 1) * 14]:
            if sec != cur_sec:
                cur_sec = sec
                d.text((cx, yy), sec.upper(), font=font(SANS_B, 10), fill=RED)
                yy += 12
            item = "%d %s (%s)" % (num, text, outlet)
            f_li = font(SANS, 9)
            reserve = 48 if st in ("CLAIM", "REPORTED") else 0
            lines = fit_text(d, item, f_li, col_w - 4 - reserve, 2)
            for k, ln in enumerate(lines):
                d.text((cx, yy), ln, font=f_li, fill=INK)
                if k == len(lines) - 1 and st in ("CLAIM", "REPORTED"):
                    tag = " [%s]" % st
                    d.text((cx + d.textlength(ln, font=f_li) + 3, yy), tag,
                           font=font(SANS_B, 9), fill=STATUS[st])
                yy += 11
            yy += 0
        assert yy <= 912, "ALSO column %d overflows: %d" % (ci, yy)

    # --- DATE CHECK (y 916-956) ---
    dy = 916
    d.rectangle([12, dy, W - 12, dy + 40], outline=RED, width=2)
    d.rectangle([12, dy, 118, dy + 16], fill=RED)
    d.text((18, dy + 2), "DATE CHECK", font=font(SANS_B, 11), fill=(255, 255, 255))
    f_dc = font(SANS, 10)
    dc1 = ("LEFT OUT AS OLDER NEWS: Kyiv Oasis mall strike itself \u2014 Thu 3 Dec 06:50 UTC "
           "\u00b7 Sanchez quits as Socialist leader \u2014 Mon 30 Nov \u00b7 UK net migration 77,000 \u2014 ONS, Thu 26 Nov")
    dc2 = ("Michael Caine dies at 93 \u2014 Mon 1 Dec \u00b7 Ultra-processed food definition \u2014 Tue 2 Dec "
           "\u00b7 Nov temperature record \u2014 first reported Thu 3 Dec.  Hour not proven: Houthi strike, Schumer vote, Eisenkot talks.")
    d.text((18, dy + 19), dc1, font=f_dc, fill=INK)
    d.text((18, dy + 30), dc2, font=f_dc, fill=INK)

    # --- footer legend (y 958-1000) ---
    fy = 962
    fx = 12
    f_lg = font(SANS, 10)
    for st, desc in [("OFFICIAL", "an authority's own word or count"),
                     ("CONFIRMED", "two or more outlets"),
                     ("REPORTED", "one outlet or monitor"),
                     ("CLAIM", "one side's word, unverified")]:
        wch = chip(d, fx, fy, st, size=9)
        fx += wch + 4
        d.text((fx, fy + 1), desc, font=f_lg, fill=INK)
        fx += d.textlength(desc, font=f_lg) + 14
    d.text((12, fy + 20), "Every story here happened, or was first reported, on Friday 4 December 2026. "
           "Sources: Reuters, AP, BBC, Al Jazeera and others.", font=f_lg, fill=GREY)
    d.text((W - 12 - d.textlength("times UTC \u00b7 drawings made in code", font=f_lg), fy + 20),
           "times UTC \u00b7 drawings made in code", font=f_lg, fill=GREY)
    return img


def main():
    img = draw_page()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
