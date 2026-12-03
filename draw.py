#!/usr/bin/env python3
"""Draw the front page of 3 December 2026 world news as a 1024x1024 PNG.

Newspaper layout, drawn from scratch with PIL:
masthead + date, one lead story, a numbers strip, and a 2x3 grid of
short stories, each with a small hand-drawn pictogram. Deterministic:
no timestamps, no randomness, fixed fonts.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (246, 241, 229)
INK = (26, 26, 26)
RED = (179, 38, 30)
BLUE = (31, 78, 121)
GREY = (110, 105, 92)
BAND = (26, 26, 26)
LINE = (180, 172, 152)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)      # noqa: E731
SERIF = lambda s: font("DejaVuSerif.ttf", s)            # noqa: E731
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)        # noqa: E731
SANS = lambda s: font("DejaVuSans.ttf", s)              # noqa: E731


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, y, x1, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def pictogram(draw, kind, x, y, s, color):
    """Small 64px pictograms, one per story, drawn with plain shapes."""
    if kind == "train":  # Kim's armoured train to Beijing
        draw.rectangle([x, y + 14, x + s, y + s - 16], outline=color, width=4)
        draw.rectangle([x + 8, y + 22, x + s - 8, y + 40], outline=color, width=3)
        draw.line([(x + s // 3, y + 22), (x + s // 3, y + 40)], fill=color, width=3)
        draw.line([(x + 2 * s // 3, y + 22), (x + 2 * s // 3, y + 40)], fill=color, width=3)
        for cx in (x + 14, x + s - 14):
            draw.ellipse([cx - 6, y + s - 16, cx + 6, y + s - 4], fill=color)
    elif kind == "document":  # Epstein files bill
        draw.rectangle([x + 8, y + 4, x + s - 8, y + s - 6], outline=color, width=4)
        for i, yy in enumerate((y + 16, y + 28, y + 40)):
            draw.line([(x + 16, yy), (x + s - 16, yy)], fill=color, width=3)
        draw.line([(x + s - 8, y + 4), (x + s - 8, y + 18)], fill=color, width=3)
    elif kind == "flag":  # US military aid to Syria
        draw.line([(x + 10, y + 4), (x + 10, y + s - 4)], fill=color, width=4)
        draw.polygon([(x + 10, y + 6), (x + s - 6, y + 16), (x + 10, y + 28)], fill=color)
    elif kind == "dome":  # India's parliament
        draw.arc([x + 8, y + 6, x + s - 8, y + s - 6], 180, 360, fill=color, width=4)
        draw.rectangle([x + 4, y + s - 22, x + s - 4, y + s - 14], fill=color)
        for cx in (x + 16, x + s // 2, x + s - 16):
            draw.rectangle([cx - 3, y + s - 34, cx + 3, y + s - 22], fill=color)
    elif kind == "wave":  # Alaska quake, tsunami warning
        for i, yy in enumerate((y + 16, y + 32, y + 48)):
            pts = []
            for t in range(0, s + 1, 8):
                import math
                pts.append((x + t, yy + 5 * math.sin(t / 9.0 + i)))
            draw.line(pts, fill=color, width=4)
    elif kind == "bus":  # Myanmar bus crash
        draw.rectangle([x + 2, y + 12, x + s - 2, y + s - 18], outline=color, width=4)
        for wx in (x + 10, x + 28, x + 46):
            draw.rectangle([wx, y + 20, wx + 12, y + 32], outline=color, width=3)
        for cx in (x + 16, x + s - 16):
            draw.ellipse([cx - 7, y + s - 18, cx + 7, y + s - 4], fill=color)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36  # side margin

    # ---- Masthead ----
    title = "The World in One Page"
    tf = SERIF_B(58)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 26), title, font=tf, fill=INK)
    date = "THURSDAY  ·  3 DECEMBER 2026"
    df = SANS_B(21)
    dw = d.textlength(date, font=df)
    d.text(((W - dw) / 2, 102), date, font=df, fill=RED)
    rule(d, mx, 138, W - mx, 3)
    rule(d, mx, 144, W - mx, 1)

    # ---- Lead story: Buffett ----
    y = 162
    d.text((mx, y), "OBITUARY  ·  OMAHA", font=SANS_B(20), fill=RED)
    y += 30
    head = "Buffett dies at 96"
    hf = SERIF_B(52)
    d.text((mx, y), head, font=hf, fill=INK)
    y += 66
    stand = ("Warren Buffett, the Berkshire Hathaway chairman known as the "
             "Oracle of Omaha, has died aged 96. Tributes poured in from "
             "investors and world leaders.")
    y = draw_lines(d, mx, y, wrap(d, stand, SERIF(22), W - 2 * mx),
                   SERIF(22), INK, 30)
    rule(d, mx, y + 10, W - mx, 1, LINE)

    # ---- Numbers strip ----
    band_y = y + 22
    band_h = 46
    d.rectangle([mx, band_y, W - mx, band_y + band_h], fill=BAND)
    nums = "SENSEX  −852  ·  NIFTY  25,670  ·  BRENT  $96+  ·  GOLD  +0.91%"
    nf = SANS_B(20)
    nw = d.textlength(nums, font=nf)
    d.text(((W - nw) / 2, band_y + 11), nums, font=nf, fill=(246, 241, 229))

    # ---- 2 x 3 story grid ----
    grid_top = band_y + band_h + 22
    grid_bottom = H - 34
    col_w = (W - 2 * mx - 28) // 2
    row_h = (grid_bottom - grid_top) // 3
    stories = [
        ("ASIA  ·  BEIJING", "Kim arrives in Beijing",
         "Kim Jong Un reached Beijing by armoured train for his first "
         "state visit to China in 15 years.", "train"),
        ("USA  ·  WASHINGTON", "Senate passes Epstein files bill",
         "The Senate voted to let states and victims sue for the Epstein "
         "files, sending the bill to Trump.", "document"),
        ("MIDDLE EAST  ·  SYRIA", "Trump authorises aid to Syria",
         "The US president approved American military aid to Syria, "
         "the White House said on Thursday.", "flag"),
        ("INDIA  ·  NEW DELHI", "Parliament grows to 850 seats",
         "The Lok Sabha passed the delimitation bill with 363 votes, "
         "raising seats to 850 with a 33% women's quota.", "dome"),
        ("DISASTER  ·  ALASKA", "7.5 quake, tsunami warning",
         "A magnitude 7.5 earthquake struck near Alaska's Aleutian "
         "Islands, triggering a tsunami warning.", "wave"),
        ("ASIA  ·  MYANMAR", "Bus crash kills at least 24",
         "A bus crash in Myanmar killed at least 24 people, including "
         "students and staff, officials said.", "bus"),
    ]
    for i, (kicker, headline, body, icon) in enumerate(stories):
        col, row = i % 2, i // 2
        cx = mx + col * (col_w + 28)
        cy = grid_top + row * row_h
        if row > 0:
            rule(d, mx, cy - 11, W - mx, 1, LINE)
        pictogram(d, icon, cx, cy + 6, 56, BLUE)
        tx = cx + 72
        tw2 = col_w - 72
        d.text((tx, cy), kicker, font=SANS_B(15), fill=RED)
        hl = wrap(d, headline, SANS_B(23), tw2)
        yy = draw_lines(d, tx, cy + 22, hl, SANS_B(23), INK, 28)
        draw_lines(d, tx, yy + 4, wrap(d, body, SANS(17), tw2),
                   SANS(17), (60, 58, 50), 22)

    # ---- Footer ----
    rule(d, mx, H - 30, W - mx, 1, LINE)
    foot = "All events of Thursday 3 December 2026  ·  Sources: AP, AFP, wire reports"
    ff = SANS(15)
    fw = d.textlength(foot, font=ff)
    d.text(((W - fw) / 2, H - 24), foot, font=ff, fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
