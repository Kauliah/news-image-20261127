#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news front page, 1024x1024 PNG.

Design: a hero-led newspaper front page, deliberately different from the
equal 6-panel broadsheet of earlier days. One big lead story (EU summit)
with a drawn illustration, then a row of three compact stories with small
icon squares, then a row of two wider stories. All art is drawn with PIL
shapes; no external images.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

PAPER = (247, 243, 234)
INK = (18, 24, 34)
NAVY = (16, 38, 63)
NAVY_DARK = (11, 28, 48)
GOLD = (232, 182, 76)
GOLD_DARK = (176, 128, 32)
CARD = (255, 255, 255)
CARD_LINE = (205, 198, 184)
MUTED = (92, 96, 104)
RED = (158, 42, 34)
BLUE = (31, 92, 168)
TEAL = (16, 110, 96)
GREEN = (34, 122, 62)
ORANGE = (196, 94, 22)
PURPLE = (92, 64, 140)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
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


def star_points(cx, cy, r_out, r_in, rot=-90):
    pts = []
    for i in range(10):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 36)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def draw_eu_panel(d, x0, y0, x1, y1):
    """EU flag panel: blue field, ring of gold stars, one star missing."""
    d.rectangle([x0, y0, x1, y1], fill=(13, 45, 107))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    R = (y1 - y0) // 2 - 42
    for k in range(12):
        a = math.radians(-90 + k * 30)
        sx, sy = cx + R * math.cos(a), cy + R * math.sin(a)
        pts = star_points(sx, sy, 17, 7)
        if k == 0:  # the missing deal: one star only an outline
            d.polygon(pts, outline=(232, 182, 76), width=3)
        else:
            d.polygon(pts, fill=GOLD)
    # a thin crack through the ring, top to bottom
    d.line([(cx, y0 + 14), (cx + 10, cy - 30), (cx - 8, cy + 26), (cx + 4, y1 - 14)],
           fill=(13, 45, 107), width=5)
    d.line([(cx, y0 + 14), (cx + 10, cy - 30), (cx - 8, cy + 26), (cx + 4, y1 - 14)],
           fill=(255, 255, 255), width=2)
    d.text((cx, y1 - 26), "NO DEAL", font=font(BOLD, 20), fill=(255, 255, 255),
           anchor="mb")


def icon_drone(d, x0, y0, s):
    d.rounded_rectangle([x0, y0, x0 + s, y0 + s], radius=8, fill=(214, 228, 240))
    cx, cy = x0 + s // 2, y0 + s // 2 + 2
    d.ellipse([cx - 16, cy - 9, cx + 16, cy + 9], fill=(38, 52, 70))
    d.ellipse([cx - 4, cy - 3, cx + 4, cy + 3], fill=(232, 182, 76))
    for dx in (-26, 26):
        d.line([(cx + dx * 0.55, cy), (cx + dx, cy - 12)], fill=(38, 52, 70), width=3)
        d.ellipse([cx + dx - 13, cy - 17, cx + dx + 13, cy - 13], fill=(90, 104, 122))
    d.line([(cx - 8, cy + 9), (cx - 8, cy + 16)], fill=(38, 52, 70), width=3)
    d.line([(cx + 8, cy + 9), (cx + 8, cy + 16)], fill=(38, 52, 70), width=3)


def icon_storm(d, x0, y0, s):
    d.rounded_rectangle([x0, y0, x0 + s, y0 + s], radius=8, fill=(220, 228, 236))
    cx, cy = x0 + s // 2, y0 + s // 2 - 6
    d.ellipse([cx - 26, cy - 8, cx - 2, cy + 12], fill=(84, 102, 122))
    d.ellipse([cx - 12, cy - 16, cx + 16, cy + 12], fill=(64, 82, 102))
    d.ellipse([cx + 6, cy - 6, cx + 28, cy + 12], fill=(84, 102, 122))
    d.polygon([(cx + 2, cy + 10), (cx - 6, cy + 30), (cx + 2, cy + 30),
               (cx - 4, cy + 46), (cx + 12, cy + 22), (cx + 4, cy + 22),
               (cx + 12, cy + 10)], fill=(240, 196, 60))
    for dx in (-22, 22):
        d.line([(cx + dx, cy + 34), (cx + dx, cy + 44)], fill=(52, 120, 180), width=4)


def icon_scales(d, x0, y0, s):
    d.rounded_rectangle([x0, y0, x0 + s, y0 + s], radius=8, fill=(240, 232, 214))
    cx, cy = x0 + s // 2, y0 + s // 2
    d.line([(cx, cy - 22), (cx, cy + 20)], fill=(122, 84, 30), width=4)
    d.line([(cx - 22, cy - 16), (cx + 22, cy - 16)], fill=(122, 84, 30), width=4)
    d.ellipse([cx - 4, cy - 26, cx + 4, cy - 18], fill=(176, 128, 32))
    for dx in (-22, 22):
        d.line([(cx + dx, cy - 16), (cx + dx - 10, cy + 2)], fill=(122, 84, 30), width=2)
        d.line([(cx + dx, cy - 16), (cx + dx + 10, cy + 2)], fill=(122, 84, 30), width=2)
        d.pieslice([cx + dx - 11, cy - 2, cx + dx + 11, cy + 14], 0, 180,
                   fill=(176, 128, 32))
    d.line([(cx - 16, cy + 22), (cx + 16, cy + 22)], fill=(122, 84, 30), width=4)


def icon_ballot(d, x0, y0, s):
    d.rounded_rectangle([x0, y0, x0 + s, y0 + s], radius=8, fill=(216, 226, 240))
    cx, cy = x0 + s // 2, y0 + s // 2
    d.rectangle([cx - 20, cy - 2, cx + 20, cy + 22], fill=(31, 92, 168))
    d.rectangle([cx - 20, cy - 2, cx + 20, cy + 2], fill=(16, 38, 63))
    d.line([(cx - 12, cy - 2), (cx + 12, cy - 2)], fill=(247, 243, 234), width=3)
    d.polygon([(cx - 16, cy - 22), (cx - 2, cy - 26), (cx + 10, cy - 12),
               (cx + 4, cy - 28), (cx + 18, cy - 30), (cx + 8, cy - 6)],
              fill=(255, 255, 255))
    d.line([(cx - 8, cy - 16), (cx - 2, cy - 8), (cx + 12, cy - 24)],
           fill=(34, 122, 62), width=4)


def icon_chart(d, x0, y0, s):
    d.rounded_rectangle([x0, y0, x0 + s, y0 + s], radius=8, fill=(220, 238, 224))
    cx, cy = x0 + s // 2, y0 + s // 2
    bars = [(-24, 14), (-12, 22), (0, 30), (12, 38)]
    for dx, h in bars:
        d.rectangle([cx + dx - 5, cy + 20 - h, cx + dx + 5, cy + 20],
                    fill=(34, 122, 62))
    d.line([(cx - 26, cy + 8), (cx - 12, cy - 2), (cx, cy - 10), (cx + 12, cy - 20),
            (cx + 24, cy - 26)], fill=(18, 90, 44), width=4)
    d.polygon([(cx + 24, cy - 26), (cx + 12, cy - 26), (cx + 24, cy - 14)],
              fill=(18, 90, 44))


def card(d, x0, y0, x1, y1, kicker, kcolor, headline, sub, icon, hsize=27,
         ssize=20, pad=18):
    d.rounded_rectangle([x0, y0, x1, y1], radius=6, fill=CARD,
                        outline=CARD_LINE, width=2)
    ix, iy, isz = x0 + pad, y0 + 14, 52
    icon(d, ix, iy, isz)
    kf = font(BOLD, 17)
    d.text((ix + isz + 12, iy + isz // 2), kicker, font=kf, fill=kcolor,
           anchor="lm")
    tx = x0 + pad
    tw = x1 - x0 - 2 * pad
    hf = font(BOLD, hsize)
    y = iy + isz + 10
    for line in wrap(d, headline, hf, tw):
        d.text((tx, y), line, font=hf, fill=INK)
        y += hsize + 6
    y += 4
    sf = font(REG, ssize)
    for line in wrap(d, sub, sf, tw):
        d.text((tx, y), line, font=sf, fill=(58, 62, 70))
        y += ssize + 5


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ---
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.rectangle([0, 118, W, 124], fill=GOLD)
    d.text((W // 2, 52), "27 NOVEMBER 2026", font=font(BOLD, 62),
           fill=(255, 255, 255), anchor="mm")
    d.text((W // 2, 96), "F R I D A Y   ·   T H E   W O R L D   I N   O N E   I M A G E",
           font=font(BOLD, 18), fill=GOLD, anchor="mm")

    # --- hero: EU summit ---
    hx0, hy0, hx1, hy1 = 16, 140, W - 16, 452
    d.rounded_rectangle([hx0, hy0, hx1, hy1], radius=6, fill=CARD,
                        outline=CARD_LINE, width=2)
    px0, py0, px1, py1 = hx0 + 2, hy0 + 2, hx0 + 330, hy1 - 2
    draw_eu_panel(d, px0, py0, px1, py1)
    tx = px1 + 26
    tw = hx1 - 20 - tx
    d.text((tx, hy0 + 30), "EUROPE · BRUSSELS", font=font(BOLD, 20), fill=RED)
    hf = font(BOLD, 44)
    y = hy0 + 62
    for line in wrap(d, "EU SUMMIT ENDS WITH NO BUDGET DEAL", hf, tw):
        d.text((tx, y), line, font=hf, fill=INK)
        y += 52
    y += 10
    sf = font(REG, 23)
    sub = ("Leaders leave Brussels with no agreement on the 2028–2034 "
           "budget. 24 states back a €45bn loan for Ukraine — but no "
           "final decision until December.")
    for line in wrap(d, sub, sf, tw):
        d.text((tx, y), line, font=sf, fill=(58, 62, 70))
        y += 30

    # --- middle row: three compact stories ---
    my0, my1 = 468, 724
    mw = 322
    gap = (W - 32 - 3 * mw) // 2
    x = 16
    card(d, x, my0, x + mw, my1, "MIDDLE EAST · CONFLICT", RED,
         "DRONES AIMED AT RIYADH SHOT DOWN",
         "Two drones downed on Friday, a day after a refinery strike "
         "killed one worker.", icon_drone)
    x += mw + gap
    card(d, x, my0, x + mw, my1, "AMERICAS · WEATHER", BLUE,
         "THANKSGIVING STORM BLACKS OUT EAST COAST",
         "Nearly 1 million lose power; 500,000 still dark on Friday "
         "as floods hit the coast.", icon_storm)
    x += mw + gap
    card(d, x, my0, x + mw, my1, "AFRICA · JUSTICE", GOLD_DARK,
         "CULT LEADER GUILTY OF 123 DEATHS",
         "Paul Mackenzie convicted in Mombasa over followers told to "
         "fast to death in Shakahola.", icon_scales)

    # --- bottom row: two wider stories ---
    by0, by1 = 740, 962
    bw = 493
    bgap = W - 32 - 2 * bw
    x = 16
    card(d, x, by0, x + bw, by1, "PACIFIC · POLITICS", PURPLE,
         "NEW ZEALAND VOTE ENDS IN DEADLOCK",
         "Luxon's coalition takes 65 of 130 seats, one short of a "
         "majority; newcomer Opportunity party holds the balance.",
         icon_ballot, hsize=28)
    x += bw + bgap
    card(d, x, by0, x + bw, by1, "MARKETS · ECONOMY", GREEN,
         "STOCKS RALLY WORLDWIDE ON BLACK FRIDAY",
         "S&P 500 up 1.6% to 7,297; Shanghai jumps 3.7% and Seoul "
         "4.3% as chip shares rebound.", icon_chart, hsize=28)

    # --- footer ---
    d.text((W // 2, 990),
           "Every story above happened or was first reported on 27 November 2026.",
           font=font(REG, 19), fill=MUTED, anchor="mm")

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
