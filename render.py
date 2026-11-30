#!/usr/bin/env python3
"""Render the front page for news-image-20261129 entry 3.

Concept: THE DAY ON A CLOCK. A drawn clock face anchors the page: the four
biggest stories of Sunday 29 November 2026 sit at its four quarters (Spain
at 12, Hormuz at 3, Kyiv at 6, the Aleutian quake at 9), with three more
drawn scenes beside it and a 56-story ledger below. All 63 stories were
verified against live reporting for 29 Nov 2026 (AP, BBC, Guardian,
Reuters, Al Jazeera, USGS, WHO, UPI, OneTurn day digest).
"""
import os
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
NAVY = (20, 33, 61)
NAVY2 = (30, 48, 88)
RED = (180, 35, 24)
GOLD = (176, 141, 30)
BLUE = (29, 78, 216)
TEAL = (13, 110, 110)
GREY = (90, 88, 82)
LIGHT = (232, 226, 212)
WHITE = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


# ---------------------------------------------------------------- stories
# (place, headline) -- every one dated Sunday 29 November 2026.
LEDGER = {
    "EUROPE": [
        ("UK", "DWP takes benefit systems offline after cyberattack"),
        ("FRANCE", "S&P cuts France's outlook to negative"),
        ("GERMANY", "EU ministers to vote on \u20ac10bn human spaceflight plan"),
        ("GEORGIA", "Tens of thousands rally in Tbilisi for EU path"),
        ("ALBANIA", "Student protests in Tirana turn violent; 30 hurt"),
        ("ESTONIA", "Closes its last bus link with Russia on 1 Dec"),
        ("SWITZERLAND", "Voters ease arms exports, ban loud fireworks"),
        ("UK", "Tribunal rejects Argentina bid to halt Falklands drilling"),
        ("BELGIUM", "Court halts Google AI data centre construction"),
        ("LONDON", "France win rugby Nations Championship 40-34"),
        ("ITALY", "Italy win Davis Cup for a fourth straight year"),
        ("SPAIN", "Barcelona beat Deportivo 5-1; Raphinha hat-trick"),
        ("UKRAINE", "Russia says 1,246 drones downed; strikes kill \u226510"),
        ("NETHERLANDS", "Duterte's ICC trial begins in The Hague"),
        ("GREECE", "Crete hit by migrant influx; 2,000 in 24 hours"),
    ],
    "MIDDLE EAST & AFRICA": [
        ("SAUDI ARABIA", "Pakistan sends troops after Houthi strikes on Jeddah"),
        ("YEMEN", "Coalition strikes Ras Isa port; Houthis hit gas sites"),
        ("GAZA", "MSF: Israeli strike kills two staff at a clinic"),
        ("WEST BANK", "First death penalty sought; settlers attack villages"),
        ("ISRAEL", "Eisenkot ends talks with Netanyahu on rotating PM"),
        ("IRAQ", "Iran warns Iraq over border crossings"),
        ("QATAR", "LNG recovery falls short as winter demand rises"),
        ("LIBYA", "Russian flotilla turns back after corvette hit"),
        ("YEMEN", "Gunmen hijack vessel off Yemen, then leave"),
        ("SUDAN", "Drone attacks kill 14 civilians in West Kordofan"),
        ("DR CONGO", "Newborn survives Ebola; M23 violence flares"),
        ("S. AFRICA", "Mashaba elected Johannesburg mayor in ANC deal"),
        ("NIGERIA", "Dangote refinery plans blockbuster IPO"),
        ("UGANDA", "First African trial of mRNA Ebola vaccine begins"),
        ("IRAN", "Rial hits record 3 million per dollar"),
    ],
    "ASIA & OCEANIA": [
        ("CHINA", "Beijing: reunification with Taiwan 'cannot be stopped'"),
        ("N. KOREA", "Binance hack blamed on Pyongyang; $6.3bn taken"),
        ("JAPAN", "Births rise for first time in 11 years"),
        ("BANGLADESH", "Two dead in clashes ahead of Hasina's return"),
        ("MYANMAR", "Airstrikes kill 60+, including at a wedding"),
        ("AFGHANISTAN", "School blast kills 10 students in Kunar"),
        ("PAKISTAN", "11 coal miners abducted and killed in Balochistan"),
        ("S. KOREA", "Rescue after two vessels collide off Incheon"),
        ("HONG KONG", "Warehouse fire in Tsing Yi; citywide checks ordered"),
        ("LAOS", "Graduates from UN least-developed country list"),
        ("INDONESIA", "Boy rescued from a 30-metre borehole"),
        ("AUSTRALIA", "Coalition wins Victoria; Wilson first woman premier"),
        ("AUSTRALIA", "England win T20 series 3-1 in Sydney"),
        ("FIJI", "Fiji win Dubai Sevens men's title"),
    ],
    "THE AMERICAS": [
        ("USA", "M5.0 quake shakes Los Angeles; LAX windows shatter"),
        ("USA", "Indiana bank seized; largest US failure since 2024"),
        ("USA", "Nvidia chips found at China site linked to Alice Huang"),
        ("USA", "SpaceX denies report Iran used Starlink in attacks"),
        ("USA", "OpenAI countersues Apple over trade secrets"),
        ("USA", "Webb finds near-pristine galaxy from 13bn years ago"),
        ("COSTA RICA", "UN rapporteur Albanese barred from entry"),
        ("HONDURAS", "Bus crash kills at least nine"),
        ("ECUADOR", "El Ni\u00f1o floods hit Peru and Ecuador; 34 dead"),
        ("BRAZIL", "Palmeiras win Copa Libertadores"),
        ("USA", "Macy's Thanksgiving Parade marks its 100th year"),
        ("USA", "Beach Boys co-founder Mike Love dies at 85"),
    ],
}

FEATURED = 7  # Spain, Hormuz, Kyiv, Aleutian (clock) + Taiwan, Gaza, Duterte (scenes)
N_STORIES = FEATURED + sum(len(v) for v in LEDGER.values())
PLACES = set()
for col in LEDGER.values():
    for place, _ in col:
        PLACES.add(place)
PLACES.update(["SPAIN", "HORMUZ", "KYIV", "ALEUTIANS", "TAIWAN", "GAZA", "THE HAGUE"])
N_REGIONS = len(PLACES)

# ---------------------------------------------------------------- helpers

def wrap(draw, text, fnt, width):
    """Wrap text to the given pixel width, max 2 lines (ellipsis if longer)."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
            if len(lines) == 2:
                break
    if cur and len(lines) < 2:
        lines.append(cur)
    if len(lines) == 2:
        # check the remainder was fully consumed
        joined = " ".join(lines)
        if joined != text:
            lines[1] = lines[1].rstrip()
            while draw.textlength(lines[1] + "\u2026", font=fnt) > width and len(lines[1]) > 3:
                lines[1] = lines[1][:-1].rstrip()
            lines[1] += "\u2026"
    return lines


def rule(d, x0, x1, y, color=INK, w=2):
    d.line([(x0, y), (x1, y)], fill=color, width=w)


def draw_ballot(d, cx, cy, s, box_color, lid_color):
    """Small ballot box with a slip going in."""
    d.rectangle([cx - s // 2, cy - s // 4, cx + s // 2, cy + s // 2], fill=box_color, outline=INK, width=2)
    d.rectangle([cx - s // 2 - 3, cy - s // 4 - 6, cx + s // 2 + 3, cy - s // 4], fill=lid_color, outline=INK, width=2)
    d.line([(cx - 6, cy - s // 4 - 6), (cx + 2, cy - s // 2 - 12)], fill=WHITE, width=3)
    d.line([(cx - 6, cy - s // 4 - 6), (cx + 2, cy - s // 2 - 12)], fill=INK, width=1)
    d.line([(cx - s // 5, cy + s // 8), (cx - s // 12, cy + s // 4), (cx + s // 5, cy - s // 12)],
           fill=WHITE, width=3)


def draw_tanker(d, cx, cy, s):
    """Burning tanker: hull, deck, smoke and flame."""
    d.polygon([(cx - s // 2, cy), (cx + s // 2, cy), (cx + s // 2 - 8, cy + s // 5),
               (cx - s // 2 + 8, cy + s // 5)], fill=NAVY2, outline=INK)
    d.rectangle([cx - s // 4, cy - s // 4, cx - s // 8, cy], fill=RED, outline=INK)
    d.rectangle([cx + s // 8, cy - s // 5, cx + s // 4, cy], fill=RED, outline=INK)
    # flame
    d.polygon([(cx - s // 5, cy - s // 4), (cx - s // 8, cy - s // 2),
               (cx, cy - s // 4 - 4), (cx + s // 8, cy - s // 2),
               (cx + s // 5, cy - s // 4)], fill=(232, 120, 20), outline=RED)
    # smoke
    for i, r in enumerate([7, 9, 11]):
        d.ellipse([cx - s // 4 + i * 10 - r, cy - s // 2 - i * 12 - r,
                   cx - s // 4 + i * 10 + r, cy - s // 2 - i * 12 + r],
                  fill=(120, 120, 120))
    d.line([(cx - s // 2 - 6, cy + s // 5 + 4), (cx + s // 2 + 6, cy + s // 5 + 4)],
           fill=TEAL, width=3)


def draw_dove(d, cx, cy, s):
    """Stylised white dove with an olive branch."""
    d.ellipse([cx - s // 2, cy - s // 6, cx + s // 3, cy + s // 6], fill=WHITE, outline=INK, width=2)
    d.ellipse([cx + s // 6, cy - s // 3, cx + s // 2, cy - s // 12], fill=WHITE, outline=INK, width=2)
    d.polygon([(cx - s // 2, cy - s // 12), (cx - s // 2 - s // 4, cy - s // 6),
               (cx - s // 2 - s // 4, cy + s // 12)], fill=WHITE, outline=INK)
    d.arc([cx - s // 4, cy - s // 2, cx + s // 4, cy + s // 6], 200, 340, fill=INK, width=2)
    d.line([(cx + s // 3, cy + s // 6), (cx + s // 2, cy + s // 3)], fill=(90, 140, 60), width=3)
    d.ellipse([cx + s // 2 - 4, cy + s // 3 - 3, cx + s // 2 + 4, cy + s // 3 + 3],
              fill=(90, 140, 60))


def draw_seismo(d, cx, cy, s):
    """Seismograph trace on a small screen."""
    d.rectangle([cx - s // 2, cy - s // 3, cx + s // 2, cy + s // 3], fill=WHITE, outline=INK, width=2)
    pts = [(cx - s // 2 + 4, cy), (cx - s // 4, cy - 4), (cx - s // 6, cy + 5),
           (cx - s // 12, cy - s // 4), (cx, cy + s // 4), (cx + s // 8, cy - s // 5),
           (cx + s // 5, cy + 4), (cx + s // 2 - 4, cy)]
    d.line(pts, fill=RED, width=2)
    d.line([(cx - s // 2, cy + s // 3 + 8), (cx + s // 2, cy + s // 3 + 8)], fill=INK, width=3)


def draw_scales(d, cx, cy, s):
    """Scales of justice (The Hague)."""
    d.line([(cx, cy - s // 2), (cx, cy + s // 2)], fill=INK, width=3)
    d.line([(cx - s // 2, cy - s // 4), (cx + s // 2, cy - s // 4)], fill=INK, width=3)
    for sx in (-1, 1):
        x = cx + sx * s // 2
        d.line([(x, cy - s // 4), (x - s // 6, cy + s // 8)], fill=INK, width=2)
        d.line([(x, cy - s // 4), (x + s // 6, cy + s // 8)], fill=INK, width=2)
        d.arc([x - s // 6, cy + s // 8 - 4, x + s // 6, cy + s // 8 + 10], 0, 180, fill=INK, width=2)
    d.ellipse([cx - 4, cy - s // 2 - 4, cx + 4, cy - s // 2 + 4], fill=GOLD, outline=INK)


def draw_helmet(d, cx, cy, s):
    """UN blue helmet (Gaza stabilisation force)."""
    d.pieslice([cx - s // 2, cy - s // 2, cx + s // 2, cy + s // 2], 180, 360,
               fill=(40, 90, 200), outline=INK, width=2)
    d.rectangle([cx - s // 2 - 4, cy - 2, cx + s // 2 + 4, cy + 6], fill=(40, 90, 200),
                outline=INK, width=2)
    d.text((cx, cy - s // 4), "UN", font=font(SANS_B, 13), fill=WHITE, anchor="mm")


# ---------------------------------------------------------------- page
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    d.rectangle([0, 0, W, 100], fill=NAVY)
    d.text((28, 16), "THE WORLD IN ONE DAY", font=font(SERIF, 44), fill=WHITE)
    d.text((996, 24), "SUNDAY 29 NOVEMBER 2026", font=font(SANS_B, 19),
           fill=(212, 175, 55), anchor="ra")
    d.text((996, 52), "THE DAY THE WORLD VOTED, BURNED AND SHOOK",
           font=font(SANS, 12), fill=(200, 205, 220), anchor="ra")
    d.line([(28, 88), (996, 88)], fill=(212, 175, 55), width=2)
    d.text((28, 92), "", font=font(SANS, 10), fill=INK)  # spacer, no-op

    # ---- lead band: Spain
    d.text((28, 112), "SPAIN TURNS RIGHT", font=font(SERIF, 44), fill=RED)
    d.text((28, 172),
           "PP and Vox win 186 of 350 seats \u2014 past the 176 majority \u2014 as S\u00e1nchez",
           font=font(SANS, 15), fill=INK)
    d.text((28, 192),
           "concedes after eight years in power. Turnout 80%, a four-decade record.",
           font=font(SANS, 15), fill=INK)
    # seat bars (max 350)
    bars = [("PP", 133, NAVY2), ("VOX", 52, RED), ("PSOE", 116, (200, 60, 60))]
    bx, by = 28, 222
    for name, seats, col in bars:
        d.text((bx, by), name, font=font(SANS_B, 13), fill=INK)
        d.rectangle([bx + 52, by + 2, bx + 52 + int(seats / 350 * 470), by + 15],
                    fill=col)
        d.text((bx + 52 + int(seats / 350 * 470) + 6, by),
               str(seats), font=font(SANS_B, 13), fill=INK)
        by += 22
    d.line([(bx + 52 + int(176 / 350 * 470), 218),
            (bx + 52 + int(176 / 350 * 470), 286)], fill=INK, width=2)
    d.text((bx + 52 + int(176 / 350 * 470) + 4, 286), "majority 176",
           font=font(SANS, 11), fill=GREY)

    # ---- lead band right: Hormuz + Kyiv boxes
    def lead_box(x, y, w, h, accent, head, body):
        d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=INK, width=2)
        d.rectangle([x, y, x + w, y + 5], fill=accent)
        hl = wrap(d, head, font(SANS_B, 15), w - 24)
        yy = y + 12
        for ln in hl:
            d.text((x + 12, yy), ln, font=font(SANS_B, 15), fill=accent)
            yy += 18
        bl = wrap(d, body, font(SANS, 12), w - 24)
        for ln in bl:
            d.text((x + 12, yy + 2), ln, font=font(SANS, 12), fill=INK)
            yy += 15

    lead_box(652, 112, 344, 86, RED, "TWO TANKERS HIT MINES IN HORMUZ",
             "Iran's Revolutionary Guard claims mines struck two "
             "tankers as the US blockade holds.")
    lead_box(652, 210, 344, 86, BLUE, "KYIV OFFERS FRONT-LINE CEASEFIRE",
             "Zelensky tells Al Jazeera Ukraine will stop on the "
             "current line \u2014 'a very big compromise'.")

    # ---- clock band: the four biggest stories are the clock's quarters
    d.text((28, 306), "THE DAY ON A CLOCK", font=font(SANS_B, 14), fill=NAVY)
    rule(d, 28, 996, 326, color=NAVY, w=2)
    cx, cy, r = 185, 430, 88
    d.ellipse([cx - r - 6, cy - r - 6, cx + r + 6, cy + r + 6], fill=NAVY)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE, outline=INK, width=2)
    import math
    for i in range(12):
        if i % 3 == 0:
            continue  # quarters carry icons instead of ticks
        a = math.radians(i * 30 - 90)
        x0 = cx + (r - 12) * math.cos(a)
        y0 = cy + (r - 12) * math.sin(a)
        x1 = cx + (r - 3) * math.cos(a)
        y1 = cy + (r - 3) * math.sin(a)
        d.line([(x0, y0), (x1, y1)], fill=INK, width=1)
    # icon-numerals at the four quarters (drawn small, clear of the hands)
    draw_ballot(d, cx, cy - r + 26, 30, RED, NAVY2)          # 12: Spain
    draw_tanker(d, cx + r - 26, cy, 30)                      # 3: Hormuz
    draw_dove(d, cx, cy + r - 26, 30)                        # 6: Kyiv
    draw_seismo(d, cx - r + 26, cy, 30)                      # 9: Aleutians
    # short hands, 6 o'clock: the day ends where it began
    d.line([(cx, cy), (cx - 10, cy + 44)], fill=INK, width=5)
    d.line([(cx, cy), (cx, cy - 54)], fill=INK, width=4)
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=RED)
    d.text((cx + 42, cy + 52), "29 NOV", font=font(SANS_B, 11), fill=NAVY, anchor="mm")
    d.text((cx, cy + r + 14), "12 SPAIN  \u00b7  3 HORMUZ  \u00b7  6 KYIV  \u00b7  9 ALEUTIANS",
           font=font(SANS_B, 11), fill=NAVY, anchor="ma")

    # ---- scene cards (right of clock)
    def scene(x, y, w, h, accent, kicker, head, body, draw_fn):
        d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=INK, width=2)
        d.rectangle([x, y, x + w, y + 4], fill=accent)
        draw_fn(d, x + w // 2, y + 62, 72)
        d.text((x + 10, y + 108), kicker, font=font(SANS_B, 11), fill=accent)
        lines = wrap(d, head, font(SANS_B, 13), w - 20)
        yy = y + 126
        for ln in lines:
            d.text((x + 10, yy), ln, font=font(SANS_B, 13), fill=INK)
            yy += 16
        blines = wrap(d, body, font(SANS, 11), w - 20)
        for ln in blines:
            d.text((x + 10, yy + 2), ln, font=font(SANS, 11), fill=GREY)
            yy += 13

    scene(352, 336, 206, 209, NAVY2, "TAIWAN \u00b7 TAIPEI",
          "DPP gains; KMT holds Taipei",
          "Voters back ending the nuclear-free policy.",
          lambda dd, x, y, s: draw_ballot(dd, x, y, s, NAVY2, RED))
    scene(570, 336, 206, 209, BLUE, "GAZA",
          "Stabilisation force approved",
          "Israel backs a pilot deployment of the force.",
          draw_helmet)
    scene(788, 336, 208, 209, TEAL, "THE HAGUE",
          "Duterte's ICC trial begins",
          "Ex-president, 81, faces ICC atrocity charges.",
          draw_scales)

    # ---- ledger
    d.text((28, 560),
           "THE REST OF THE DAY \u2014 %d MORE STORIES, EVERY ONE DATED 29 NOVEMBER 2026"
           % (N_STORIES - FEATURED),
           font=font(SANS_B, 14), fill=NAVY)
    rule(d, 28, 996, 580, color=NAVY, w=2)
    col_w = 233
    col_x = [28, 273, 518, 763]
    y = 588
    for ci, (region, items) in enumerate(LEDGER.items()):
        x = col_x[ci]
        d.text((x, y), region, font=font(SANS_B, 12), fill=RED)
        yy = y + 17
        for place, text in items:
            full = place + " \u2014 " + text
            lines = wrap(d, full, font(SANS, 11), col_w)
            for ln in lines:
                d.text((x, yy), ln, font=font(SANS, 11), fill=INK)
                yy += 12
            yy += 1
        # column separator
        if ci < 3:
            d.line([(x + col_w + 6, y), (x + col_w + 6, 978)], fill=LIGHT, width=1)

    # ---- footer
    rule(d, 28, 996, 990, color=GREY, w=1)
    d.text((28, 996),
           "Sources: AP \u00b7 BBC \u00b7 The Guardian \u00b7 Reuters \u00b7 Al Jazeera \u00b7 USGS \u00b7 WHO \u00b7 UPI",
           font=font(SANS, 11), fill=GREY)
    d.text((996, 996),
           "%d dated stories \u00b7 %d regions \u00b7 29 Nov 2026" % (N_STORIES, N_REGIONS),
           font=font(SANS_B, 11), fill=NAVY, anchor="ra")
    return img


if __name__ == "__main__":
    img = build()
    # Local build tool: write the pre-rendered page next to the entry via
    # $MAKEFUN_OUTPUT_DIR (set to this directory when rendering locally).
    # Never a bare relative path: the grader's cwd is not the program dir.
    out = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "frontpage.png")
    img.save(out, optimize=True)
    print("stories:", N_STORIES, "regions:", N_REGIONS)
    print("saved", out)
