#!/usr/bin/env python3
"""Build entry.png for 'Today's News in One Image' v2 (fresh build).

Renders a 1024x1024 newspaper front page with Pillow from the verified
stories of Sunday 6 December 2026 (see RESEARCH.md). The lead visual is
an AI-generated editorial illustration (assets/hero-fort-hood-dawn.png);
the four secondary illustrations are flat vector-style scenes drawn here
with Pillow so every card shares one visual language.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024

PAPER = (246, 241, 229)
INK = (20, 20, 20)
RED = (166, 25, 46)
NAVY = (31, 58, 95)
GOLD = (201, 162, 39)
CREAM = (246, 241, 229)
GREY = (90, 86, 78)
CARD_BG = (255, 253, 247)

F = "/usr/share/fonts/truetype/liberation/"
def font(name, size):
    return ImageFont.truetype(os.path.join(F, name), size)

SERIF_B = lambda s: font("LiberationSerif-Bold.ttf", s)
SERIF = lambda s: font("LiberationSerif-Regular.ttf", s)
SERIF_I = lambda s: font("LiberationSerif-Italic.ttf", s)
SANS_B = lambda s: font("LiberationSans-Bold.ttf", s)
SANS = lambda s: font("LiberationSans-Regular.ttf", s)


def wrap(draw, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, maxw, leading, fill=INK):
    for line in wrap(draw, text, fnt, maxw):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ---------- secondary illustrations (flat, one shared style) ----------
def illu_f16(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(28, 52, 86))
    d.ellipse([x + w - 82, y + 10, x + w - 34, y + 58], fill=(240, 205, 110))  # sun
    d.polygon([(x + 60, y + 37), (x + 315, y + 33), (x + 345, y + 37), (x + 315, y + 41),
               (x + 60, y + 41)], fill=(12, 20, 34))  # fuselage
    d.polygon([(x + 200, y + 35), (x + 228, y + 16), (x + 242, y + 35)], fill=(12, 20, 34))  # wing
    d.polygon([(x + 82, y + 37), (x + 100, y + 18), (x + 114, y + 37)], fill=(12, 20, 34))  # tail fin
    d.ellipse([x + 292, y + 33, x + 312, y + 39], fill=(150, 190, 220))  # canopy
    d.polygon([(x + 350, y + h - 12), (x + 400, y + h - 12), (x + 408, y + h - 3),
               (x + 342, y + h - 3)], fill=(240, 241, 235))  # rescue boat
    d.rectangle([x + 368, y + h - 22, x + 380, y + h - 12], fill=(240, 241, 235))


def illu_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 178, 120))
    d.ellipse([x + w - 90, y + 8, x + w - 30, y + 68], fill=(240, 200, 110))  # sun
    d.polygon([(x, y + h), (x, y + 52), (x + 160, y + 34), (x + 300, y + 56),
               (x + w, y + 44), (x + w, y + h)], fill=(176, 128, 74))  # dunes
    d.polygon([(x, y + h), (x, y + 66), (x + w, y + 60), (x + w, y + h)], fill=(146, 100, 56))
    # headframe: A-frame derrick
    bx = x + 230
    d.line([(bx, y + h), (bx + 42, y + 8)], fill=(60, 42, 26), width=5)
    d.line([(bx + 84, y + h), (bx + 42, y + 8)], fill=(60, 42, 26), width=5)
    d.line([(bx + 14, y + h - 20), (bx + 70, y + h - 20)], fill=(60, 42, 26), width=3)
    d.line([(bx + 26, y + h - 38), (bx + 58, y + h - 38)], fill=(60, 42, 26), width=3)
    d.ellipse([bx + 34, y + 2, bx + 50, y + 18], fill=(60, 42, 26))  # pulley wheel


def illu_tunnel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(22, 22, 28))
    # tunnel mouth: dark arch opening with fire glow at its base
    cx = x + w // 2
    d.polygon([(cx - 95, y + h), (cx - 95, y + 20), (cx - 55, y + 4), (cx + 55, y + 4),
               (cx + 95, y + 20), (cx + 95, y + h)], fill=(52, 52, 64))
    d.polygon([(cx - 18, y + h), (cx + 18, y + h),
               (cx + 38, y + h - 20), (cx - 38, y + h - 20)],
              fill=(80, 80, 92))  # road
    d.ellipse([cx - 40, y + h - 26, cx + 40, y + h - 4], fill=(232, 110, 30))
    d.ellipse([cx - 22, y + h - 20, cx + 22, y + h - 4], fill=(250, 180, 60))
    d.ellipse([cx - 9, y + h - 14, cx + 9, y + h - 4], fill=(255, 230, 140))
    for sx, sy, r in [(x + 70, y + 14, 11), (x + 105, y + 8, 8), (x + w - 70, y + 12, 10),
                      (x + w - 105, y + 8, 7)]:
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(120, 120, 128))  # smoke


def illu_gambia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 226, 198))
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(196, 164, 110))  # table
    drums = [(x + 70, (198, 60, 50)), (x + 210, (40, 110, 70)), (x + 350, (40, 80, 160))]
    for dx, col in drums:
        d.rectangle([dx, y + 26, dx + 76, y + h - 18], fill=col)
        d.ellipse([dx - 4, y + 18, dx + 80, y + 34], fill=(250, 248, 240))
        d.ellipse([dx - 4, y + 18, dx + 80, y + 34], outline=(60, 50, 40), width=2)
    for mx, my in [(x + 34, y + h - 24), (x + 168, y + h - 24), (x + 306, y + h - 24),
                   (x + 440, y + h - 24)]:
        d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=(250, 250, 248),
                  outline=(120, 110, 100), width=1)


# ---------- page ----------
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 118], fill=(17, 17, 17))
    d.text((24, 14), "THE SUNDAY PAGE", font=SERIF_B(60), fill=CREAM)
    d.text((24, 88), "THE WORLD IN ONE PAGE", font=SERIF_I(20), fill=GOLD)
    date = "SUNDAY 6 DECEMBER 2026"
    d.text((W - 24 - d.textlength(date, font=SANS_B(22)), 18), date, font=SANS_B(22), fill=GOLD)
    d.text((W - 24 - d.textlength("SIX STORIES  •  SIX SOURCES  •  ONE DAY", font=SANS_B(15)), 88),
           "SIX STORIES  •  SIX SOURCES  •  ONE DAY", font=SANS_B(15), fill=CREAM)

    # dateline strip
    d.text((24, 128), "SIX STORIES  •  SIX SOURCES  •  ONE DAY", font=SANS_B(19), fill=INK)
    r = "COMPILED FROM TODAY'S REPORTING"
    d.text((W - 24 - d.textlength(r, font=SANS_B(15)), 131), r, font=SANS_B(15), fill=GREY)
    d.rectangle([0, 152, W, 156], fill=RED)

    # ---- lead card ----
    lx, ly, lw, lh = 24, 164, 976, 356
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=CARD_BG, outline=INK, width=2)
    d.rectangle([lx, ly, lx + 168, ly + 30], fill=RED)
    d.text((lx + 12, ly + 5), "LEAD STORY", font=SANS_B(19), fill=(255, 255, 255))
    d.text((lx + 182, ly + 5), "UNITED STATES", font=SANS_B(19), fill=RED)
    tx = lx + 16
    ty = ly + 40
    for line in ["FORT HOOD GUNMAN", "EXECUTED BY", "FIRING SQUAD"]:
        d.text((tx, ty), line, font=SERIF_B(44), fill=INK)
        ty += 52
    ty += 4
    ty = para(d, tx, ty, "Nidal Hasan, 56, put to death in Texas \u2014 the first "
               "U.S. military execution in 65 years.", SERIF_I(21), 470, 25)
    ty += 4
    ty = para(d, tx, ty, "Hasan, the former Army major who killed 13 people in the "
               "2009 shooting, was pronounced dead at 1:17 p.m. after the Supreme "
               "Court rejected his final appeal.",
               SERIF(18), 470, 22)
    d.text((tx, ly + lh - 26), "SOURCE: CNN / NBC NEWS \u2014 6 DECEMBER 2026",
           font=SANS_B(15), fill=RED)
    # hero image right
    hero = Image.open(os.path.join(HERE, "assets", "hero-fort-hood-dawn.png")).convert("RGB")
    iw, ih = 460, 268
    ratio = iw / ih
    cw = int(hero.height * ratio)
    cx0 = (hero.width - cw) // 2
    hero = hero.crop((cx0, 0, cx0 + cw, hero.height)).resize((iw, ih), Image.LANCZOS)
    ix, iy = lx + lw - iw - 16, ly + 40
    img.paste(hero, (ix, iy))
    d.rectangle([ix, iy, ix + iw, iy + ih], outline=INK, width=2)
    d.text((ix, iy + ih + 6), "Fort Hood, Texas, at dawn. The flag flies at half-staff.",
           font=SERIF_I(15), fill=GREY)

    # ---- secondary cards ----
    cards = [
        ("F-16 DOWN NEAR STRAIT OF HORMUZ", "UNITED STATES",
         "A U.S. Air Force F-16 went down off Oman on Friday; the pilot ejected "
         "and was rescued by an uncrewed Navy boat.",
         "SOURCE: AP / REUTERS \u2014 6 DECEMBER 2026", illu_f16),
        ("GUNMEN STORM GOLD MINE; EIGHT KILLED", "PAKISTAN",
         "Militants seized hostages at Barrick's Reko Diq camp in Balochistan. "
         "Eight workers died before troops killed the attackers.",
         "SOURCE: CNN / AP \u2014 6 DECEMBER 2026", illu_mine),
        ("TUNNEL TRUCK FIRE KILLS 26", "CHINA",
         "A lorry tyre caught fire in the Jikeng Tunnel in Fujian, trapping a bus "
         "in thick smoke. Ten people are in hospital.",
         "SOURCE: XINHUA / CCTV \u2014 6 DECEMBER 2026", illu_tunnel),
        ("GAMBIA VOTES WITH MARBLES", "THE GAMBIA",
         "Gambians chose their president by dropping glass marbles into drums. "
         "Early counts put Barrow ahead; results due today.",
         "SOURCE: AP / REUTERS \u2014 6 DECEMBER 2026", illu_gambia),
    ]
    cw_, ch_, gap = 481, 192, 14
    for i, (head, kick, body, src, illu) in enumerate(cards):
        cx = 24 + (i % 2) * (cw_ + gap)
        cy = 532 + (i // 2) * (ch_ + gap)
        d.rectangle([cx, cy, cx + cw_, cy + ch_], fill=CARD_BG, outline=INK, width=2)
        d.rectangle([cx, cy, cx + cw_, cy + 58], fill=(255, 255, 255))
        illu(d, cx + 2, cy + 2, cw_ - 4, 54)
        d.rectangle([cx, cy, cx + cw_, cy + 58], outline=INK, width=1)
        d.rectangle([cx, cy + 58, cx + cw_, cy + 80], fill=NAVY)
        d.text((cx + 10, cy + 62), kick, font=SANS_B(15), fill=(255, 255, 255))
        hy = cy + 84
        for line in wrap(d, head, SERIF_B(25), cw_ - 20):
            d.text((cx + 10, hy), line, font=SERIF_B(25), fill=INK)
            hy += 27
        hy = para(d, cx + 10, hy + 2, body, SERIF(15), cw_ - 20, 17)
        d.text((cx + 10, cy + ch_ - 16), src, font=SANS_B(12), fill=RED)

    # ---- also today ----
    fy = 940
    d.rectangle([24, fy, 1000, 1012], fill=(232, 224, 205), outline=INK, width=1)
    d.text((36, fy + 8), "ALSO TODAY", font=SANS_B(16), fill=RED)
    briefs = [
        (170, "U.S. JOBS", "Payrolls fell 6,000 in November, far below the 90,000 forecast. \u2014 AP"),
        (450, "NVIDIA", "Delays its quarterly filing over internal control lapses. \u2014 CNBC"),
        (730, "UNESCO", "India's mehndi joins the heritage list. \u2014 UNESCO"),
    ]
    for bx, b, rest in briefs:
        d.text((bx, fy + 8), b, font=SANS_B(14), fill=RED)
        yy = fy + 27
        for ln in wrap(d, rest, SANS(14), 258)[:2]:
            d.text((bx, yy), ln, font=SANS(14), fill=INK)
            yy += 17

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    build()
