"""Generic scene backgrounds (1600x900) in the same flat style as the character kits.

Every scene is an ordinary everyday place. None of them copies a real show's set,
layout, logo or characters. Each scene lists anchors that compose.py uses:
  floor  - y where standing feet go (figure feet sit at y=600 in figure space)
  seat   - y where seated hips go (seated hips sit near y=410 in figure space)
  desk   - y of a table or desk top that hides the legs of seated figures
"""
import math
import random

W, H = 1600, 900
FONT = "Inter, 'Helvetica Neue', Arial, sans-serif"


def r(x, y, w, h, fill, rx=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {extra}/>'


def p(d, fill="none", stroke=None, sw=3, extra=""):
    s = f'<path d="{d}" fill="{fill}"'
    if stroke:
        s += f' stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"'
    return s + f" {extra}/>"


def c(cx, cy, rr, fill, extra=""):
    return f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="{fill}" {extra}/>'


def e(cx, cy, rx, ry, fill, extra=""):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" {extra}/>'


def ln(x1, y1, x2, y2, stroke, sw=3, extra=""):
    return (f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{stroke}" stroke-width="{sw}" '
            f'stroke-linecap="round" fill="none" {extra}/>')


# ---------------------------------------------------------------- props

def plant(x, y, s=1.0, pot="#D98C6B", leaf="#6FA77A", leaf2="#4E8059"):
    o = [f'<g transform="translate({x} {y}) scale({s})">']
    for (a, ln_, col) in ((-50, 90, leaf2), (-20, 110, leaf), (10, 120, leaf2), (40, 100, leaf), (70, 80, leaf2), (-75, 70, leaf)):
        rad = math.radians(a - 90)
        tx, ty = ln_ * math.cos(rad), ln_ * math.sin(rad)
        nx, ny = -math.sin(rad) * 16, math.cos(rad) * 16
        o.append(p(f"M0 -20 Q{tx*0.5+nx} {ty*0.5-20+ny} {tx} {ty-20} Q{tx*0.5-nx} {ty*0.5-20-ny} 0 -20 Z", fill=col))
    o.append(p("M-34 -24 L34 -24 L26 40 L-26 40 Z", fill=pot))
    o.append(r(-38, -30, 76, 12, pot, 4, 'opacity="0.85"'))
    o.append("</g>")
    return "\n".join(o)


def window(x, y, w, h, sky_top="#BFE0F2", sky_bot="#E9F5FB", frame="#FFFFFF", gid="sky", clouds=True,
           cross=True, inner=""):
    o = [f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0" stop-color="{sky_top}"/><stop offset="1" stop-color="{sky_bot}"/></linearGradient></defs>',
         r(x - 12, y - 12, w + 24, h + 24, frame, 6),
         r(x, y, w, h, f"url(#{gid})")]
    if clouds:
        for (cx, cy, s) in ((x + w * 0.25, y + h * 0.25, 1), (x + w * 0.72, y + h * 0.4, 0.8)):
            o.append(f'<g transform="translate({cx} {cy}) scale({s})" opacity="0.95">'
                     + e(0, 0, 50, 18, "#FFFFFF") + e(-28, 6, 30, 14, "#FFFFFF") + e(30, 6, 34, 14, "#FFFFFF")
                     + c(-6, -10, 22, "#FFFFFF") + "</g>")
    o.append(inner)
    if cross:
        o.append(r(x + w / 2 - 5, y, 10, h, frame))
        o.append(r(x, y + h / 2 - 5, w, 10, frame))
    o.append(r(x - 20, y + h + 8, w + 40, 14, frame, 4, 'opacity="0.95"'))
    return "\n".join(o)


def skyline(x0, x1, base, seed, cols=("#9FB3C8", "#8AA0B8", "#B4C4D6"), win="#E8F0F7", hmin=80, hmax=300,
            lit=0.4):
    rnd = random.Random(seed)
    o = []
    x = x0
    while x < x1:
        w = rnd.randint(50, 120)
        h = rnd.randint(hmin, hmax)
        col = rnd.choice(cols)
        o.append(r(x, base - h, w, h, col))
        if rnd.random() < 0.3:
            o.append(r(x + w * 0.3, base - h - 20, w * 0.4, 20, col))
        for wy in range(int(base - h + 14), int(base - 14), 22):
            for wx in range(int(x + 8), int(x + w - 14), 18):
                if rnd.random() < lit:
                    o.append(r(wx, wy, 8, 10, win))
        x += w + rnd.randint(-10, 8)
    return "\n".join(o)


def books(x, y, w, h, seed, palette=("#D9534F", "#F2C14E", "#5FA36B", "#4A78B5", "#E88BA6", "#8C6A55", "#7A86B8", "#E3A07A")):
    rnd = random.Random(seed)
    o = []
    cx = x
    while cx < x + w - 10:
        bw = rnd.randint(10, 22)
        bh = rnd.randint(int(h * 0.7), h)
        col = rnd.choice(palette)
        if rnd.random() < 0.08 and cx + 30 < x + w:
            o.append(f'<rect x="{cx}" y="{y+h-bw}" width="{bh}" height="{bw}" fill="{col}"/>')
            cx += bh + 2
            continue
        o.append(r(cx, y + h - bh, bw, bh, col, 2))
        o.append(r(cx + 2, y + h - bh + 8, bw - 4, 3, "#FFFFFF", 0, 'opacity="0.5"'))
        cx += bw + rnd.randint(1, 3)
    return "\n".join(o)


def mug(x, y, col="#F6EFE6", steam=True):
    o = [r(x - 16, y - 34, 32, 34, col, 5), p(f"M{x+16} {y-26} Q{x+28} {y-26} {x+28} {y-16} Q{x+28} {y-6} {x+16} {y-6}", stroke=col, sw=5)]
    if steam:
        o += [p(f"M{x-6} {y-42} Q{x-12} {y-52} {x-6} {y-62}", stroke="#FFFFFF", sw=3, extra='opacity="0.8"'),
              p(f"M{x+6} {y-42} Q{x} {y-52} {x+6} {y-62}", stroke="#FFFFFF", sw=3, extra='opacity="0.8"')]
    return "\n".join(o)


def pendant(x, y_top, y, col="#2F3B3A", glow=True):
    o = [ln(x, y_top, x, y - 30, "#3A3446", 2)]
    if glow:
        o.append(e(x, y + 40, 70, 40, "#FFE6A8", 'opacity="0.35"'))
    o.append(p(f"M{x-34} {y} Q{x-30} {y-34} {x} {y-34} Q{x+30} {y-34} {x+34} {y} Z", fill=col))
    o.append(e(x, y + 2, 16, 6, "#FFF3C9"))
    return "\n".join(o)


def chair(x, y, col="#B07A4F", back=True, s=1.0):
    o = [f'<g transform="translate({x} {y}) scale({s})">']
    if back:
        o.append(r(-50, -150, 100, 18, col, 6))
        o += [r(-46, -150, 10, 150, col), r(36, -150, 10, 150, col)]
    o.append(r(-56, -4, 112, 16, col, 5))
    o += [r(-50, 10, 10, 110, col), r(40, 10, 10, 110, col)]
    o.append("</g>")
    return "\n".join(o)


def stars(seed, n, y_max, col="#FFFFFF"):
    rnd = random.Random(seed)
    return "\n".join(c(rnd.randint(0, W), rnd.randint(0, y_max), rnd.choice((1.2, 1.6, 2.2)), col,
                       f'opacity="{rnd.choice((0.5, 0.7, 0.9))}"') for _ in range(n))


def floor_planks(y, col="#D9B48F", line="#C49A72", step=110):
    o = [r(0, y, W, H - y, col)]
    rnd = random.Random(y)
    for yy in range(y + 40, H, 52):
        o.append(ln(0, yy, W, yy, line, 2))
        off = rnd.randint(0, step)
        for xx in range(-off, W, step * 2):
            o.append(ln(xx, yy - 52 if yy - 52 > y else y, xx, yy, line, 2))
    return "\n".join(o)


# ---------------------------------------------------------------- scenes

def living_room():
    o = [r(0, 0, W, H, "#F3E6D8"), r(0, 610, W, 30, "#E6D3BE")]
    o.append(floor_planks(640))
    o.append(window(110, 120, 330, 380, gid="lrsky"))
    # curtains
    o.append(p("M70 90 Q110 300 84 540 L140 540 Q120 300 150 90 Z", fill="#E8A598"))
    o.append(p("M400 90 Q430 300 410 540 L466 540 Q450 300 480 90 Z", fill="#E8A598"))
    o.append(r(56, 80, 440, 12, "#B07A4F", 6))
    # wall art over couch
    o.append(r(640, 150, 180, 220, "#FFFFFF", 4))
    o.append(r(656, 166, 148, 188, "#F6D5BE"))
    o.append(c(730, 230, 40, "#E88BA6"))
    o.append(p("M656 354 L710 270 L760 330 L790 300 L804 320 L804 354 Z", fill="#6FA77A"))
    o.append(r(870, 190, 280, 180, "#FFFFFF", 4))
    o.append(r(886, 206, 248, 148, "#BFE0F2"))
    o.append(p("M886 354 Q960 280 1040 330 Q1090 300 1134 320 L1134 354 Z", fill="#7FA7A0"))
    o.append(c(1080, 250, 20, "#F2C14E"))
    # rug
    o.append(e(850, 760, 520, 90, "#E9D5B9"))
    o.append(e(850, 760, 490, 76, "none", 'stroke="#D9534F" stroke-width="4" stroke-dasharray="14 10" opacity="0.5"'))
    # couch
    teal, teal2, teal3 = "#7FA7A0", "#6B948D", "#95BAB3"
    o.append(r(520, 400, 660, 230, teal2, 40))
    o.append(r(560, 430, 280, 180, teal, 30))
    o.append(r(860, 430, 280, 180, teal, 30))
    o.append(r(500, 600, 700, 90, teal, 30))
    o.append(r(470, 500, 90, 200, teal3, 40))
    o.append(r(1140, 500, 90, 200, teal3, 40))
    o.append(r(540, 594, 300, 30, teal3, 15))
    o.append(r(860, 594, 300, 30, teal3, 15))
    o += [r(520, 690, 16, 30, "#8C6A55", 4), r(1164, 690, 16, 30, "#8C6A55", 4)]
    # cushions
    o.append(p("M590 470 Q600 450 660 456 Q700 462 700 500 Q700 560 660 560 Q600 566 590 540 Z", fill="#F2C14E"))
    o.append(p("M1110 470 Q1100 450 1040 456 Q1000 462 1000 500 Q1000 560 1040 560 Q1100 566 1110 540 Z", fill="#E88BA6"))
    # side table + plant + floor lamp
    o.append(r(1290, 560, 140, 14, "#B07A4F", 6))
    o += [r(1300, 574, 10, 110, "#8C6A55"), r(1410, 574, 10, 110, "#8C6A55")]
    o.append(plant(1360, 520, 0.8))
    o.append(ln(1500, 250, 1500, 690, "#3A3446", 6))
    o.append(e(1500, 694, 40, 10, "#3A3446"))
    o.append(e(1500, 300, 110, 60, "#FFE6A8", 'opacity="0.35"'))
    o.append(p("M1450 300 L1550 300 L1530 220 L1470 220 Z", fill="#F6EFE6"))
    # coffee table front left
    o.append(e(300, 760, 130, 26, "#B07A4F"))
    o.append(r(286, 760, 28, 90, "#8C6A55"))
    o.append(mug(270, 752, "#FFFFFF"))
    o.append(books(310, 712, 70, 40, 3))
    return o, {"floor": 760, "seat": 612}


def coffee_shop():
    o = [r(0, 0, W, H, "#EDE1D1"), r(0, 520, W, 120, "#B98A6B"), r(0, 515, W, 10, "#9E7258")]
    # checker floor
    o.append(r(0, 640, W, H - 640, "#EADBC8"))
    for yy in range(640, H, 50):
        for xx in range(((yy - 640) // 50 % 2) * 50, W, 100):
            o.append(r(xx, yy, 50, 50, "#DCC8AF"))
    # window with street outside
    inner = skyline(70, 600, 470, 11, cols=("#D7CFC6", "#C9BFB4", "#E2DBD3"), win="#F7F2EA", hmin=120, hmax=260, lit=0.5)
    inner += r(70, 440, 530, 30, "#B8B0A8") + "".join(
        c(120 + i * 120, 410, 34, "#8DBF8A") + r(116 + i * 120, 420, 8, 30, "#7A5A48") for i in range(5))
    o.append(window(70, 90, 530, 380, "#CFE6F2", "#F2F8FB", "#5A3E36", "csky", clouds=True, cross=False, inner=inner))
    o.append(r(70, 260, 530, 8, "#5A3E36"))
    # awning stripes inside top of window
    for i in range(8):
        o.append(p(f"M{58+i*69} 78 L{127+i*69} 78 L{127+i*69} 110 Q{92+i*69} 126 {58+i*69} 110 Z",
                   fill="#5FA36B" if i % 2 == 0 else "#F6EFE6"))
    # chalk menu board (no words, just doodles)
    o.append(r(760, 90, 420, 260, "#3D4A44", 10))
    o.append(r(750, 80, 440, 280, "none", 12, 'stroke="#8C6A55" stroke-width="12"'))
    o.append(p("M800 150 L840 150 L834 200 L806 200 Z", stroke="#F6EFE6", sw=3))
    o.append(p("M840 160 Q856 162 852 176 Q848 188 836 186", stroke="#F6EFE6", sw=3))
    for i, yy in enumerate((140, 180, 220, 260, 300)):
        o.append(ln(880, yy, 1080 - i * 20, yy, "#F6EFE6", 3, 'opacity="0.8" stroke-dasharray="2 9"'))
        o.append(ln(1100, yy, 1140, yy, "#F2C14E", 3, 'opacity="0.9"'))
    o.append(p("M800 300 Q830 270 860 300 Q830 330 800 300 Z", stroke="#E88BA6", sw=3))
    # counter
    o.append(r(1180, 420, 420, 30, "#5A3E36", 6))
    o.append(r(1200, 450, 400, 260, "#8C6A55"))
    for xx in range(1220, 1600, 60):
        o.append(r(xx, 470, 40, 220, "#7A5A48", 4))
    # espresso machine (generic box)
    o.append(r(1260, 300, 180, 120, "#C9CDD6", 12))
    o.append(r(1270, 310, 160, 30, "#AEB4BF", 8))
    o += [c(1300, 370, 10, "#3A3446"), c(1350, 370, 10, "#3A3446"), c(1400, 370, 10, "#3A3446")]
    o += [r(1290, 382, 20, 30, "#3A3446"), r(1380, 382, 20, 30, "#3A3446")]
    o.append(r(1470, 330, 100, 90, "#F6EFE6", 8, 'opacity="0.7"'))
    o += [c(1495, 400, 14, "#E88BA6"), c(1540, 400, 14, "#F2C14E"), r(1480, 360, 80, 8, "#D9CDB8")]
    # pendants
    for (x, y) in ((690, 70), (1260, 130), (1500, 130)):
        o.append(pendant(x, 0, y, "#5FA36B"))
    # hanging plant + wall plant
    o.append(plant(660, 470, 0.9, "#F6EFE6"))
    front = len(o)
    # table + chairs foreground
    o.append(chair(560, 720, "#5A3E36"))
    o.append(chair(1040, 720, "#5A3E36"))
    o.append(e(800, 650, 160, 26, "#F6EFE6"))
    o.append(r(788, 650, 24, 200, "#5A3E36"))
    o.append(e(800, 850, 70, 12, "#5A3E36"))
    o.append(mug(750, 646, "#FFFFFF"))
    o.append(mug(860, 646, "#E88BA6"))
    return o, {"floor": 790, "seat": 712, "desk": 650, "front": front}


def office_desk():
    o = [r(0, 0, W, H, "#E6EAF0")]
    inner = skyline(60, 760, 560, 21, hmin=120, hmax=360)
    o.append(window(60, 80, 700, 480, "#AFCFE6", "#E1EEF7", "#FFFFFF", "osky", clouds=True, cross=True, inner=inner))
    # shelf with binders and books
    o.append(r(920, 150, 520, 14, "#B07A4F", 4))
    for i, col in enumerate(("#4A78B5", "#5FA36B", "#F2C14E", "#D9534F")):
        o.append(r(940 + i * 40, 60, 34, 90, col, 3))
        o.append(r(948 + i * 40, 80, 18, 24, "#FFFFFF", 2, 'opacity="0.8"'))
    o.append(books(1110, 70, 220, 80, 5))
    o.append(plant(1390, 140, 0.6, "#F6EFE6"))
    # sticky notes and a wall calendar grid (no text)
    for (x, y, col) in ((960, 230, "#FFE08A"), (1010, 250, "#F6B7C8"), (980, 290, "#BFE3B4")):
        o.append(r(x, y, 46, 46, col, 2))
        o.append(ln(x + 8, y + 16, x + 36, y + 16, "#8C8A94", 2, 'opacity="0.6"'))
    o.append(r(1150, 220, 220, 190, "#FFFFFF", 6))
    o.append(r(1150, 220, 220, 36, "#D9534F", 6))
    for yy in range(270, 400, 26):
        for xx in range(1164, 1360, 28):
            o.append(r(xx, yy, 18, 16, "#EEF0F4", 2))
    o.append(r(1248, 322, 18, 16, "#F2C14E", 2))
    # floor
    o.append(r(0, 600, W, H - 600, "#C9CFD9"))
    front = len(o)
    # desk
    o.append(r(260, 600, 1340, 40, "#C9A27E", 8))
    o.append(r(280, 640, 1300, 260, "#B58D69"))
    o.append(r(300, 660, 400, 220, "#A87F5C", 8))
    o += [r(480, 740, 40, 8, "#7A5A48", 4), r(480, 820, 40, 8, "#7A5A48", 4)]
    # monitor with code lines
    o.append(r(940, 360, 340, 210, "#3A3446", 12))
    o.append(r(954, 374, 312, 178, "#1F2433"))
    rnd = random.Random(4)
    for i in range(9):
        y = 392 + i * 18
        x = 970 + rnd.choice((0, 0, 20, 40))
        for _ in range(rnd.randint(1, 3)):
            wdt = rnd.randint(30, 90)
            o.append(r(x, y, wdt, 8, rnd.choice(("#7FC8A9", "#F2C14E", "#E88BA6", "#8EC5E8", "#C9CDD6")), 3))
            x += wdt + 10
    o.append(r(1090, 570, 40, 24, "#3A3446"))
    o.append(r(1040, 590, 140, 12, "#3A3446", 4))
    o.append(r(980, 612, 260, 16, "#E2E5EB", 4))
    o.append(mug(1340, 620, "#FFFFFF"))
    o.append(plant(1470, 610, 0.55, "#F6EFE6"))
    # desk lamp
    o.append(ln(860, 600, 820, 480, "#3A3446", 8))
    o.append(ln(820, 480, 880, 420, "#3A3446", 8))
    o.append(p("M860 400 L920 420 L900 460 L846 438 Z", fill="#F2C14E"))
    o.append(e(840, 604, 40, 8, "#3A3446"))
    return o, {"floor": 860, "seat": 640, "desk": 600, "front": front}


def rooftop_dusk():
    o = ['<defs><linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1">'
         '<stop offset="0" stop-color="#2E2A55"/><stop offset="0.35" stop-color="#6B4B8E"/>'
         '<stop offset="0.65" stop-color="#E8857A"/><stop offset="0.85" stop-color="#FFC98A"/></linearGradient></defs>',
         r(0, 0, W, H, "url(#dusk)")]
    o.append(stars(7, 60, 260))
    o.append(c(1250, 560, 90, "#FFE2A8", 'opacity="0.9"'))
    o.append(skyline(0, W, 600, 31, cols=("#5A4A7A", "#4A3C66", "#6A5888"), win="#FFD98A", hmin=120, hmax=330, lit=0.35))
    o.append(skyline(-40, W, 620, 32, cols=("#3C3058", "#33294D"), win="#FFC46B", hmin=60, hmax=180, lit=0.3))
    # rooftop floor
    o.append(r(0, 640, W, H - 640, "#7D6E86"))
    for yy in range(660, H, 40):
        o.append(ln(0, yy, W, yy, "#706179", 2))
    # parapet + railing
    o.append(r(0, 620, W, 30, "#9A8AA3"))
    for xx in range(20, W, 80):
        o.append(r(xx, 520, 8, 100, "#3E3550"))
    o.append(r(0, 516, W, 10, "#3E3550", 4))
    o.append(r(0, 566, W, 6, "#3E3550", 3))
    # string lights
    o.append(p("M0 150 Q400 260 800 170 Q1200 260 1600 160", stroke="#2B2233", sw=2))
    for i in range(1, 32):
        t = i / 32
        x = t * W
        if t < 0.5:
            tt = t * 2
            y = (1 - tt) ** 2 * 150 + 2 * (1 - tt) * tt * 260 + tt ** 2 * 170
        else:
            tt = (t - 0.5) * 2
            y = (1 - tt) ** 2 * 170 + 2 * (1 - tt) * tt * 260 + tt ** 2 * 160
        o.append(c(round(x), round(y + 10), 14, "#FFE6A8", 'opacity="0.35"'))
        o.append(c(round(x), round(y + 10), 6, "#FFE08A"))
    # water tank silhouette (generic)
    o.append(r(110, 360, 160, 170, "#4A3C66", 10))
    o += [r(120, 530, 12, 90, "#3E3550"), r(248, 530, 12, 90, "#3E3550")]
    o.append(p("M100 360 L190 300 L280 360 Z", fill="#3E3550"))
    # plants and bench
    o.append(plant(1460, 680, 1.0, "#C9677F"))
    o.append(plant(360, 700, 0.8, "#7A86B8"))
    o.append(r(620, 640, 360, 22, "#B07A4F", 8))
    o.append(r(620, 680, 360, 20, "#9E7258", 6))
    o += [r(640, 700, 14, 80, "#3E3550"), r(946, 700, 14, 80, "#3E3550")]
    return o, {"floor": 800, "seat": 676}


def convenience_store():
    o = [r(0, 0, W, H, "#1F2340"), stars(3, 40, 160)]
    # building
    o.append(r(100, 120, 1400, 560, "#3E4A63"))
    o.append(r(100, 120, 1400, 110, "#2F3A50"))
    # generic sign band
    o.append(r(380, 140, 840, 70, "#F6EFE6", 10))
    o.append(r(380, 140, 120, 70, "#5FA36B", 10))
    o.append(r(450, 140, 50, 70, "#5FA36B"))
    o.append(f'<text x="840" y="194" text-anchor="middle" font-family="{FONT}" font-size="50" font-weight="800" '
             f'fill="#3E4A63" letter-spacing="8">MART 24</text>')
    o.append(c(440, 175, 18, "#F2C14E"))
    # bright window with shelves
    o.append(r(140, 250, 860, 400, "#FFF6D8"))
    rnd = random.Random(9)
    for sy in (300, 390, 480, 570):
        o.append(r(160, sy + 50, 820, 8, "#D9CDB8"))
        x = 170
        while x < 960:
            bw = rnd.randint(20, 46)
            bh = rnd.randint(26, 48)
            o.append(r(x, sy + 50 - bh, bw, bh, rnd.choice(("#E88BA6", "#8EC5E8", "#F2C14E", "#7FC8A9", "#D9534F", "#B8A6E0", "#FFB37A")), 4))
            x += bw + 6
    o.append(r(140, 250, 860, 400, "#FFFFFF", 0, 'opacity="0.12"'))
    o.append(ln(570, 250, 570, 650, "#C9CDD6", 6))
    # door
    o.append(r(1060, 280, 260, 370, "#FFF6D8"))
    o.append(r(1060, 280, 260, 370, "none", 0, 'stroke="#C9CDD6" stroke-width="8"'))
    o.append(ln(1190, 280, 1190, 650, "#C9CDD6", 6))
    o.append(r(1166, 440, 12, 60, "#C9CDD6", 4))
    o.append(r(1202, 440, 12, 60, "#C9CDD6", 4))
    # awning
    for i in range(14):
        o.append(p(f"M{100+i*100} 230 L{200+i*100} 230 L{200+i*100} 262 Q{150+i*100} 280 {100+i*100} 262 Z",
                   fill="#5FA36B" if i % 2 == 0 else "#F6EFE6"))
    # vending machine
    o.append(r(1360, 330, 130, 330, "#D9534F", 10))
    o.append(r(1374, 350, 102, 190, "#E9F5FB", 6))
    for yy in range(362, 530, 42):
        for xx in range(1384, 1470, 22):
            o.append(r(xx, yy, 14, 30, rnd.choice(("#8EC5E8", "#F2C14E", "#7FC8A9", "#E88BA6")), 4))
    o.append(r(1390, 580, 70, 26, "#2B2233", 4))
    # sidewalk
    o.append(r(0, 650, W, H - 650, "#5B5F72"))
    for xx in range(0, W, 160):
        o.append(ln(xx, 650, xx - 60, H, "#4F5366", 3))
    o.append(e(560, 860, 620, 60, "#FFF6D8", 'opacity="0.12"'))
    front = len(o)
    # outdoor plastic table with parasol
    o.append(ln(600, 420, 600, 700, "#C9CDD6", 6))
    o.append(p("M380 440 Q600 330 820 440 Z", fill="#F2C14E"))
    for xx in (460, 540, 660, 740):
        o.append(ln(600, 345, xx, 440, "#E3A93B", 2))
    o.append(e(600, 700, 150, 22, "#5FA36B"))
    o += [r(470, 700, 10, 120, "#4E8059"), r(720, 700, 10, 120, "#4E8059")]
    o.append(mug(560, 696, "#FFFFFF", steam=True))
    o.append(r(620, 668, 30, 30, "#E88BA6", 6))
    # street lamp
    o.append(ln(60, 100, 60, 680, "#2B2233", 10))
    o.append(p("M60 100 Q60 70 100 70 L130 70", stroke="#2B2233", sw=10))
    o.append(e(140, 82, 30, 12, "#FFE08A"))
    o.append(p("M110 90 L60 300 L230 300 L170 90 Z", fill="#FFE08A", extra='opacity="0.12"'))
    return o, {"floor": 840, "seat": 760, "desk": 700, "front": front}


def park_bench():
    o = ['<defs><linearGradient id="parksky" x1="0" y1="0" x2="0" y2="1">'
         '<stop offset="0" stop-color="#9FD0EE"/><stop offset="1" stop-color="#E5F4FB"/></linearGradient></defs>',
         r(0, 0, W, H, "url(#parksky)")]
    for (cx, cy, s) in ((300, 120, 1.2), (1000, 90, 0.9), (1350, 170, 1.1)):
        o.append(f'<g transform="translate({cx} {cy}) scale({s})">' + e(0, 0, 70, 24, "#FFFFFF") +
                 e(-40, 8, 40, 18, "#FFFFFF") + e(44, 8, 46, 18, "#FFFFFF") + c(-8, -14, 30, "#FFFFFF") + "</g>")
    # distant hills and tree line
    o.append(p("M0 480 Q300 380 640 460 Q980 380 1300 450 Q1460 420 1600 440 L1600 560 L0 560 Z", fill="#BFDDB0"))
    for i in range(22):
        x = 30 + i * 75
        o.append(c(x, 500 - (i % 3) * 10, 46, "#8DBF8A" if i % 2 else "#7DB07A"))
    # pond
    o.append(e(1180, 600, 260, 40, "#8EC5E8"))
    o.append(p("M1080 600 Q1100 594 1120 600", stroke="#FFFFFF", sw=3))
    o.append(p("M1220 610 Q1240 604 1260 610", stroke="#FFFFFF", sw=3))
    # grass
    o.append(r(0, 560, W, H - 560, "#A8CF8E"))
    o.append(p("M0 560 Q800 540 1600 560 L1600 600 L0 600 Z", fill="#9CC583"))
    # path
    o.append(p("M480 900 Q620 700 800 640 Q1000 590 1600 600 L1600 660 Q1060 650 900 700 Q760 760 760 900 Z", fill="#E8D9B5"))
    # big trees
    for (x, s) in ((140, 1.2), (1480, 1.0)):
        o.append(f'<g transform="translate({x} 640) scale({s})">' + r(-22, -260, 44, 270, "#8C6A55", 10) +
                 c(0, -330, 140, "#6FA77A") + c(-90, -270, 90, "#5E9A6C") + c(90, -270, 96, "#7DB580") +
                 c(30, -400, 90, "#7DB580") + "</g>")
    # bushes with flowers
    for (x, y) in ((360, 650), (1270, 700)):
        o.append(e(x, y, 90, 50, "#6FA77A"))
        for (dx, dy, col) in ((-40, -20, "#E88BA6"), (10, -36, "#F2C14E"), (50, -10, "#FFFFFF"), (-10, 4, "#E88BA6")):
            o.append(c(x + dx, y + dy, 7, col))
    # bench
    wood, iron = "#B07A4F", "#3E3A46"
    for yy in (560, 590, 620):
        o.append(r(560, yy, 480, 18, wood, 6))
    o.append(r(540, 662, 520, 22, wood, 6))
    o.append(r(548, 690, 504, 16, "#9E7258", 6))
    for x in (580, 1000):
        o.append(p(f"M{x} 556 L{x} 790 M{x} 684 L{x+20} 790", stroke=iron, sw=10))
    # lamp post
    o.append(ln(1150, 300, 1150, 700, iron, 12))
    o.append(r(1120, 270, 60, 40, "#F6EFE6", 8))
    o.append(p("M1112 270 L1188 270 L1150 240 Z", fill=iron))
    # birds
    for (x, y) in ((700, 150), (740, 170), (1150, 120)):
        o.append(p(f"M{x-12} {y} Q{x-6} {y-8} {x} {y} Q{x+6} {y-8} {x+12} {y}", stroke="#3E3A46", sw=3))
    return o, {"floor": 840, "seat": 676}


def kitchen_table():
    o = [r(0, 0, W, H, "#F6EEE3")]
    # upper cabinets
    for i in range(5):
        o.append(r(80 + i * 170, 60, 160, 190, "#E9DFD0", 8))
        o.append(r(150 + i * 170, 200, 20, 6, "#B8A890", 3))
    # backsplash tiles
    o.append(r(60, 280, 860, 160, "#FFFFFF"))
    for yy in range(280, 440, 32):
        o.append(ln(60, yy, 920, yy, "#E3E6EE", 2))
        off = 0 if (yy // 32) % 2 == 0 else 32
        for xx in range(60 + off, 920, 64):
            o.append(ln(xx, yy, xx, yy + 32, "#E3E6EE", 2))
    # counter + sink window
    o.append(r(40, 440, 900, 30, "#C9BBA3", 6))
    o.append(r(60, 470, 860, 200, "#E9DFD0"))
    for i in range(4):
        o.append(r(76 + i * 212, 486, 196, 170, "#F3EBDF", 6))
        o.append(r(160 + i * 212, 500, 30, 6, "#B8A890", 3))
    o.append(window(1060, 110, 300, 300, gid="ksky"))
    o.append(plant(1210, 430, 0.6, "#F6EFE6"))
    o.append(r(1040, 430, 340, 16, "#FFFFFF", 6))
    # fridge
    o.append(r(1420, 120, 180, 560, "#DDE3EA", 14))
    o.append(ln(1420, 330, 1600, 330, "#C3CBD6", 4))
    o += [r(1440, 220, 10, 80, "#AEB4BF", 4), r(1440, 360, 10, 100, "#AEB4BF", 4)]
    o.append(r(1500, 180, 40, 40, "#FFE08A", 2, 'transform="rotate(-6 1520 200)"'))
    o.append(c(1560, 260, 12, "#E88BA6"))
    # floor
    o.append(r(0, 670, W, H - 670, "#D8C3A6"))
    for yy in range(700, H, 60):
        o.append(ln(0, yy, W, yy, "#C9B293", 2))
    # pendant over table
    o.append(pendant(800, 0, 300, "#E88BA6"))
    # back chair (behind table, centre)
    o.append(chair(800, 640, "#9E7258", True, 1.0))
    front = len(o)
    # table: top at y=600
    o.append(r(380, 600, 840, 34, "#B07A4F", 10))
    o.append(r(400, 634, 800, 20, "#9E7258"))
    o += [r(420, 654, 24, 246, "#8C6A55"), r(1156, 654, 24, 246, "#8C6A55")]
    # side chairs (front-left and front-right, backs toward the table ends)
    o.append(chair(330, 700, "#9E7258", True, 1.0))
    o.append(chair(1270, 700, "#9E7258", True, 1.0))
    # things on the table: mugs, fruit bowl, notebook
    o.append(mug(560, 600, "#FFFFFF"))
    o.append(mug(1040, 600, "#A8C3A0"))
    o.append(e(800, 590, 70, 16, "#F6EFE6"))
    for (dx, col) in ((-30, "#D9534F"), (0, "#F2C14E"), (30, "#F49A6B"), (-12, "#5FA36B")):
        o.append(c(800 + dx, 572 if dx != -12 else 560, 18, col))
    o.append(r(660, 586, 70, 12, "#4A78B5", 2, 'transform="rotate(-4 695 592)"'))
    return o, {"floor": 860, "seat": 690, "desk": 600, "front": front}


def city_crosswalk():
    o = ['<defs><linearGradient id="citysky" x1="0" y1="0" x2="0" y2="1">'
         '<stop offset="0" stop-color="#B9DDF2"/><stop offset="1" stop-color="#F3E9DA"/></linearGradient></defs>',
         r(0, 0, W, H, "url(#citysky)")]
    o.append(skyline(0, W, 520, 41, cols=("#C7B9AE", "#B5A79C", "#D8CCC2", "#A9B7C6"), win="#F7F2EA", hmin=160, hmax=420, lit=0.55))
    # trees along the street
    for x in (120, 520, 1080, 1480):
        o.append(r(x - 8, 420, 16, 110, "#8C6A55"))
        o.append(c(x, 400, 60, "#7DB07A"))
        o.append(c(x - 30, 430, 40, "#6FA77A"))
    # far sidewalk
    o.append(r(0, 520, W, 40, "#D6CFC6"))
    o.append(r(0, 556, W, 8, "#B5ADA4"))
    # road
    o.append(r(0, 564, W, 336, "#5B5F72"))
    # zebra crossing in perspective
    for i in range(9):
        x0 = 380 + i * 96
        o.append(p(f"M{x0} 576 L{x0+56} 576 L{x0+56+(i-4)*40+40} 900 L{x0+(i-4)*40-20} 900 Z", fill="#F3F1EC"))
    # lane line
    o.append(r(0, 700, 300, 8, "#F2C14E"))
    o.append(r(1320, 700, 280, 8, "#F2C14E"))
    # signal pole with a walking-light (generic figure)
    o.append(ln(1360, 200, 1360, 600, "#3A3446", 12))
    o.append(r(1320, 200, 80, 140, "#3A3446", 10))
    o.append(r(1332, 214, 56, 52, "#1F2433", 6))
    o.append(r(1332, 276, 56, 52, "#1F2433", 6))
    o.append(c(1360, 290, 7, "#7FE3A2"))
    o.append(p("M1360 298 L1356 316 M1360 298 L1366 314 M1360 300 L1350 306 M1360 300 L1370 306", stroke="#7FE3A2", sw=4))
    o.append(c(1360, 240, 16, "#5A3A3A"))
    # near sidewalk curb
    o.append(r(0, 840, W, 60, "#D6CFC6"))
    o.append(r(0, 834, W, 10, "#B5ADA4"))
    return o, {"floor": 880, "seat": None}


def bookstore():
    o = [r(0, 0, W, H, "#EFE4D4")]
    for (x0, x1) in ((40, 720), (880, 1560)):
        o.append(r(x0, 60, x1 - x0, 600, "#8C6A55", 8))
        for i, yy in enumerate(range(80, 640, 112)):
            o.append(r(x0 + 16, yy, x1 - x0 - 32, 96, "#6B5244"))
            o.append(books(x0 + 24, yy + 8, x1 - x0 - 48, 86, 100 + i + x0))
            o.append(r(x0 + 10, yy + 96, x1 - x0 - 20, 14, "#9E7258"))
    # window between shelves
    o.append(window(760, 120, 80, 300, "#CFE6F2", "#F2F8FB", "#FFFFFF", "bsky", clouds=False, cross=False))
    # ladder
    o.append(p("M640 60 L700 700 M720 60 L780 700", stroke="#B07A4F", sw=10))
    for yy in range(120, 700, 70):
        t = (yy - 60) / 640
        o.append(ln(640 + 60 * t, yy, 720 + 60 * t, yy, "#B07A4F", 8))
    # floor and rug
    o.append(r(0, 660, W, H - 660, "#C9A27E"))
    o.append(e(800, 790, 520, 70, "#B85C5C"))
    o.append(e(800, 790, 480, 56, "none", 'stroke="#F2C14E" stroke-width="4" opacity="0.7"'))
    # reading armchair right
    o.append(r(1180, 560, 280, 200, "#5FA36B", 40))
    o.append(r(1150, 620, 60, 160, "#4E8059", 30))
    o.append(r(1430, 620, 60, 160, "#4E8059", 30))
    o.append(r(1200, 680, 240, 70, "#7DB580", 20))
    # floor lamp and little table with a stack of books
    o.append(ln(1060, 300, 1060, 760, "#3A3446", 6))
    o.append(e(1060, 330, 90, 50, "#FFE6A8", 'opacity="0.35"'))
    o.append(p("M1020 330 L1100 330 L1084 270 L1036 270 Z", fill="#F6EFE6"))
    o.append(e(1060, 764, 34, 8, "#3A3446"))
    o.append(books(260, 700, 120, 50, 77))
    o.append(r(240, 750, 160, 12, "#9E7258", 4))
    return o, {"floor": 820, "seat": 690}


def home_office_night():
    o = [r(0, 0, W, H, "#3B3A5C")]
    inner = stars(12, 30, 300) + c(1180, 170, 50, "#FFF3C9") + c(1200, 155, 46, "#B9C4E8") + \
        skyline(860, 1480, 470, 51, cols=("#2B2A4A", "#252443"), win="#FFD98A", hmin=60, hmax=200, lit=0.35)
    o.append(window(860, 80, 620, 390, "#1F2340", "#3E4A7A", "#5A5878", "nsky", clouds=False, cross=True, inner=inner))
    # warm lamp glow
    o.append('<defs><radialGradient id="lampglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFC978" stop-opacity="0.45"/>'
             '<stop offset="1" stop-color="#FFC978" stop-opacity="0"/></radialGradient></defs>')
    o.append(e(460, 440, 460, 300, "url(#lampglow)"))
    # wall shelf with plants and books
    o.append(r(120, 180, 500, 14, "#8C6A55", 4))
    o.append(books(140, 100, 220, 80, 61))
    o.append(plant(440, 170, 0.55, "#E88BA6"))
    o.append(plant(560, 170, 0.45, "#F6EFE6"))
    # floor
    o.append(r(0, 640, W, H - 640, "#2E2D48"))
    front = len(o)
    # desk
    o.append(r(160, 600, 1300, 36, "#8C6A55", 8))
    o.append(r(180, 636, 1260, 264, "#7A5A48"))
    o.append(r(200, 656, 360, 220, "#6B4E3E", 8))
    # lamp
    o.append(ln(400, 600, 360, 470, "#2B2233", 8))
    o.append(ln(360, 470, 440, 420, "#2B2233", 8))
    o.append(p("M420 396 L500 420 L478 466 L404 438 Z", fill="#F2C14E"))
    o.append(e(380, 604, 40, 8, "#2B2233"))
    # laptop seen from the back and a mug
    o.append(r(1040, 500, 220, 100, "#B8BDC8", 8))
    o.append(c(1150, 548, 12, "#D9DDE5"))
    o.append(mug(980, 600, "#E88BA6"))
    o.append(r(1300, 580, 90, 20, "#F2C14E", 3))
    o.append(r(1306, 562, 80, 18, "#7FC8A9", 3))
    return o, {"floor": 860, "seat": 640, "desk": 600, "front": front}


def studio(name, bg, floor, accent):
    o = [f'<defs><radialGradient id="st_{name}" cx="0.5" cy="0.45" r="0.75">'
         f'<stop offset="0" stop-color="#FFFFFF" stop-opacity="0.65"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></radialGradient></defs>',
         r(0, 0, W, H, bg), r(0, 0, W, H, f"url(#st_{name})"),
         p(f"M0 700 Q800 660 1600 700 L1600 900 L0 900 Z", fill=floor)]
    for (x, y, rr) in ((160, 140, 60), (1440, 200, 90), (1300, 90, 30), (260, 360, 24)):
        o.append(c(x, y, rr, accent, 'opacity="0.35"'))
    return o, {"floor": 800, "seat": None}


SCENES = {
    "living-room": (living_room, "Living room with a couch, rug and big window"),
    "coffee-shop": (coffee_shop, "Coffee shop with a window table, chalk board and counter"),
    "office-desk": (office_desk, "Office desk with a monitor, lamp and city window"),
    "rooftop-dusk": (rooftop_dusk, "Rooftop at dusk with string lights and a city skyline"),
    "convenience-store": (convenience_store, "Corner store at night with an outdoor table and parasol"),
    "park-bench": (park_bench, "Park bench by a path, trees and a pond"),
    "kitchen-table": (kitchen_table, "Kitchen table with three chairs, a nod to the team's table"),
    "city-crosswalk": (city_crosswalk, "City street with a zebra crossing and walk signal"),
    "bookstore": (bookstore, "Bookstore or library corner with tall shelves and a reading chair"),
    "home-office-night": (home_office_night, "Home desk at night with a lamp glow and moon window"),
    "studio-peach": (lambda: studio("peach", "#FBE3D6", "#F3CDB9", "#F29E98"), "Plain peach backdrop"),
    "studio-mint": (lambda: studio("mint", "#E4F0DF", "#CFE3C6", "#6FA77A"), "Plain mint backdrop"),
    "studio-lavender": (lambda: studio("lavender", "#E3E6EE", "#CDD2E0", "#7A86B8"), "Plain lavender-grey backdrop"),
    "studio-pink": (lambda: studio("pink", "#F7E3E8", "#EECBD5", "#E88BA6"), "Plain pink backdrop"),
}


def scene_svg(name):
    fn, desc = SCENES[name]
    parts, anchors = fn()
    body = "\n".join(parts)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">\n'
            f'<!-- Scene: {name}. {desc}. Twin Star Codes character kit, original generic setting. -->\n'
            f'{body}\n</svg>\n'), anchors, desc


def scene_layers(name):
    """Return (back_markup, front_markup, anchors, desc). Front is drawn over characters."""
    fn, desc = SCENES[name]
    parts, anchors = fn()
    k = anchors.get("front", len(parts))
    defs = [x for x in parts[k:] if x.startswith("<defs>")]
    return "\n".join(parts[:k] + defs), "\n".join(x for x in parts[k:] if not x.startswith("<defs>")), anchors, desc
