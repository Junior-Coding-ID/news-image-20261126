#!/usr/bin/env python3
"""Render the 26 Nov 2026 world-news front page (1024x1024) with PIL only.
Deterministic: no randomness, no timestamps, no external assets."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (244, 240, 230)
INK = (20, 38, 53)
RED = (175, 59, 50)
TEAL = (35, 92, 97)
GOLD = (228, 197, 125)
PANEL = (251, 248, 241)
MUTED = (90, 100, 108)
WHITE = (255, 255, 255)
DARKPANEL = (24, 46, 64)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    """Greedy word wrap returning list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, lines, x, y, f, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += leading
    return y


def kicker(d, x, y, text, color=RED, size=14):
    f = font(SANS_B, size)
    d.text((x, y), text, font=f, fill=color)
    return y + size + 6


def source_line(d, x, y, text, size=11):
    d.text((x, y), text, font=font(SANS, size), fill=MUTED)
    return y + size + 4


def panel(d, x, y, w, h, fill=PANEL, outline=INK, width=2):
    d.rectangle([x, y, x + w, y + h], fill=fill, outline=outline, width=width)


def draw_drc_map(d, x0, y0, w, h):
    """Schematic DR Congo outline with 8 affected provinces in red."""
    # Rough DRC silhouette, normalised to the box.
    pts = [(0.30, 0.06), (0.55, 0.02), (0.78, 0.08), (0.92, 0.22),
           (0.97, 0.45), (0.88, 0.62), (0.93, 0.80), (0.72, 0.92),
           (0.52, 0.98), (0.34, 0.88), (0.18, 0.94), (0.06, 0.78),
           (0.10, 0.58), (0.03, 0.38), (0.12, 0.18)]
    poly = [(x0 + px * w, y0 + py * h) for px, py in pts]
    d.polygon(poly, fill=(226, 216, 196), outline=INK, width=3)
    # 8 affected provinces as red blobs (schematic positions).
    provs = [(0.38, 0.28), (0.58, 0.22), (0.72, 0.34), (0.45, 0.48),
             (0.62, 0.52), (0.80, 0.60), (0.42, 0.68), (0.60, 0.76)]
    for px, py in provs:
        cx, cy = x0 + px * w, y0 + py * h
        r = 13
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=WHITE, width=2)
    d.text((x0 + 8, y0 + h - 22), "DR CONGO", font=font(SANS_B, 13), fill=INK)
    d.text((x0 + 8, y0 + h - 6), "8 of 26 provinces affected",
           font=font(SANS, 11), fill=MUTED)


def draw_hazmat(d, x0, y0, s=1.0):
    """Simple hazmat worker figure, drawn from shapes."""
    # body suit
    d.rounded_rectangle([x0, y0 + 52, x0 + 66, y0 + 150], radius=18,
                        fill=WHITE, outline=INK, width=3)
    # legs
    d.rectangle([x0 + 12, y0 + 148, x0 + 28, y0 + 196], fill=WHITE, outline=INK, width=3)
    d.rectangle([x0 + 38, y0 + 148, x0 + 54, y0 + 196], fill=WHITE, outline=INK, width=3)
    # boots
    d.rectangle([x0 + 8, y0 + 192, x0 + 30, y0 + 202], fill=RED, outline=INK, width=2)
    d.rectangle([x0 + 36, y0 + 192, x0 + 58, y0 + 202], fill=RED, outline=INK, width=2)
    # arm holding sprayer
    d.rectangle([x0 + 58, y0 + 66, x0 + 88, y0 + 80], fill=WHITE, outline=INK, width=3)
    d.rectangle([x0 + 86, y0 + 58, x0 + 96, y0 + 92], fill=TEAL, outline=INK, width=2)
    # helmet + visor
    d.ellipse([x0 + 8, y0, x0 + 58, y0 + 50], fill=WHITE, outline=INK, width=3)
    d.ellipse([x0 + 22, y0 + 12, x0 + 52, y0 + 38], fill=(170, 205, 210), outline=INK, width=2)
    # chest badge
    d.ellipse([x0 + 26, y0 + 78, x0 + 40, y0 + 92], fill=RED, outline=INK, width=2)
    d.text((x0 + 4, y0 + 208), "FIELD TEAM", font=font(SANS_B, 11), fill=INK)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------------
    mx, my, mw = 32, 32, 960
    d.rectangle([mx, my, mx + mw, my + 4], fill=INK)
    title = "THE GLOBAL BRIEF"
    tf = font(SERIF_B, 42)
    tw = d.textlength(title, font=tf)
    d.text((mx + (mw - tw) / 2, my + 4), title, font=tf, fill=INK)
    sub = "WORLD NEWS SUMMARY"
    sf = font(SANS_B, 13)
    d.text((mx, my + 54), sub, font=sf, fill=RED)
    date = "THURSDAY, 26 NOVEMBER 2026"
    dw = d.textlength(date, font=sf)
    d.text((mx + mw - dw, my + 54), date, font=sf, fill=INK)
    d.rectangle([mx, my + 72, mx + mw, my + 74], fill=INK)

    # ---- Hero -----------------------------------------------------------
    hx, hy, hw, hh = 32, 120, 960, 316
    panel(d, hx, hy, hw, hh, fill=PANEL)
    d.rectangle([hx, hy, hx + hw, hy + 6], fill=RED)
    # left: map + hazmat
    map_x, map_y, map_w, map_h = hx + 16, hy + 18, 330, 282
    draw_drc_map(d, map_x, map_y, map_w, map_h)
    draw_hazmat(d, hx + 372, hy + 66)
    d.line([hx + 540, hy + 14, hx + 540, hy + hh - 14], fill=(200, 190, 170), width=2)
    # right: headline + stats
    rx = hx + 556
    rw = hw - 556 - 18
    y = hy + 16
    y = kicker(d, rx, y, "EBOLA  •  DEMOCRATIC REPUBLIC OF CONGO", RED, 14)
    hl = wrap(d, "CONGO EBOLA OUTBREAK PASSES 12,000 CASES",
              font(SERIF_B, 34), rw)
    y = draw_lines(d, hl, rx, y, font(SERIF_B, 34), INK, 38)
    y += 4
    # stat boxes
    sw, sh = (rw - 12) // 2, 76
    for i, (num, lab, col) in enumerate([
            ("12,021", "CASES", RED), ("5,904", "DEAD", INK)]):
        bx = rx + i * (sw + 12)
        d.rectangle([bx, y, bx + sw, y + sh], fill=WHITE, outline=col, width=2)
        nf = font(SANS_B, 30)
        nw = d.textlength(num, font=nf)
        d.text((bx + (sw - nw) / 2, y + 8), num, font=nf, fill=col)
        lf = font(SANS_B, 13)
        lw = d.textlength(lab, font=lf)
        d.text((bx + (sw - lw) / 2, y + 46), lab, font=lf, fill=MUTED)
    y += sh + 8
    tag = "BUNDIBUGYO STRAIN  •  2ND LARGEST IN HISTORY"
    tg = font(SANS_B, 13)
    twd = d.textlength(tag, font=tg)
    d.rectangle([rx, y, rx + twd + 16, y + 24], fill=GOLD)
    d.text((rx + 8, y + 4), tag, font=tg, fill=INK)
    y += 32
    source_line(d, rx, y, "Reuters  •  WHO DON 630  •  26 Nov 2026")

    # ---- Co-leads -------------------------------------------------------
    def colead(x, y, w, h, kick, head, body, src, accent):
        panel(d, x, y, w, h, fill=PANEL)
        d.rectangle([x, y, x + w, y + 6], fill=accent)
        yy = y + 18
        yy = kicker(d, x + 16, yy, kick, accent, 13)
        hf = font(SERIF_B, 25)
        lines = wrap(d, head, hf, w - 32)
        yy = draw_lines(d, lines, x + 16, yy, hf, INK, 30)
        yy += 6
        bf = font(SANS, 15)
        blines = wrap(d, body, bf, w - 32)
        yy = draw_lines(d, blines, x + 16, yy, bf, (50, 60, 70), 21)
        source_line(d, x + 16, y + h - 26, src)

    cy, ch, cw = 450, 242, 473
    colead(32, cy, cw, ch, "GULF  •  OIL",
           "GULF ESCALATION PUSHES BRENT ABOVE $95",
           "Saudi air defences intercept two Houthi missiles aimed at "
           "Riyadh, and mines are reported in the Strait of Hormuz as "
           "Brent crude tops $95 a barrel.",
           "Reuters  •  Al Jazeera  •  26 Nov 2026", TEAL)
    colead(519, cy, cw, ch, "TRADE  •  HANOI",
           "CPTPP, ASEAN & EU RALLY IN HANOI AFTER TRUMP TARIFF SALVO",
           "Trade ministers gather in Hanoi as Washington targets 14 "
           "partners; China and Brazil condemn the salvo on Thursday morning.",
           "Reuters  •  AP  •  The Guardian  •  26 Nov 2026", RED)

    # ---- Support row ----------------------------------------------------
    def support(x, y, w, h, kick, head, body, src, accent):
        panel(d, x, y, w, h, fill=PANEL)
        d.rectangle([x, y, x + w, y + 6], fill=accent)
        yy = y + 16
        yy = kicker(d, x + 14, yy, kick, accent, 12)
        hf = font(SERIF_B, 20)
        lines = wrap(d, head, hf, w - 28)
        yy = draw_lines(d, lines, x + 14, yy, hf, INK, 24)
        yy += 5
        bf = font(SANS, 13)
        blines = wrap(d, body, bf, w - 28)
        yy = draw_lines(d, blines, x + 14, yy, bf, (50, 60, 70), 18)
        source_line(d, x + 14, y + h - 24, src)

    sy, sh2 = 706, 224
    support(32, sy, 310, sh2, "UKRAINE",
            "OVERNIGHT RUSSIAN STRIKES HIT KHARKIV, KYIV & ZAPORIZHZHIA",
            "Kharkiv: 2 killed, 3 injured. Kyiv: 7 injured. "
            "Zaporizhzhia: 812 attacks on 46 settlements, 18 injured, "
            "including 3 children. Total: 2 dead, 28 injured.",
            "DSNS via UNN  •  Reuters", TEAL)
    support(356, sy, 310, sh2, "EUROPE  •  BRUSSELS",
            "EU LEADERS CONVENE SPECIAL SUMMIT ON BUDGET, UKRAINE & ECB",
            "All 27 leaders meet in Brussels from Thursday afternoon to "
            "settle the budget, Ukraine aid and the ECB succession.",
            "Consilium  •  Reuters", RED)
    support(680, sy, 312, sh2, "HONG KONG  •  1 YEAR ON",
            "HONG KONG MARKS 1 YEAR SINCE DEADLY WANG FUK COURT FIRE",
            "A year on from the blaze that claimed 168 lives, the city "
            "remembers the victims of the Wang Fuk Court fire.",
            "AP  •  26 Nov 2026", TEAL)
    # badge on Hong Kong panel
    badge = "168 LIVES  •  1 YEAR ON"
    bgf = font(SANS_B, 12)
    bw = d.textlength(badge, font=bgf)
    bx = 680 + 312 - bw - 26
    by = sy + sh2 - 52
    d.rectangle([bx, by, bx + bw + 14, by + 22], fill=GOLD)
    d.text((bx + 7, by + 4), badge, font=bgf, fill=INK)

    # ---- Footer ticker --------------------------------------------------
    tx, ty, tw2, th = 32, 944, 960, 48
    d.rectangle([tx, ty, tx + tw2, ty + th], fill=INK)
    tick = ("ALSO TODAY:   N. Korea tactical nukes    •    Bank of Korea "
            "hikes to 3.25%    •    Davis Cup QFs")
    tf2 = font(SANS_B, 17)
    twd2 = d.textlength(tick, font=tf2)
    d.text((tx + (tw2 - twd2) / 2, ty + 14), tick, font=tf2, fill=GOLD)

    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
