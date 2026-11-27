#!/usr/bin/env python3
"""Draw the front page of THE WORLD TODAY for Friday 27 November 2026.

Generates entry.png (1024x1024) with Pillow. All facts were verified against
Reuters / AP / BBC / Euronews / CNN reporting of 25-27 Nov 2026.
Deterministic: no timestamps, no randomness, fixed font sizes.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (18, 18, 18)
RED = (178, 34, 34)
GREY = (90, 88, 80)
SKY_TOP = (38, 52, 84)
SKY_BOT = (214, 148, 92)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, x, y, max_w, lines, fnt, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.25)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 44  # margin

    # ---- Masthead ----
    d.line([(M, 24), (W - M, 24)], fill=INK, width=3)
    title = "THE WORLD TODAY"
    tf = SERIF_B(72)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 32), title, font=tf, fill=INK)
    d.line([(M, 118), (W - M, 118)], fill=INK, width=6)
    d.line([(M, 126), (W - M, 126)], fill=INK, width=2)

    # ---- Dateline bar ----
    d.text((M, 138), "WORLD NEWS", font=SANS_B(20), fill=INK)
    date = "FRIDAY, 27 NOVEMBER 2026"
    df = SANS_B(28)
    dw = d.textlength(date, font=df)
    d.text(((W - dw) / 2, 134), date, font=df, fill=RED)
    d.text((W - M - d.textlength("FREE", font=SANS_B(20)), 138), "FREE",
           font=SANS_B(20), fill=INK)
    d.line([(M, 172), (W - M, 172)], fill=INK, width=2)

    # ---- Lead illustration: dusk over Kuwait, drones, diverted plane ----
    ix0, iy0, ix1, iy1 = M, 184, W - M, 378
    for yy in range(iy0, iy1):
        t = (yy - iy0) / (iy1 - iy0)
        r = int(SKY_TOP[0] + (SKY_BOT[0] - SKY_TOP[0]) * t)
        g = int(SKY_TOP[1] + (SKY_BOT[1] - SKY_TOP[1]) * t)
        b = int(SKY_TOP[2] + (SKY_BOT[2] - SKY_TOP[2]) * t)
        d.line([(ix0, yy), (ix1, yy)], fill=(r, g, b))
    # low sun
    d.ellipse([ix0 + 660, iy0 + 96, ix0 + 736, iy0 + 172], fill=(255, 214, 130))
    # skyline silhouette
    base = iy1 - 6
    d.rectangle([ix0, base - 92, ix0 + 70, base], fill=(24, 26, 40))
    d.rectangle([ix0 + 90, base - 68, ix0 + 150, base], fill=(24, 26, 40))
    # Kuwait Towers: shaft + sphere
    for cx, hgt, rad in ((ix0 + 235, 118, 22), (ix0 + 300, 138, 26),
                         (ix0 + 365, 118, 22)):
        d.rectangle([cx - 6, base - hgt, cx + 6, base], fill=(24, 26, 40))
        d.ellipse([cx - rad, base - hgt - rad, cx + rad, base - hgt + rad],
                  fill=(24, 26, 40))
        d.rectangle([cx - 2, base - hgt - rad - 20, cx + 2, base - hgt - rad],
                    fill=(24, 26, 40))
    d.rectangle([ix0 + 420, base - 76, ix0 + 500, base], fill=(24, 26, 40))
    d.rectangle([ix0 + 520, base - 56, ix0 + 600, base], fill=(24, 26, 40))
    d.rectangle([ix0 + 620, base - 86, ix0 + 700, base], fill=(24, 26, 40))
    d.rectangle([ix0 + 720, base - 64, ix0 + 800, base], fill=(24, 26, 40))
    d.rectangle([ix0 + 820, base - 80, ix1, base], fill=(24, 26, 40))
    # smoke plume over the vital site
    for sx, sy, sr in ((ix0 + 470, 268, 20), (ix0 + 492, 246, 26),
                       (ix0 + 514, 222, 32), (ix0 + 538, 202, 22)):
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(110, 108, 102))
    # drones (small dark quadcopters with red lights)
    for dx, dy in ((ix0 + 120, 214), (ix0 + 210, 200), (ix0 + 330, 222),
                   (ix0 + 620, 206), (ix0 + 760, 220)):
        d.line([(dx - 11, dy - 5), (dx + 11, dy - 5)], fill=(10, 10, 12), width=3)
        d.line([(dx - 11, dy + 5), (dx + 11, dy + 5)], fill=(10, 10, 12), width=3)
        d.ellipse([dx - 4, dy - 4, dx + 4, dy + 4], fill=(10, 10, 12))
        d.ellipse([dx - 2, dy - 2, dx + 2, dy + 2], fill=(255, 60, 60))
    # diverted plane: fuselage + wings, dashed red path trailing away
    px, py = ix0 + 700, 262
    d.line([(px - 30, py), (px + 34, py)], fill=(250, 250, 250), width=5)
    d.line([(px - 2, py - 16), (px + 8, py)], fill=(250, 250, 250), width=5)
    d.line([(px - 2, py + 16), (px + 8, py)], fill=(250, 250, 250), width=5)
    d.line([(px - 30, py - 8), (px - 22, py + 8)], fill=(250, 250, 250), width=4)
    for i in range(13):
        x0 = px - 48 - i * 26
        d.line([(x0, py + 22 + i * 2), (x0 - 14, py + 24 + i * 2)],
               fill=(255, 80, 80), width=3)
    d.text((ix0 + 8, iy1 - 28), "KUWAIT CITY  •  DRONES INTERCEPTED OVER THE GULF",
           font=SANS_B(16), fill=(255, 255, 255))
    d.rectangle([ix0, iy0, ix1, iy1], outline=INK, width=2)

    # ---- Lead headline ----
    y = 392
    y = draw_text_block(d, M, y, W - 2 * M,
                        ["KUWAIT INTERCEPTS", "IRANIAN DRONE ATTACK"],
                        SERIF_B(40), leading=46)
    y += 4
    y = draw_text_block(
        d, M, y, W - 2 * M,
        wrap(d, "Two Italian technicians killed and four people hurt as air "
                "defences down drones over a vital site; Gulf flights diverted. "
                "Iran denies any role.", SANS(21), W - 2 * M),
        SANS(21), leading=26)
    d.line([(M, y + 8), (W - M, y + 8)], fill=INK, width=2)

    # ---- Briefs: 2 columns x 3 rows ----
    briefs = [
        ("UKRAINE", "U.S. clears $622m F-16 support for Ukraine",
         "Four European allies fund it; no U.S. money involved."),
        ("SPACE", "FCC clears SpaceX to launch 1m satellites",
         "Starmind would put AI data centres in orbit."),
        ("NORTH KOREA", "Kim tours nuclear sites, vows more tactical arms",
         "Pyongyang will expand warhead production, KCNA says."),
        ("EGYPT", "Driver held after Cairo tanker fire kills 31",
         "A fuel tanker overturned on the Ring Road; 27 vehicles burned."),
        ("ISRAEL", "Judges urge dropping Netanyahu bribery charge",
         "The PM says his trial has \u201cfallen apart\u201d."),
        ("SPORT", "Sinner out of Australian Open 2027",
         "Knee surgery rules out the world No. 2; he targets 2028."),
    ]
    col_w = (W - 2 * M - 28) // 2
    row_y = y + 22
    row_h = 120
    for i, (kick, head, deck) in enumerate(briefs):
        cx = M + (i % 2) * (col_w + 28)
        cy = row_y + (i // 2) * row_h
        d.text((cx, cy), kick, font=SANS_B(18), fill=RED)
        hy = cy + 22
        hl = wrap(d, head, SANS_B(25), col_w)
        hy = draw_text_block(d, cx, hy, col_w, hl, SANS_B(25), leading=28)
        draw_text_block(d, cx, hy + 2, col_w,
                        wrap(d, deck, SANS(18), col_w), SANS(18), leading=21)
        if i % 2 == 0:
            d.line([(cx + col_w + 14, cy), (cx + col_w + 14, cy + row_h - 14)],
                   fill=(200, 196, 184), width=1)
        if i // 2 < 2:
            d.line([(cx, cy + row_h - 6), (cx + col_w, cy + row_h - 6)],
                   fill=(200, 196, 184), width=1)

    # ---- Footer strip: two short items + source line ----
    fy = row_y + 3 * row_h + 6
    d.line([(M, fy), (W - M, fy)], fill=INK, width=2)
    fy += 9
    d.text((M, fy), "HONG KONG", font=SANS_B(18), fill=RED)
    d.text((M + 132, fy), "A year on, flowers for the 168 victims of the Wang Fuk Court fire.",
           font=SANS(18), fill=INK)
    fy += 26
    d.text((M, fy), "GAZA", font=SANS_B(18), fill=RED)
    d.text((M + 116, fy), "Drone strikes kill six in Gaza City despite the ceasefire.",
           font=SANS(18), fill=INK)
    fy += 30
    d.line([(M, fy), (W - M, fy)], fill=INK, width=2)
    foot = "THE WORLD TODAY  •  FRIDAY 27 NOVEMBER 2026  •  SOURCES: REUTERS, AP, BBC, EURONEWS, CNN"
    d.text((M, fy + 7), foot, font=SANS(15), fill=GREY)

    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.png")
    img.save(path, "PNG", optimize=True)
    print("wrote", path, os.path.getsize(path), "bytes")


if __name__ == "__main__":
    main()
