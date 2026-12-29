"""Character rig for the Twin Star Codes cartoon kits (Mori Mori and Mumu).

Every figure is drawn from parts in one flat style that matches the approved
avatars in avatars/seo-yeon-cartoon and avatars/amamiya-cartoon.

Coordinate systems
- Bust / head parts use the avatar's 256x256 space (head centre 128,122).
- Full-body figures use a 400x640 space. The head group is the avatar head
  moved by translate(72,28), so the head centre is 200,150 and feet sit near y=600.
"""
import math

# ----------------------------------------------------------------------------
# Characters
# ----------------------------------------------------------------------------

SAEKDONG = ["#D9534F", "#F2C14E", "#5FA36B", "#4A78B5", "#E88BA6", "#FFFFFF"]

MORI = {
    "id": "mori-mori",
    "name": "Mori Mori",
    "work_name": "Yeon Seo-yeon",
    "hair": "#2B2233",
    "hair_hi": "#3E3349",
    "face": "#F6D5BE",
    "skin": "#EBBD9F",
    "ink": "#2B2233",
    "blush": "#F29E98",
    "mouth": "#B5566A",
    "tongue": "#E88A8A",
    "glasses": "#7A5A48",
    "eyes_default": "dot",
    "lash": False,
    "outfits": {
        "work": {
            "label": "Work: cream blazer",
            "bg": "#FBE3D6", "bg2": "#F8D2C0",
            "jacket": "#EDE4D3", "jacket_line": "#C9BBA3", "lapel": "#D9CDB8",
            "inner": "#FFFFFF", "bottom": "#3A3446", "bottom_line": "#2C2736",
            "shoe": "#5A3E36", "shoe_hi": "#7A5A4C", "legs": None,
            "style": "blazer", "pants": "slim", "strap": True,
        },
        "weekend": {
            "label": "Weekend: sage knit and denim",
            "bg": "#E4F0DF", "bg2": "#D2E6CB",
            "jacket": "#A8C3A0", "jacket_line": "#8EAD86", "lapel": "#92B08A",
            "inner": "#F7F2E8", "bottom": "#8FA9CF", "bottom_line": "#7590B8",
            "shoe": "#FFFFFF", "shoe_hi": "#D8D8DE", "legs": None,
            "style": "sweater", "pants": "wide", "strap": True,
        },
    },
}

MUMU = {
    "id": "mumu",
    "name": "Mumu",
    "work_name": "Amamiya Amu",
    "hair": "#1E1A24",
    "hair_hi": "#3A3342",
    "face": "#F8DCC6",
    "skin": "#F2D3BD",
    "ink": "#1E1A24",
    "blush": "#F29E98",
    "mouth": "#B5566A",
    "tongue": "#E88A8A",
    "glasses": None,
    "eyes_default": "smile",
    "lash": True,
    "outfits": {
        "work": {
            "label": "Work: black blazer, white blouse",
            "bg": "#E3E6EE", "bg2": "#D4D9E6",
            "jacket": "#26232B", "jacket_line": "#4A4652", "lapel": "#3B3842",
            "inner": "#FFFFFF", "bottom": "#3B3842", "bottom_line": "#2E2B34",
            "shoe": "#1E1A24", "shoe_hi": "#3A3342", "legs": None,
            "style": "blazer_dark", "pants": "wide", "strap": False,
        },
        "weekend": {
            "label": "Weekend: pink tweed jacket, cream skirt",
            "bg": "#F7E3E8", "bg2": "#F0CDD7",
            "jacket": "#E7A3B5", "jacket_line": "#C9677F", "lapel": "#E7A3B5",
            "inner": "#FBF7F4", "bottom": "#F3ECE3", "bottom_line": "#E0D5C6",
            "shoe": "#C9677F", "shoe_hi": "#E7A3B5", "legs": "#F2D3BD",
            "style": "tweed", "pants": "skirt", "strap": False,
        },
    },
}

TOMI = {
    "id": "tomi",
    "name": "Tomi",
    "work_name": "Thomas",
    "hair": "#2E2724",
    "hair_hi": "#4A403A",
    "gray": "#9C958E",
    "face": "#F3CDB2",
    "skin": "#E8B898",
    "ink": "#2E2724",
    "blush": "#F0A090",
    "mouth": "#B5566A",
    "tongue": "#E88A8A",
    "glasses": None,
    "eyes_default": "dot",
    "lash": False,
    "outfits": {
        "work": {
            "label": "Work: black blazer, white open-collar shirt, black trousers",
            "bg": "#E6E9EC", "bg2": "#D5DAE0",
            "jacket": "#1F1D22", "jacket_line": "#47444E", "lapel": "#2B2930",
            "inner": "#FFFFFF", "bottom": "#1F1D22", "bottom_line": "#141216",
            "shoe": "#1A1716", "shoe_hi": "#3A3432", "legs": None,
            "style": "suit", "pants": "slim", "strap": False,
        },
        "weekend": {
            "label": "Weekend: deep teal coat, cream sweater, khakis",
            "bg": "#E0EEEC", "bg2": "#C8E0DC",
            "jacket": "#1F5C5E", "jacket_line": "#164446", "lapel": "#27696B",
            "inner": "#F0E8D8", "bottom": "#C9B48A", "bottom_line": "#B09A6E",
            "shoe": "#6B4A35", "shoe_hi": "#8A6650", "legs": None,
            "style": "coat", "pants": "slim", "strap": False,
        },
    },
}

CHARS = {"mori-mori": MORI, "mumu": MUMU, "tomi": TOMI}
BUILD = {"tomi": 1.12}  # horizontal body scale (broader build)

FONT = "Inter, 'Helvetica Neue', Arial, sans-serif"

# ----------------------------------------------------------------------------
# Small helpers
# ----------------------------------------------------------------------------


def f(n):
    return ("%.1f" % n).rstrip("0").rstrip(".")


def path(d, fill="none", stroke=None, sw=None, extra=""):
    s = f'<path d="{d}" fill="{fill}"'
    if stroke:
        s += f' stroke="{stroke}" stroke-width="{sw or 3}" stroke-linecap="round" stroke-linejoin="round"'
    return s + (f" {extra}" if extra else "") + "/>"


def circle(cx, cy, r, fill, extra=""):
    return f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="{fill}" {extra}/>'


def ellipse(cx, cy, rx, ry, fill, extra=""):
    return f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}" {extra}/>'


def line(x1, y1, x2, y2, stroke, sw=3, extra=""):
    return (f'<path d="M{f(x1)} {f(y1)} L{f(x2)} {f(y2)}" stroke="{stroke}" stroke-width="{f(sw)}" '
            f'stroke-linecap="round" fill="none" {extra}/>')


def strap_band(p1, p2, width=12, colors=SAEKDONG, outline="#7A5A48"):
    """A straight saekdong-striped strap from p1 to p2, stripes along its length."""
    (x1, y1), (x2, y2) = p1, p2
    dx, dy = x2 - x1, y2 - y1
    ln = math.hypot(dx, dy)
    nx, ny = -dy / ln, dx / ln
    n = len(colors)
    w = width / n
    out = []
    for i, c in enumerate(colors):
        o = -width / 2 + w * (i + 0.5)
        out.append(f'<path d="M{f(x1+nx*o)} {f(y1+ny*o)} L{f(x2+nx*o)} {f(y2+ny*o)}" stroke="{c}" '
                   f'stroke-width="{f(w+0.4)}" fill="none"/>')
    for o in (-width / 2, width / 2):
        out.append(f'<path d="M{f(x1+nx*o)} {f(y1+ny*o)} L{f(x2+nx*o)} {f(y2+ny*o)}" stroke="{outline}" '
                   f'stroke-width="1.4" fill="none"/>')
    return "\n".join(out)


# ----------------------------------------------------------------------------
# Faces (avatar 256 space). Eye centres: L 108, R 148.
# ----------------------------------------------------------------------------

def eye_y(c):
    return {"mori-mori": 130, "tomi": 126}.get(c["id"], 127)


def eye(c, kind, cx, cy, side, look=(0, 0)):
    ink = c["ink"]
    face = c["face"]
    s = -1 if side == "L" else 1  # outer direction
    lx, ly = look
    o = []
    lash = c["lash"]

    def dot(rx=4.5, ry=5.5, hi=True):
        o.append(ellipse(cx + lx, cy + ly, rx, ry, ink))
        if hi:
            o.append(circle(cx + lx + 1.5, cy + ly - 2, 1.6, "#FFFFFF"))

    def lash_flick(y=-5):
        if lash:
            o.append(line(cx + s * 5.5, cy + y, cx + s * 9.5, cy + y - 3.5, ink, 2))

    if kind == "dot":
        dot()
        lash_flick()
    elif kind == "smile":  # closed happy arc, Mumu's default
        o.append(path(f"M{cx-10} {cy+3} Q{cx} {cy-7} {cx+10} {cy+3}", stroke=ink, sw=3.5))
        if lash:
            o.append(line(cx + 9, cy + 1, cx + 13, cy - 2, ink, 2))
    elif kind == "closed":  # relaxed closed, curving down
        o.append(path(f"M{cx-9} {cy-1} Q{cx} {cy+6} {cx+9} {cy-1}", stroke=ink, sw=3.2))
        if lash:
            o.append(line(cx + s * 9, cy - 1, cx + s * 12, cy + 1, ink, 2))
    elif kind == "wide":
        o.append(ellipse(cx, cy, 7.5, 8.5, "#FFFFFF", f'stroke="{ink}" stroke-width="2"'))
        o.append(circle(cx + lx, cy + ly, 4, ink))
        o.append(circle(cx + lx + 1.4, cy + ly - 1.6, 1.4, "#FFFFFF"))
        lash_flick(-7)
    elif kind == "sparkle":
        o.append(ellipse(cx, cy, 5.5, 6.5, ink))
        o.append(circle(cx + 2, cy - 2.5, 2, "#FFFFFF"))
        o.append(circle(cx - 2, cy + 2.5, 1, "#FFFFFF"))
        lash_flick(-6)
    elif kind == "tired":
        o.append(path(f"M{cx-5} {cy} A5 5 0 0 0 {cx+5} {cy} Z", fill=ink))
        o.append(line(cx - 8, cy - 0.5, cx + 8, cy - 0.5, ink, 3))
        o.append(path(f"M{cx-6} {cy+9} Q{cx} {cy+12} {cx+6} {cy+9}", stroke="#D9A88C", sw=2))
    elif kind == "determined":
        dot(4.5, 5.5, True)
        # slanted lid: lower toward the nose
        inner_y, outer_y = cy - 2, cy - 7
        yl = outer_y if side == "L" else inner_y
        yr = inner_y if side == "L" else outer_y
        o.append(f'<path d="M{cx-10} {cy-14} L{cx+10} {cy-14} L{cx+10} {yr} L{cx-10} {yl} Z" fill="{face}"/>')
        o.append(line(cx - 8, yl + (yr - yl) * 0.1, cx + 8, yr - (yr - yl) * 0.1, ink, 3))
    elif kind == "laugh":
        if side == "L":
            o.append(path(f"M{cx-6} {cy-5} L{cx+5} {cy} L{cx-6} {cy+5}", stroke=ink, sw=3.4))
        else:
            o.append(path(f"M{cx+6} {cy-5} L{cx-5} {cy} L{cx+6} {cy+5}", stroke=ink, sw=3.4))
    elif kind == "wink":
        if side == "L":
            dot()
            lash_flick()
        else:
            o.append(path(f"M{cx-10} {cy+3} Q{cx} {cy-7} {cx+10} {cy+3}", stroke=ink, sw=3.5))
    elif kind == "down":
        o.append(ellipse(cx, cy + 2, 4.2, 4.2, ink))
        o.append(line(cx - 7, cy - 2.5, cx + 7, cy - 2.5, ink, 2.6))
        lash_flick(-3)
    elif kind == "squeeze":  # tightly shut, embarrassed
        o.append(path(f"M{cx-8} {cy-3} Q{cx} {cy+3} {cx+8} {cy-3}", stroke=ink, sw=3.2))
        o.append(path(f"M{cx-7} {cy+2} Q{cx} {cy+5} {cx+7} {cy+2}", stroke=ink, sw=2))
    return "\n".join(o)


BROW_BASE = {"tomi": ((94, 111), (106, 106), (119, 109)),
             "mori-mori": ((96, 112), (107, 107), (118, 111)),
             "mumu": ((96, 114), (107, 109), (118, 113))}


def brow(c, kind, side):
    (x1, y1), (xc, yc), (x2, y2) = BROW_BASE[c["id"]]
    # x2 is the inner end for the left brow
    if kind == "raised":
        y1, yc, y2 = y1 - 6, yc - 8, y2 - 6
    elif kind == "worried":
        y1, yc, y2 = y1 + 1, yc - 1, y2 - 6
    elif kind == "angry":
        y1, yc, y2 = y1 - 3, yc - 1, y2 + 4
    elif kind == "flat":
        y1, yc, y2 = y1 - 1, y1 - 1, y1 - 1
    elif kind == "droop":
        y1, yc, y2 = y1 + 3, yc + 2, y2 - 1
    if side == "R":
        x1, xc, x2 = 256 - x1, 256 - xc, 256 - x2
    return path(f"M{x1} {y1} Q{xc} {yc} {x2} {y2}", stroke=c["ink"], sw=4.6 if c["id"] == "tomi" else 3)


def mouth(c, kind):
    m, ink = c["mouth"], c["mouth"]
    if kind == "default":
        kind = "smile" if c["id"] == "mori-mori" else "big_smile"
    d = {
        "smile": path("M120 153 Q128 160 136 153", stroke=ink, sw=3),
        "big_smile": path("M118 152 Q128 162 138 152 Q128 156 118 152 Z", fill=m),
        "grin": path("M116 150 L140 150 Q140 163 128 164 Q116 163 116 150 Z", fill=m)
        + path("M118 151 L138 151 L137 154.5 L119 154.5 Z", fill="#FFFFFF"),
        "laugh": path("M112 148 L144 148 Q144 170 128 171 Q112 170 112 148 Z", fill=m)
        + ellipse(128, 165, 8, 4, c["tongue"]) + path("M114 149 L142 149 L141 152.5 L115 152.5 Z", fill="#FFFFFF"),
        "open_o": ellipse(128, 157, 5, 6.5, m),
        "small_o": ellipse(128, 156, 3, 3.6, m),
        "flat": path("M121 156 L135 156", stroke=ink, sw=3),
        "frown": path("M120 159 Q128 151 136 159", stroke=ink, sw=3),
        "wobble": path("M117 156 Q120 152 123 156 T129 156 T135 156 T139 155", stroke=ink, sw=2.6),
        "smirk": path("M120 156 Q131 159 138 150", stroke=ink, sw=3),
        "cat": path("M117 153 Q122.5 159 128 153 Q133.5 159 139 153", stroke=ink, sw=2.8),
        "yawn": ellipse(128, 158, 6, 9, m) + ellipse(128, 163, 4, 3, c["tongue"]),
        "pout": path("M123 155 Q128 152 133 155 Q128 159 123 155 Z", fill=m),
    }
    return d[kind]


def extras(c, names, scale_note=""):
    o = []
    for n in names:
        if n == "blush":
            o += [ellipse(97, 149, 9, 4.5, c["blush"], 'opacity="0.75"'),
                  ellipse(159, 149, 9, 4.5, c["blush"], 'opacity="0.75"')]
        elif n == "blush_strong":
            o += [ellipse(97, 149, 11, 6, c["blush"], 'opacity="0.95"'),
                  ellipse(159, 149, 11, 6, c["blush"], 'opacity="0.95"')]
            for x in (90, 96, 102, 152, 158, 164):
                o.append(line(x, 146, x - 3, 152, "#E0726C", 1.6))
        elif n == "sweat":
            o.append(path("M182 92 Q190 106 182 110 Q174 106 182 92 Z", fill="#8EC5E8"))
            o.append(path("M180 102 Q181 106 183 107", stroke="#FFFFFF", sw=1.4))
        elif n == "qmark":
            o.append(f'<text x="186" y="88" font-family="{FONT}" font-size="34" font-weight="800" '
                     f'fill="{c["ink"]}">?</text>')
        elif n == "exclaim":
            o += [line(186, 66, 190, 88, c["ink"], 4.5), circle(191.5, 97, 3, c["ink"])]
            o += [line(66, 74, 74, 86, c["ink"], 3), line(58, 92, 70, 96, c["ink"], 3)]
        elif n == "sparkles":
            for (x, y, r) in ((190, 80, 9), (66, 90, 6), (200, 104, 5)):
                o.append(path(f"M{x} {y-r} Q{x} {y} {x+r} {y} Q{x} {y} {x} {y+r} Q{x} {y} {x-r} {y} Q{x} {y} {x} {y-r} Z",
                              fill="#F2C14E"))
        elif n == "zzz":
            for (x, y, s) in ((180, 92, 16), (194, 74, 20), (210, 52, 26)):
                o.append(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{s}" font-weight="800" '
                         f'fill="#7A86B8">z</text>')
        elif n == "bulb":
            o.append(circle(194, 64, 13, "#FFE08A"))
            o.append(f'<rect x="188" y="76" width="12" height="8" rx="2" fill="#B8B8C0"/>')
            o.append(path("M190 64 Q194 58 198 64", stroke="#E3A93B", sw=2))
            for a in (-60, -20, 20, 60, 100, 140):
                r = math.radians(a - 90)
                o.append(line(194 + 18 * math.cos(r), 64 + 18 * math.sin(r),
                              194 + 24 * math.cos(r), 64 + 24 * math.sin(r), "#F2C14E", 2.4))
        elif n == "tears_joy":
            o.append(path("M84 132 Q78 142 84 146 Q90 142 84 132 Z", fill="#8EC5E8"))
            o.append(path("M172 132 Q166 142 172 146 Q178 142 172 132 Z", fill="#8EC5E8"))
        elif n == "tear":
            o.append(path("M154 140 Q148 152 154 156 Q160 152 154 140 Z", fill="#8EC5E8"))
        elif n == "dots":
            for i, (x, y, r) in enumerate(((176, 100, 3), (186, 88, 4), (198, 72, 5.5))):
                o.append(circle(x, y, r, "#A9A3B6"))
        elif n == "sigh":
            o.append(path("M150 172 Q164 168 168 176 Q176 172 180 180 Q172 188 160 182 Q150 184 150 172 Z",
                          fill="#FFFFFF", extra='opacity="0.9" stroke="#C9C3D3" stroke-width="1.5"'))
        elif n == "notes":
            o.append(f'<text x="182" y="90" font-family="DejaVu Sans, sans-serif" font-size="26" fill="{c["ink"]}">&#9834;</text>')
            o.append(f'<text x="62" y="80" font-family="DejaVu Sans, sans-serif" font-size="20" fill="{c["ink"]}">&#9835;</text>')
        elif n == "steam":
            for x in (184, 196):
                o.append(path(f"M{x} 96 Q{x-6} 88 {x} 80 Q{x+6} 72 {x} 64", stroke="#C9C3D3", sw=3))
    return "\n".join(o)


EXPRESSIONS = [
    # name, eyes(None=default), brows, mouth, extras, look
    ("neutral", None, "neutral", "default", [], (0, 0)),
    ("happy", "smile", "neutral", "big_smile", ["blush"], (0, 0)),
    ("laughing", "laugh", "raised", "laugh", ["blush", "tears_joy"], (0, 0)),
    ("thinking", "dot", "one_raised", "smirk", ["dots"], (2.5, -2.5)),
    ("surprised", "wide", "raised", "open_o", ["exclaim"], (0, 0)),
    ("tired", "tired", "droop", "wobble", ["sigh"], (0, 0)),
    ("determined", "determined", "angry", "grin", ["sparkles"], (0, 0)),
    ("embarrassed", "squeeze", "worried", "wobble", ["blush_strong", "sweat"], (0, 0)),
    ("worried", "dot", "worried", "frown", ["sweat"], (0, 0)),
    ("confused", "dot", "one_raised", "wobble", ["qmark"], (-2, 0)),
    ("sad", "down", "worried", "frown", ["tear"], (0, 0)),
    ("proud", "closed", "raised", "smirk", ["sparkles"], (0, 0)),
    ("excited", "sparkle", "raised", "grin", ["blush", "sparkles"], (0, 0)),
    ("sleepy", "closed", "droop", "yawn", ["zzz"], (0, 0)),
    ("idea", "wide", "raised", "big_smile", ["bulb"], (0, -2)),
    ("wink", "wink", "neutral", "big_smile", ["blush"], (0, 0)),
]
EXPR = {e[0]: e for e in EXPRESSIONS}


def face_features(c, expr):
    name, eyes, brows, mth, ex, look = EXPR[expr]
    eyes = eyes or c["eyes_default"]
    ey = eye_y(c)
    o = []
    # brows
    if brows == "one_raised":
        o += [brow(c, "raised", "L"), brow(c, "neutral", "R")]
    else:
        o += [brow(c, brows, "L"), brow(c, brows, "R")]
    o += [eye(c, eyes, 108, ey, "L", look), eye(c, eyes, 148, ey, "R", look)]
    if c["glasses"]:
        g = c["glasses"]
        o += [circle(108, 129, 15, "none", f'stroke="{g}" stroke-width="3"'),
              circle(148, 129, 15, "none", f'stroke="{g}" stroke-width="3"'),
              path("M123 127 Q128 124 133 127", stroke=g, sw=3)]
    if "blush" not in ex and "blush_strong" not in ex:
        o += [ellipse(97 if c["id"] == "mori-mori" else 98, 150 if c["id"] == "mori-mori" else 148, 8, 4, c["blush"], 'opacity="0.6"'),
              ellipse(159 if c["id"] == "mori-mori" else 158, 150 if c["id"] == "mori-mori" else 148, 8, 4, c["blush"], 'opacity="0.6"')]
    if c["id"] == "mumu":
        o.append(path("M126 140 Q128 143 130 140", stroke="#D9A88C", sw=2))
    if c["id"] == "tomi":
        o.insert(0, tomi_stubble())
        o.append(path("M125 126 Q121 137 125 140 Q130 142 134 139", stroke="#D49A7C", sw=2.4))
        o.append(f'<g transform="translate(0 6)">{mouth(c, mth)}</g>')
        o.append(tomi_mustache())
    else:
        o.append(mouth(c, mth))
    o.append(extras(c, ex))
    return "\n".join(o)


# ----------------------------------------------------------------------------
# Heads (avatar 256 space)
# ----------------------------------------------------------------------------

def mori_hair_back():
    return path("M70 120 C70 70 98 50 128 50 C158 50 186 70 186 120 L190 172 C176 180 160 178 152 170 "
                "L104 170 C96 178 80 180 66 172 Z", fill=MORI["hair"])


def mori_bangs(dx=0):
    return path(f"M{76+dx} 110 C{78+dx} 74 {102+dx} 56 {128+dx} 56 C{154+dx} 56 {178+dx} 74 {180+dx} 110 "
                f"Q{154+dx} 98 {128+dx} 100 Q{102+dx} 98 {76+dx} 110 Z", fill=MORI["hair"])


def mumu_bun(dx=0):
    o = [circle(128 + dx, 48, 24, MUMU["hair"]),
         path(f"M{112+dx} 40 C{120+dx} 30 {136+dx} 30 {144+dx} 40", stroke=MUMU["hair_hi"], sw=2),
         line(148 + dx, 34, 176 + dx, 20, "#B8B8C0", 3),
         circle(178 + dx, 19, 5, "#C94F5E"), circle(171 + dx, 27, 2.5, "#FFFFFF")]
    return "\n".join(o)


def mumu_hair_front(dx=0):
    h = MUMU["hair"]
    return "\n".join([
        path(f"M{78+dx} 112 C{78+dx} 76 {100+dx} 60 {128+dx} 60 C{156+dx} 60 {178+dx} 76 {178+dx} 112 "
             f"C{168+dx} 96 {152+dx} 86 {136+dx} 84 Q{130+dx} 96 {112+dx} 98 Q{94+dx} 100 {78+dx} 112 Z", fill=h),
        path(f"M{78+dx} 112 C{76+dx} 128 {78+dx} 146 {84+dx} 158 C{84+dx} 140 {82+dx} 126 {84+dx} 114 Z", fill=h),
        path(f"M{178+dx} 112 C{180+dx} 128 {178+dx} 146 {172+dx} 158 C{172+dx} 140 {174+dx} 126 {172+dx} 114 Z", fill=h),
    ])


def tomi_stubble():
    return '<g clip-path="url(#tomiface)">' + path("M76 128 C76 162 98 180 128 180 C158 180 180 162 180 128 C172 144 162 150 150 148 "
                "Q128 142 106 148 C94 150 84 144 76 128 Z", fill="#6E6259", extra='opacity="0.2"') + "</g>"


def tomi_mustache():
    return path("M103 152 Q106 141 128 141 Q150 141 153 152 Q154 158 149 158 Q144 151 128 151 "
                "Q112 151 107 158 Q102 158 103 152 Z", fill=TOMI["hair"])


def tomi_hair(dx=0, back=False):
    h, g = TOMI["hair"], TOMI["gray"]
    o = [path(f"M{72+dx} 120 C{68+dx} 80 {92+dx} 58 {128+dx} 58 C{164+dx} 58 {188+dx} 80 {184+dx} 120 "
              f"C{180+dx} 106 {176+dx} 98 {170+dx} 94 Q{152+dx} 84 {128+dx} 86 Q{104+dx} 85 {88+dx} 94 "
              f"Q{80+dx} 102 {72+dx} 120 Z", fill=h)]
    # short textured front: a few tufts along the hairline
    for x in (102, 120, 140, 158):
        o.append(path(f"M{x-8+dx} {88 if x in (120, 140) else 91} Q{x+2+dx} {96 if x in (120, 140) else 99} {x+8+dx} {86 if x in (120, 140) else 89} Z", fill=h))
    # a little gray at the temples and top
    for d in (f"M{80+dx} 112 L{84+dx} 100", f"M{86+dx} 108 L{90+dx} 97", f"M{176+dx} 112 L{172+dx} 100",
              f"M{170+dx} 108 L{166+dx} 97", f"M{118+dx} 66 L{124+dx} 62", f"M{136+dx} 66 L{142+dx} 63"):
        o.append(path(d, stroke=g, sw=1.8))
    return "\n".join(o)


def head_front(c, expr="neutral", turn=0.0):
    """Front head (turn=0) or three-quarter head (turn about 0.5), avatar space."""
    o = []
    dx = 12 * turn  # hair shift
    fx = 26 * turn  # features shift
    sx = 1 - 0.22 * turn
    if c["id"] == "mori-mori":
        o.append(mori_hair_back() if turn == 0 else
                 path("M66 122 C66 70 96 50 126 50 C158 50 184 70 184 120 L186 172 C174 180 160 178 152 170 "
                      "L104 170 C94 180 76 182 62 172 Z", fill=c["hair"]))
        o.append(f'<rect x="115" y="160" width="26" height="34" rx="8" fill="{c["skin"]}"/>')
        o.append(ellipse(128 + 4 * turn, 122, 50 - 4 * turn, 56, c["face"]))
        o.append(mori_bangs(dx))
        if turn:
            o.append(path("M70 112 C70 140 74 160 82 172 C88 150 88 128 86 108 Z", fill=c["hair"]))
    elif c["id"] == "tomi":
        o.append(f'<rect x="113" y="160" width="30" height="34" rx="8" fill="{c["skin"]}"/>')
        o.append(ellipse(74 + 6 * turn, 128, 7, 11, c["skin"]))
        if turn < 0.4:
            o.append(ellipse(182, 128, 7, 11, c["skin"]))
        o.append(ellipse(128 + 4 * turn, 124, 54 - 4 * turn, 56, c["face"]))
        o.append(tomi_hair(dx))
    else:
        o.append(mumu_bun(-12 * turn))
        o.append(f'<rect x="115" y="160" width="26" height="34" rx="8" fill="{c["skin"]}"/>')
        o.append(ellipse(128 + 2 * turn, 122, 50 - 3 * turn, 56, c["face"]))
        o.append(mumu_hair_front(dx))
        o.append(circle(80 + 2 * turn, 140, 2.5, "#B8B8C0"))
        if turn < 0.4:
            o.append(circle(176, 140, 2.5, "#B8B8C0"))
    feats = face_features(c, expr)
    if turn and c["id"] == "tomi":
        feats = feats.replace(tomi_stubble(), "")
        o.append(tomi_stubble().replace("tomiface)", "tomiface34)"))
    if turn:
        feats = (f'<g transform="translate({f(128+fx)} 0) scale({f(sx)} 1) translate(-128 0)">' + feats +
                 "</g>")
        # a small nose hint on the turned side
        o.append(feats)
        o.append(path(f"M{f(150+fx*0.9)} 138 Q{f(154+fx*0.9)} 142 {f(150+fx*0.9)} 145", stroke="#D9A88C", sw=2))
    else:
        o.append(feats)
    return "\n".join(o)


def head_profile(c, expr="neutral"):
    """Profile facing right, avatar space."""
    o = []
    ink = c["ink"]
    name, eyes, brows, mth, ex, look = EXPR[expr]
    eyes = eyes or c["eyes_default"]
    if c["id"] == "tomi":
        pass
    elif c["id"] == "mori-mori":
        # back of the bob
        o.append(path("M76 120 C72 74 98 52 128 52 C160 52 178 74 178 104 L150 104 L132 118 L134 176 "
                      "C116 182 92 182 72 174 Z", fill=c["hair"]))
    else:
        o.append(circle(96, 62, 24, c["hair"]))
        o.append(path("M82 56 C88 46 104 44 112 52", stroke=c["hair_hi"], sw=2))
        o.append(line(86, 46, 60, 28, "#B8B8C0", 3))
        o.append(circle(58, 27, 5, "#C94F5E"))
        o.append(circle(66, 34, 2.5, "#FFFFFF"))
    o.append(f'<rect x="108" y="160" width="28" height="34" rx="8" fill="{c["skin"]}"/>')
    # face: head ellipse plus nose and chin
    o.append(ellipse(124, 122, 48, 56, c["face"]))
    o.append(path("M168 120 Q180 134 170 142 Q166 140 166 130 Z", fill=c["face"]))
    if c["id"] == "mori-mori":
        o.append(path("M72 118 C70 72 98 52 130 52 C160 52 178 72 180 106 Q162 96 148 100 Q136 98 126 102 "
                      "L120 116 Q118 142 122 176 C104 182 86 180 70 174 C66 150 70 132 72 118 Z", fill=c["hair"]))
    elif c["id"] == "tomi":
        o.append(path("M76 128 C78 160 96 178 124 180 C144 180 162 172 170 160 C160 158 150 156 140 158 "
                      "Q120 150 108 140 Q90 136 76 128 Z", fill="#6E6259", extra='opacity="0.2"'))
        o.append(path("M72 120 C70 80 94 60 126 60 C152 60 172 72 178 100 Q172 92 164 90 Q150 84 136 88 "
                      "Q124 92 116 102 Q110 114 112 126 L100 132 Q86 136 76 140 Z", fill=c["hair"]))
        for d in ("M100 104 L106 96", "M94 112 L100 104", "M86 90 L92 84"):
            o.append(path(d, stroke=c["gray"], sw=1.8))
        o.append(ellipse(110, 130, 8, 12, c["skin"]))
        o.append(path("M152 148 Q164 144 174 148 Q174 156 168 156 Q162 151 152 154 Z", fill=c["hair"]))
        o.append(path("M168 120 Q178 134 170 142", stroke="#D49A7C", sw=2))
    else:
        o.append(path("M76 116 C76 78 100 62 128 62 C152 62 172 76 176 104 C162 92 146 88 132 92 "
                      "Q116 96 102 112 Q92 124 90 142 C80 134 76 126 76 116 Z", fill=c["hair"]))
        o.append(ellipse(110, 138, 7, 10, c["skin"]))
        o.append(circle(110, 150, 2.5, "#B8B8C0"))
    # eye + brow
    ey = eye_y(c)
    ex_ = 154
    bmap = {"raised": -6, "worried": -2, "angry": 2, "droop": 2}
    by = 110 + bmap.get(brows if brows != "one_raised" else "raised", 0)
    if brows == "angry":
        o.append(path(f"M144 {by-3} Q152 {by-3} 160 {by+2}", stroke=ink, sw=3))
    elif brows == "worried":
        o.append(path(f"M144 {by+2} Q152 {by-3} 160 {by-4}", stroke=ink, sw=3))
    else:
        o.append(path(f"M144 {by} Q152 {by-4} 160 {by-1}", stroke=ink, sw=3))
    if eyes in ("smile",):
        o.append(path(f"M{ex_-7} {ey+3} Q{ex_} {ey-6} {ex_+6} {ey+2}", stroke=ink, sw=3.5))
    elif eyes in ("closed", "squeeze", "laugh"):
        o.append(path(f"M{ex_-7} {ey-1} Q{ex_} {ey+5} {ex_+6} {ey}", stroke=ink, sw=3.2))
    elif eyes == "wide":
        o.append(ellipse(ex_, ey, 5.5, 8, "#FFFFFF", f'stroke="{ink}" stroke-width="2"'))
        o.append(ellipse(ex_ + 2, ey, 3, 4, ink))
    elif eyes == "tired":
        o.append(path(f"M{ex_-4} {ey} A4 4 0 0 0 {ex_+4} {ey} Z", fill=ink))
        o.append(line(ex_ - 6, ey, ex_ + 6, ey, ink, 3))
    else:
        o.append(ellipse(ex_ + 1, ey, 3.6, 5.5, ink))
        o.append(circle(ex_ + 2.2, ey - 2, 1.3, "#FFFFFF"))
    if c["lash"]:
        o.append(line(ex_ - 5, ey - 4, ex_ - 9, ey - 7, ink, 2))
    if c["glasses"]:
        g = c["glasses"]
        o.append(ellipse(156, 129, 6, 14.5, "none", f'stroke="{g}" stroke-width="3"'))
        o.append(line(150, 124, 120, 122, g, 3))
    o.append(ellipse(146, 149, 7, 4, c["blush"], 'opacity="0.6"'))
    # mouth
    mm = c["mouth"]
    if c["id"] == "tomi":
        o.append('<g transform="translate(0 6)">')
    if mth in ("laugh", "grin", "big_smile"):
        o.append(path("M154 152 L166 151 Q164 158 159 158 Q155 157 154 152 Z", fill=mm))
    elif mth in ("open_o", "yawn", "small_o"):
        o.append(ellipse(160, 156, 3.5, 5, mm))
    elif mth == "frown":
        o.append(path("M152 158 Q158 152 164 157", stroke=mm, sw=3))
    elif mth in ("flat", "wobble"):
        o.append(line(152, 156, 164, 155, mm, 3))
    else:
        o.append(path("M152 153 Q158 158 165 151", stroke=mm, sw=3))
    if c["id"] == "tomi":
        o.append("</g>")
        o.append(path("M152 148 Q164 144 174 148 Q174 156 168 156 Q162 151 152 154 Z", fill=c["hair"]))
    return "\n".join(o)


def head_back(c):
    o = []
    if c["id"] == "tomi":
        o.append(f'<rect x="113" y="156" width="30" height="38" rx="8" fill="{c["skin"]}"/>')
        o.append(ellipse(74, 128, 7, 11, c["skin"]))
        o.append(ellipse(182, 128, 7, 11, c["skin"]))
        o.append(ellipse(128, 124, 54, 56, c["face"]))
        o.append(path("M74 124 C70 80 94 58 128 58 C162 58 186 80 182 124 C180 146 172 160 160 166 "
                      "Q128 160 96 166 C84 160 76 146 74 124 Z", fill=c["hair"]))
        for d in ("M84 118 L88 104", "M172 118 L168 104", "M120 70 L126 66", "M140 72 L146 68"):
            o.append(path(d, stroke=c["gray"], sw=1.8))
        return "\n".join(o)
    if c["id"] == "mori-mori":
        o.append(f'<rect x="115" y="158" width="26" height="36" rx="8" fill="{c["skin"]}"/>')
        o.append(path("M66 122 C66 70 96 50 128 50 C160 50 190 70 190 122 L192 172 C170 182 86 182 64 172 Z",
                      fill=c["hair"]))
        for d in ("M100 70 Q90 110 92 168", "M128 58 Q126 110 128 172", "M156 70 Q166 110 164 168"):
            o.append(path(d, stroke=c["hair_hi"], sw=2))
    else:
        o.append(f'<rect x="115" y="150" width="26" height="44" rx="8" fill="{c["skin"]}"/>')
        o.append(path("M78 120 C78 78 100 64 128 64 C156 64 178 78 178 120 C178 142 166 158 150 162 "
                      "Q140 156 128 158 Q116 156 106 162 C90 158 78 142 78 120 Z", fill=c["hair"]))
        o.append(path("M112 156 Q114 164 110 172", stroke=c["hair"], sw=2.5))
        o.append(path("M144 156 Q142 164 146 172", stroke=c["hair"], sw=2.5))
        o.append(circle(80, 140, 2.5, "#B8B8C0"))
        o.append(circle(176, 140, 2.5, "#B8B8C0"))
        o.append(circle(128, 62, 25, c["hair"]))
        o.append(path("M110 58 C118 46 138 46 146 58", stroke=c["hair_hi"], sw=2))
        o.append(line(104, 70, 152, 40, "#B8B8C0", 3))
        o.append(circle(154, 39, 5, "#C94F5E"))
        o.append(circle(106, 69, 3, "#C94F5E"))
        o.append(path("M100 104 Q128 90 156 104", stroke=c["hair_hi"], sw=2))
    return "\n".join(o)


def head_for_view(c, view, expr):
    if view == "front":
        return head_front(c, expr, 0)
    if view == "three-quarter":
        return head_front(c, expr, 0.6)
    if view == "side":
        return head_profile(c, expr)
    return head_back(c)


# ----------------------------------------------------------------------------
# Busts (avatar 256 space): matches the approved avatar crops
# ----------------------------------------------------------------------------

def bust_body(c, outfit):
    o = c["outfits"][outfit]
    s = o["style"]
    out = []
    if c["id"] == "mori-mori" and s == "blazer":
        out += [path("M44 256 C48 206 86 186 128 186 C170 186 208 206 212 256 Z", fill=o["jacket"]),
                path("M110 186 L128 222 L146 186 Z", fill="#FFFFFF"),
                path("M110 186 L128 222 L108 256 L92 256 L98 196 Z", fill=o["lapel"]),
                path("M146 186 L128 222 L148 256 L164 256 L158 196 Z", fill=o["lapel"])]
        out.append(strap_band((156, 186), (88, 256)))
        out.append(circle(156, 190, 4, "#C9A24A"))
        out.append(path("M90 214 C94 204 104 202 108 205 C106 214 98 219 90 214 Z", fill="#6FA77A"))
        out.append(path("M92 213 L105 206", stroke="#4E8059", sw=1.5))
    elif c["id"] == "mori-mori":
        out += [path("M44 256 C48 206 86 186 128 186 C170 186 208 206 212 256 Z", fill=o["jacket"]),
                path("M104 188 Q128 204 152 188 Q150 198 128 202 Q106 198 104 188 Z", fill=o["lapel"])]
        for x in range(60, 200, 12):
            out.append(line(x, 230, x + 2, 256, o["jacket_line"], 2, 'opacity="0.7"'))
        out.append(strap_band((156, 188), (88, 256)))
        out.append(circle(156, 191, 4, "#C9A24A"))
    elif s == "suit":
        out += [path("M40 256 C44 204 84 186 128 186 C172 186 212 204 216 256 Z", fill=o["jacket"]),
                path("M106 186 L128 230 L150 186 Z", fill="#FFFFFF"),
                path("M110 186 L124 210 L112 220 L100 192 Z", fill="#FFFFFF", extra='stroke="#C9CDD6" stroke-width="1.2"'),
                path("M146 186 L132 210 L144 220 L156 192 Z", fill="#FFFFFF", extra='stroke="#C9CDD6" stroke-width="1.2"'),
                path("M100 190 L128 236 L100 256 L84 256 L88 200 Z", fill=o["lapel"]),
                path("M156 190 L128 236 L156 256 L172 256 L168 200 Z", fill=o["lapel"]),
                path("M96 200 L120 240", stroke="#47444E", sw=2), path("M160 200 L136 240", stroke="#47444E", sw=2),
                circle(128, 246, 3, "#C9CDD6")]
    elif s == "coat":
        out += [path("M40 256 C44 204 84 186 128 186 C172 186 212 204 216 256 Z", fill=o["jacket"]),
                path("M104 186 Q128 200 152 186 L150 256 L106 256 Z", fill=o["inner"]),
                path("M104 186 Q128 202 152 186 Q150 196 128 200 Q106 196 104 186 Z", fill="#E2D8C3"),
                path("M100 190 L122 236 L106 256 L86 256 L90 200 Z", fill=o["lapel"]),
                path("M156 190 L134 236 L150 256 L170 256 L166 200 Z", fill=o["lapel"]),
                path("M96 200 L116 236", stroke=o["jacket_line"], sw=2), path("M160 200 L140 236", stroke=o["jacket_line"], sw=2),
                circle(162, 232, 4, "#1A2A2B")]
        for x in range(110, 150, 7):
            out.append(line(x, 210, x, 256, "#E2D8C3", 1.5, 'opacity="0.8"'))
    elif s == "blazer_dark":
        out += [path("M44 256 C48 206 86 186 128 186 C170 186 208 206 212 256 Z", fill=o["jacket"]),
                path("M108 186 L128 216 L148 186 Z", fill="#FFFFFF"),
                path("M112 186 L128 216 L120 228 L102 194 Z", fill="#F4F4F6", extra='stroke="#9A9AA4" stroke-width="1"'),
                path("M144 186 L128 216 L136 228 L154 194 Z", fill="#F4F4F6", extra='stroke="#9A9AA4" stroke-width="1"'),
                path("M102 190 L128 232 L98 256 L84 256 L90 200 Z", fill=o["lapel"]),
                path("M154 190 L128 232 L158 256 L172 256 L166 200 Z", fill=o["lapel"]),
                path("M96 200 L118 236", stroke="#8C8A94", sw=2),
                path("M160 200 L138 236", stroke="#8C8A94", sw=2),
                circle(128, 240, 3.5, "#B8B8C0"),
                path("M150 218 L166 218 L166 222 L150 222 Z", fill="#8C8A94")]
    else:  # tweed
        out += [path("M44 256 C48 206 86 186 128 186 C170 186 208 206 212 256 Z", fill=o["jacket"]),
                path("M44 256 C48 206 86 186 128 186 C170 186 208 206 212 256 Z", fill="url(#tweed)"),
                path("M106 186 Q128 206 150 186 L150 256 L106 256 Z", fill=o["inner"]),
                path("M104 188 Q128 210 152 188", stroke="#FFFFFF", sw=4, extra='stroke-dasharray="2 2"'),
                path("M104 190 L104 256", stroke="#FFFFFF", sw=4, extra='stroke-dasharray="2 2"'),
                path("M152 190 L152 256", stroke="#FFFFFF", sw=4, extra='stroke-dasharray="2 2"')]
        for (x, y) in ((98, 214), (98, 236), (158, 214), (158, 236)):
            out.append(circle(x, y, 4, "#F6EFE6", 'stroke="#C9A24A" stroke-width="1.2"'))
    return "\n".join(out)


TWEED_DEF = """<clipPath id="tomiface" clipPathUnits="userSpaceOnUse"><ellipse cx="128" cy="124" rx="54" ry="56"/></clipPath>
<clipPath id="tomiface34" clipPathUnits="userSpaceOnUse"><ellipse cx="130.4" cy="124" rx="51.6" ry="56"/></clipPath>
<pattern id="tweed" width="8" height="8" patternUnits="userSpaceOnUse">
<rect x="1" y="1" width="2" height="1" fill="#FFFFFF" opacity="0.7"/>
<rect x="5" y="4" width="1" height="2" fill="#C9677F"/>
<rect x="2" y="6" width="2" height="1" fill="#F6D2DB"/>
<rect x="6" y="0" width="1" height="1" fill="#8E4A5E" opacity="0.6"/>
</pattern>
<pattern id="knit" width="10" height="10" patternUnits="userSpaceOnUse">
<path d="M0 5 Q2.5 1 5 5 Q7.5 1 10 5" stroke="#8EAD86" stroke-width="1.2" fill="none" opacity="0.8"/>
</pattern>"""


def bust(c, outfit, expr, bg=True):
    o = c["outfits"][outfit]
    parts = [f'<defs>{TWEED_DEF}</defs>']
    if bg:
        parts.append(f'<rect width="256" height="256" fill="{o["bg"]}"/>')
        parts.append(circle(44 if c["id"] == "mumu" else 214, 46, 30, o["bg2"]))
    # head pieces behind the body
    if c["id"] == "mori-mori":
        parts.append(mori_hair_back())
        parts.append(f'<rect x="115" y="160" width="26" height="34" rx="8" fill="{c["skin"]}"/>')
        parts.append(bust_body(c, outfit))
        parts.append(ellipse(128, 122, 50, 56, c["face"]))
        parts.append(mori_bangs())
    elif c["id"] == "tomi":
        parts.append(f'<rect x="113" y="160" width="30" height="34" rx="8" fill="{c["skin"]}"/>')
        parts.append(bust_body(c, outfit))
        parts.append(ellipse(74, 128, 7, 11, c["skin"]))
        parts.append(ellipse(182, 128, 7, 11, c["skin"]))
        parts.append(ellipse(128, 124, 54, 56, c["face"]))
        parts.append(tomi_hair())
    else:
        parts.append(mumu_bun())
        parts.append(f'<rect x="115" y="160" width="26" height="34" rx="8" fill="{c["skin"]}"/>')
        parts.append(bust_body(c, outfit))
        parts.append(ellipse(128, 122, 50, 56, c["face"]))
        parts.append(mumu_hair_front())
        parts.append(circle(80, 140, 2.5, "#B8B8C0"))
        parts.append(circle(176, 140, 2.5, "#B8B8C0"))
    parts.append(face_features(c, expr))
    return "\n".join(parts)


# ----------------------------------------------------------------------------
# Full body (400x640 space)
# ----------------------------------------------------------------------------

L_SH, R_SH = (156, 240), (244, 240)

POSES = {
    # each arm: (elbow, hand, hand_kind, in_front)
    "stand": {"L": ((140, 318), (140, 390), "fist", True), "R": ((260, 318), (260, 390), "fist", True)},
    "wave": {"L": ((140, 318), (140, 390), "fist", True), "R": ((286, 250), (300, 178), "open", True),
             "fx": ["wave_lines"]},
    "point": {"L": ((140, 318), (140, 390), "fist", True), "R": ((290, 246), (336, 226), "point", True)},
    "coffee": {"L": ((140, 322), (178, 300), "hold", True), "R": ((254, 318), (250, 390), "fist", True),
               "prop": ("coffee", (178, 300))},
    "tea": {"L": ((140, 322), (180, 302), "hold", True), "R": ((260, 322), (222, 306), "hold", True),
            "prop": ("mug", (200, 296))},
    "present": {"L": ((140, 318), (140, 390), "fist", True), "R": ((284, 304), (330, 286), "palm", True),
                "fx": ["present_sparkle"]},
    "thinking": {"L": ((150, 330), (234, 324), "fist", True), "R": ((262, 300), (226, 214), "fist", True)},
    "cheer": {"L": ((126, 200), (120, 132), "fist", True), "R": ((274, 200), (280, 132), "fist", True),
              "fx": ["cheer_lines"]},
    "hands-on-hips": {"L": ((116, 306), (154, 362), "fist", True), "R": ((284, 306), (246, 362), "fist", True)},
    "shrug": {"L": ((122, 306), (112, 266), "palm_up", True), "R": ((278, 306), (288, 266), "palm_up", True)},
    "phone": {"L": ((150, 330), (190, 296), "hold", True), "R": ((250, 330), (210, 300), "hold", True),
              "prop": ("phone", (200, 290))},
    "clipboard": {"L": ((146, 326), (182, 330), "hold", True), "R": ((262, 300), (238, 270), "fist", True),
                  "prop": ("clipboard", (196, 320))},
    "laptop": {"L": ((146, 330), (176, 350), "hold", True), "R": ((254, 330), (224, 350), "hold", True),
               "prop": ("laptop_hold", (200, 344))},
    "hands-folded": {"L": ((168, 316), (186, 384), "fist", True), "R": ((232, 316), (214, 384), "fist", True)},
    # seated poses (legs bend, see body_front)
    "sit": {"L": ((144, 330), (172, 420), "fist", True), "R": ((256, 330), (228, 420), "fist", True),
            "seated": True},
    "sit-coffee": {"L": ((140, 322), (178, 300), "hold", True), "R": ((256, 330), (228, 420), "fist", True),
                   "prop": ("coffee", (178, 300)), "seated": True},
    "typing": {"L": ((146, 336), (180, 380), "fist", True), "R": ((254, 336), (220, 380), "fist", True),
               "prop": ("laptop", (200, 392)), "seated": True},
    "sit-wave": {"L": ((144, 330), (172, 420), "fist", True), "R": ((286, 250), (300, 178), "open", True),
                 "fx": ["wave_lines"], "seated": True},
}


def hand(c, kind, x, y, toward_x=None):
    sk = c["face"]
    o = []
    if kind in ("fist", "hold"):
        o.append(circle(x, y, 11, sk))
    elif kind == "open":
        o.append(ellipse(x, y, 11, 13, sk))
        for i, a in enumerate((-40, -15, 10, 35)):
            r = math.radians(a - 90)
            o.append(line(x + 9 * math.cos(r), y + 9 * math.sin(r), x + 17 * math.cos(r), y + 17 * math.sin(r), sk, 5.5))
        o.append(line(x - 8, y + 2, x - 15, y - 4, sk, 5.5))
    elif kind == "point":
        o.append(circle(x, y, 11, sk))
        o.append(line(x + 6, y - 3, x + 22, y - 8, sk, 7))
    elif kind == "palm":
        o.append(ellipse(x, y, 13, 9, sk))
        o.append(line(x + 6, y - 4, x + 20, y - 6, sk, 7))
    elif kind == "palm_up":
        o.append(ellipse(x, y, 13, 8, sk))
        o.append(line(x, y - 6, x + (6 if x > 200 else -6), y - 14, sk, 5.5))
    return "\n".join(o)


def arm(c, outfit, sh, el, hd, kind):
    o = c["outfits"][outfit]
    d = f"M{sh[0]} {sh[1]} L{el[0]} {el[1]} L{hd[0]} {hd[1]}"
    out = [f'<path d="{d}" stroke="{o["jacket_line"]}" stroke-width="28" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
           f'<path d="{d}" stroke="{o["jacket"]}" stroke-width="24" fill="none" stroke-linecap="round" stroke-linejoin="round"/>']
    if o["style"] == "tweed":
        out.append(f'<path d="{d}" stroke="url(#tweed)" stroke-width="24" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    if o["style"] == "sweater":
        out.append(f'<path d="{d}" stroke="url(#knit)" stroke-width="24" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="0.6"/>')
    # cuff
    ang = math.atan2(hd[1] - el[1], hd[0] - el[0])
    cx, cy = hd[0] - 10 * math.cos(ang), hd[1] - 10 * math.sin(ang)
    cuff = o["inner"] if o["style"] in ("blazer", "blazer_dark", "suit") else o["jacket_line"]
    if o["style"] == "tweed":
        cuff = "#FFFFFF"
    out.append(line(cx - 9 * math.sin(ang), cy + 9 * math.cos(ang), cx + 9 * math.sin(ang), cy - 9 * math.cos(ang),
                    cuff, 5))
    out.append(hand(c, kind, hd[0], hd[1]))
    return "\n".join(out)


def prop(kind, x, y, c=None):
    o = []
    if kind == "coffee":
        o.append(path(f"M{x-12} {y-26} L{x+12} {y-26} L{x+9} {y+14} L{x-9} {y+14} Z", fill="#FFFFFF",
                      extra='stroke="#D9CDB8" stroke-width="1.5"'))
        o.append(path(f"M{x-11.5} {y-12} L{x+11.5} {y-12} L{x+10.5} {y+2} L{x-10.5} {y+2} Z", fill="#B98A6B"))
        o.append(f'<rect x="{x-14}" y="{y-32}" width="28" height="7" rx="3" fill="#6B5A52"/>')
        o.append(circle(x - 3, y - 6, 2, "#F6EFE6"))
        o.append(circle(x - 11, y + 1, 10.5, c["face"]))
    elif kind == "mug":
        o.append(f'<rect x="{x-14}" y="{y-14}" width="28" height="30" rx="5" fill="#F6EFE6" stroke="#C9BBA3" stroke-width="1.5"/>')
        o.append(path(f"M{x+14} {y-6} Q{x+24} {y-6} {x+24} {y+2} Q{x+24} {y+10} {x+14} {y+10}", stroke="#C9BBA3", sw=4))
        o.append(path(f"M{x-6} {y-22} Q{x-10} {y-30} {x-6} {y-38}", stroke="#C9C3D3", sw=2.5))
        o.append(path(f"M{x+4} {y-22} Q{x} {y-30} {x+4} {y-38}", stroke="#C9C3D3", sw=2.5))
        o.append(path(f"M{x-6} {y+2} C{x-6} {y-4} {x+6} {y-4} {x+6} {y+2} Q{x} {y+8} {x-6} {y+2} Z", fill="#6FA77A"))
    elif kind == "phone":
        o.append(f'<rect x="{x-11}" y="{y-20}" width="22" height="38" rx="5" fill="#3A3446"/>')
        o.append(f'<rect x="{x-8}" y="{y-16}" width="16" height="28" rx="2" fill="#9CC3E6"/>')
    elif kind == "clipboard":
        o.append(f'<rect x="{x-24}" y="{y-34}" width="48" height="64" rx="4" fill="#B98A6B"/>')
        o.append(f'<rect x="{x-19}" y="{y-26}" width="38" height="52" rx="2" fill="#FFFFFF"/>')
        o.append(f'<rect x="{x-9}" y="{y-38}" width="18" height="9" rx="3" fill="#B8B8C0"/>')
        for i in range(4):
            o.append(line(x - 13, y - 16 + i * 11, x + (13 if i % 2 == 0 else 6), y - 16 + i * 11, "#C9C3D3", 3))
        o.append(path(f"M{x-14} {y+18} L{x-9} {y+23} L{x-1} {y+13}", stroke="#5FA36B", sw=3))
    elif kind == "laptop_hold":
        o.append(f'<rect x="{x-40}" y="{y-34}" width="80" height="52" rx="5" fill="#B8BDC8"/>')
        o.append(circle(x, y - 8, 6, "#D9DDE5"))
    elif kind == "laptop":  # on a desk, lid facing the viewer
        o.append(f'<rect x="{x-48}" y="{y-58}" width="96" height="60" rx="5" fill="#B8BDC8"/>')
        o.append(f'<rect x="{x-58}" y="{y+2}" width="116" height="7" rx="3" fill="#9EA4B0"/>')
        o.append(circle(x, y - 28, 7, "#D9DDE5"))
    return "\n".join(o)


def legs_front(c, outfit, seated=False, view="front"):
    o = c["outfits"][outfit]
    out = []
    pants = o["pants"]
    sh, shi = o["shoe"], o["shoe_hi"]
    if seated:
        # thighs come toward the viewer (a lap with two knees), shins drop
        if pants == "skirt":
            out.append(line(172, 450, 170, 548, o["legs"], 19))
            out.append(line(228, 450, 230, 548, o["legs"], 19))
            out.append(path("M144 384 Q200 396 256 384 L266 440 Q262 462 236 462 Q200 470 164 462 "
                            "Q138 462 134 440 Z", fill=o["bottom"]))
            for x in (160, 184, 216, 240):
                out.append(line(x, 400, x + (x - 200) * 0.12, 462, o["bottom_line"], 2))
        else:
            w = 34 if pants == "wide" else 30
            out.append(f'<path d="M174 436 L172 548" stroke="{o["bottom"]}" stroke-width="{w}" stroke-linecap="round"/>')
            out.append(f'<path d="M226 436 L228 548" stroke="{o["bottom"]}" stroke-width="{w}" stroke-linecap="round"/>')
            out.append(path("M146 384 Q200 396 254 384 L256 426 Q256 446 230 446 Q214 446 200 438 "
                            "Q186 446 170 446 Q144 446 144 426 Z", fill=o["bottom"]))
            out.append(path("M150 430 Q170 440 196 434", stroke=o["bottom_line"], sw=2))
            out.append(path("M250 430 Q230 440 204 434", stroke=o["bottom_line"], sw=2))
            out.append(line(200, 398, 200, 436, o["bottom_line"], 2))
        out.append(ellipse(168, 560, 22, 10, sh))
        out.append(ellipse(232, 560, 22, 10, sh))
        out.append(ellipse(168, 556, 12, 4, shi, 'opacity="0.7"'))
        out.append(ellipse(232, 556, 12, 4, shi, 'opacity="0.7"'))
        return "\n".join(out)
    if pants == "skirt":
        out.append(line(178, 500, 178, 586, o["legs"], 19))
        out.append(line(222, 500, 222, 586, o["legs"], 19))
        out.append(path("M146 390 Q200 402 254 390 L274 520 Q200 534 126 520 Z", fill=o["bottom"]))
        for x in (150, 172, 200, 228, 250):
            out.append(line(x + (x - 200) * 0.02, 410, x + (x - 200) * 0.4, 524, o["bottom_line"], 2))
        out.append(ellipse(176, 594, 19, 9, sh))
        out.append(ellipse(224, 594, 19, 9, sh))
        out.append(line(166, 588, 186, 588, sh, 3))
        out.append(line(214, 588, 234, 588, sh, 3))
    elif pants == "wide":
        out.append(path("M146 390 Q200 402 254 390 L262 586 L208 586 L200 450 L192 586 L138 586 Z", fill=o["bottom"]))
        out.append(line(200, 404, 200, 452, o["bottom_line"], 2))
        out.append(line(166, 430, 160, 584, o["bottom_line"], 1.5, 'opacity="0.6"'))
        out.append(line(234, 430, 240, 584, o["bottom_line"], 1.5, 'opacity="0.6"'))
        out.append(ellipse(168, 594, 24, 10, sh))
        out.append(ellipse(232, 594, 24, 10, sh))
        out.append(ellipse(168, 590, 14, 4, shi, 'opacity="0.7"'))
        out.append(ellipse(232, 590, 14, 4, shi, 'opacity="0.7"'))
    else:  # slim
        out.append(path("M146 390 Q200 402 254 390 L248 584 L208 584 L200 452 L192 584 L152 584 Z", fill=o["bottom"]))
        out.append(line(200, 404, 200, 454, o["bottom_line"], 2))
        out.append(ellipse(170, 594, 23, 10, sh))
        out.append(ellipse(230, 594, 23, 10, sh))
        out.append(ellipse(170, 590, 13, 4, shi, 'opacity="0.7"'))
        out.append(ellipse(230, 590, 13, 4, shi, 'opacity="0.7"'))
    return "\n".join(out)


TORSO = "M150 240 C150 226 168 218 200 218 C232 218 250 226 250 240 L256 394 Q200 406 144 394 Z"


def torso_front(c, outfit):
    o = c["outfits"][outfit]
    s = o["style"]
    out = [path(TORSO, fill=o["jacket"])]
    if s == "blazer":
        out += [path("M186 219 L200 260 L214 219 Z", fill=o["inner"]),
                path("M186 219 L200 260 L186 306 L170 304 L176 228 Z", fill=o["lapel"]),
                path("M214 219 L200 260 L214 306 L230 304 L224 228 Z", fill=o["lapel"]),
                line(200, 262, 202, 398, o["jacket_line"], 2),
                circle(206, 322, 3.5, o["lapel"]), circle(206, 352, 3.5, o["lapel"]),
                line(160, 352, 182, 352, o["jacket_line"], 2), line(220, 352, 242, 352, o["jacket_line"], 2)]
        # leaf pin
        out.append(path("M172 262 C176 252 186 250 190 253 C188 262 180 267 172 262 Z", fill="#6FA77A"))
        out.append(path("M174 261 L187 254", stroke="#4E8059", sw=1.5))
    elif s == "sweater":
        out.append(path(TORSO, fill="url(#knit)", extra='opacity="0.6"'))
        out.append(path("M182 220 Q200 236 218 220 Q216 230 200 234 Q184 230 182 220 Z", fill=o["lapel"]))
        out.append(path("M146 380 Q200 392 254 380 L256 394 Q200 406 144 394 Z", fill=o["lapel"]))
        for x in range(150, 256, 8):
            out.append(line(x, 384, x, 398, o["jacket_line"], 1.5))
        # little leaf on the sweater
        out.append(path("M218 270 C222 260 232 258 236 261 C234 270 226 275 218 270 Z", fill="#4E8059"))
    elif s == "blazer_dark":
        out += [path("M184 219 L200 254 L216 219 Z", fill="#FFFFFF"),
                path("M188 219 L200 254 L194 266 L178 226 Z", fill="#F4F4F6", extra='stroke="#9A9AA4" stroke-width="1"'),
                path("M212 219 L200 254 L206 266 L222 226 Z", fill="#F4F4F6", extra='stroke="#9A9AA4" stroke-width="1"'),
                path("M178 224 L200 272 L184 316 L168 314 L172 232 Z", fill=o["lapel"]),
                path("M222 224 L200 272 L216 316 L232 314 L228 232 Z", fill=o["lapel"]),
                line(174 , 236, 194, 274, "#8C8A94", 2), line(226, 236, 206, 274, "#8C8A94", 2),
                line(200, 272, 200, 398, "#4A4652", 2),
                circle(204, 300, 3.5, "#B8B8C0"), circle(204, 334, 3.5, "#B8B8C0"),
                path("M218 268 L234 268 L234 272 L218 272 Z", fill="#8C8A94")]
    elif s == "suit":
        out += [path("M182 219 L200 270 L218 219 Z", fill="#FFFFFF"),
                path("M186 219 L196 244 L186 250 L176 224 Z", fill="#FFFFFF", extra='stroke="#C9CDD6" stroke-width="1.2"'),
                path("M214 219 L204 244 L214 250 L224 224 Z", fill="#FFFFFF", extra='stroke="#C9CDD6" stroke-width="1.2"'),
                path("M176 224 L200 280 L186 318 L168 316 L172 232 Z", fill=o["lapel"]),
                path("M224 224 L200 280 L214 318 L232 316 L228 232 Z", fill=o["lapel"]),
                line(172, 236, 194, 280, o["jacket_line"], 2), line(228, 236, 206, 280, o["jacket_line"], 2),
                line(200, 282, 200, 398, o["jacket_line"], 2),
                circle(204, 330, 3.5, "#3A3740"), line(158, 356, 182, 356, o["jacket_line"], 2),
                line(218, 356, 242, 356, o["jacket_line"], 2), line(220, 260, 238, 260, o["jacket_line"], 2)]
    elif s == "coat":
        out += [path("M146 390 Q200 402 254 390 L258 452 Q200 462 142 452 Z", fill=o["jacket"]),
                path("M182 220 Q200 236 218 220 L216 262 L184 262 Z", fill=o["inner"]),
                path("M182 220 Q200 238 218 220 Q216 230 200 234 Q184 230 182 220 Z", fill="#E2D8C3"),
                path("M178 224 L198 268 L186 300 L168 298 L172 232 Z", fill=o["lapel"]),
                path("M222 224 L202 268 L214 300 L232 298 L228 232 Z", fill=o["lapel"]),
                line(200, 268, 202, 458, o["jacket_line"], 2.5),
                circle(210, 300, 4.5, "#1A2A2B"), circle(210, 344, 4.5, "#1A2A2B"), circle(210, 388, 4.5, "#1A2A2B"),
                line(158, 380, 180, 380, o["jacket_line"], 2.5), line(220, 380, 242, 380, o["jacket_line"], 2.5)]
        for x in range(188, 214, 6):
            out.append(line(x, 236, x, 262, "#E2D8C3", 1.4))
    else:  # tweed
        out.append(path(TORSO, fill="url(#tweed)"))
        out += [path("M180 220 Q200 244 220 220 L222 398 L178 398 Z", fill=o["inner"]),
                path("M178 222 Q200 248 222 222", stroke="#FFFFFF", sw=4, extra='stroke-dasharray="2 2"'),
                path("M178 226 L176 398", stroke="#FFFFFF", sw=4, extra='stroke-dasharray="2 2"'),
                path("M222 226 L224 398", stroke="#FFFFFF", sw=4, extra='stroke-dasharray="2 2"'),
                path("M146 390 Q200 402 254 390", stroke="#FFFFFF", sw=4, extra='stroke-dasharray="2 2"')]
        for (x, y) in ((166, 292), (166, 344), (234, 292), (234, 344)):
            out.append(circle(x, y, 4.5, "#F6EFE6", 'stroke="#C9A24A" stroke-width="1.4"'))
        out.append(path("M154 360 L172 360", stroke="#FFFFFF", sw=3, extra='stroke-dasharray="2 2"'))
        out.append(path("M228 360 L246 360", stroke="#FFFFFF", sw=3, extra='stroke-dasharray="2 2"'))
    return "\n".join(out)


def strap_and_bag_front(c, outfit, back=False):
    o = c["outfits"][outfit]
    if not o["strap"]:
        return ""
    out = []
    if back:
        out.append(strap_band((170, 222), (230, 370)))
        out.append(bag(230, 378))
    else:
        out.append(strap_band((230, 222), (170, 370)))
        out.append(circle(228, 228, 4, "#C9A24A"))
        out.append(bag(170, 378))
    return "\n".join(out)


def bag(x, y):
    return "\n".join([
        f'<rect x="{x-22}" y="{y-14}" width="44" height="32" rx="7" fill="#B98A6B"/>',
        path(f"M{x-22} {y-8} Q{x-22} {y-14} {x-15} {y-14} L{x+15} {y-14} Q{x+22} {y-14} {x+22} {y-8} L{x+22} {y+2} Q{x} {y+10} {x-22} {y+2} Z",
             fill="#9E7258"),
        circle(x, y + 3, 3.5, "#C9A24A"),
    ])


def body_front(c, outfit, pose, view="front"):
    P = POSES[pose]
    seated = P.get("seated", False)
    behind, front = [], []
    for side, sh in (("L", L_SH), ("R", R_SH)):
        el, hd, kind, infront = P[side]
        a = arm(c, outfit, sh, el, hd, kind)
        (front if infront else behind).append(a)
    body = [legs_front(c, outfit, seated), torso_front(c, outfit)]
    return "\n".join(behind), "\n".join(body), "\n".join(front), P


def fx(names, c):
    o = []
    for n in names:
        if n == "wave_lines":
            o += [path("M318 156 Q328 168 324 182", stroke="#A9A3B6", sw=3),
                  path("M330 148 Q344 166 338 186", stroke="#A9A3B6", sw=3)]
        elif n == "cheer_lines":
            o += [line(100, 112, 90, 100, "#F2C14E", 4), line(120, 104, 118, 88, "#F2C14E", 4),
                  line(300, 112, 310, 100, "#F2C14E", 4), line(280, 104, 282, 88, "#F2C14E", 4)]
        elif n == "present_sparkle":
            for (x, y, r) in ((352, 262, 9), (370, 288, 6), (346, 302, 5)):
                o.append(path(f"M{x} {y-r} Q{x} {y} {x+r} {y} Q{x} {y} {x} {y+r} Q{x} {y} {x-r} {y} Q{x} {y} {x} {y-r} Z",
                              fill="#F2C14E"))
    return "\n".join(o)


def figure(c, outfit="work", view="front", pose="stand", expr="happy"):
    """A full-body figure as SVG markup in 400x640 space (no <svg> wrapper)."""
    out = []
    headg = head_for_view(c, view, expr)
    k = BUILD.get(c["id"])
    if k:
        headg = f'<g transform="translate(128 0) scale({1/k:.4f} 1) translate(-128 0)">{headg}</g>'
    if view == "front":
        behind, body, front, P = body_front(c, outfit, pose)
        out.append(behind)
        if c["id"] == "mori-mori":
            out.append(f'<g transform="translate(72 28)">{mori_hair_back()}</g>')
        out.append(body)
        out.append(strap_and_bag_front(c, outfit))
        out.append(f'<g transform="translate(72 28)">{headg}</g>')
        out.append(front)
        if P.get("prop"):
            out.append(prop(P["prop"][0], *P["prop"][1], c=c))
            if P["prop"][0] in ("phone", "clipboard", "laptop_hold"):
                # fingers wrap over the prop
                for side in ("L", "R"):
                    el, hd, kind, _ = P[side]
                    if kind == "hold":
                        out.append(circle(hd[0], hd[1], 10, c["face"]))
        out.append(fx(P.get("fx", []), c))
        # Mori's hair over the head group handled in head_front; nothing else here
    elif view == "three-quarter":
        out.append(body_three_quarter(c, outfit, headg))
    elif view == "side":
        out.append(body_side(c, outfit, headg))
    else:
        out.append(body_back(c, outfit, headg))
    res = "\n".join(x for x in out if x)
    if k:
        res = f'<g transform="translate(200 0) scale({k} 1) translate(-200 0)">{res}</g>'
    return res


def body_three_quarter(c, outfit, headg):
    o = c["outfits"][outfit]
    out = []
    # far arm (viewer right) behind the torso
    out.append(arm(c, outfit, (244, 242), (256, 318), (252, 388), "fist"))
    if c["id"] == "mori-mori":
        out.append('<g transform="translate(72 28)">' +
                   path("M66 122 C66 70 96 50 126 50 C158 50 184 70 184 120 L186 172 C174 180 160 178 152 170 "
                        "L104 170 C94 180 76 182 62 172 Z", fill=c["hair"]) + "</g>")
    legs = legs_front(c, outfit)
    out.append(f'<g transform="translate(200 0) scale(0.94 1) translate(-196 0)">{legs}</g>')
    tor = torso_front(c, outfit)
    out.append(f'<g transform="translate(212 0) scale(0.86 1) translate(-200 0)">{tor}</g>')
    if o["strap"]:
        out.append(strap_band((238, 222), (176, 370)))
        out.append(circle(236, 228, 4, "#C9A24A"))
        out.append(bag(176, 378))
    out.append(f'<g transform="translate(72 28)">{headg}</g>')
    out.append(arm(c, outfit, (168, 240), (152, 318), (150, 390), "fist"))
    return "\n".join(out)


def body_side(c, outfit, headg):
    o = c["outfits"][outfit]
    out = []
    sh, shi = o["shoe"], o["shoe_hi"]
    pants = o["pants"]
    # legs
    if pants == "skirt":
        out.append(line(196, 500, 194, 586, o["legs"], 19))
        out.append(line(212, 500, 214, 586, o["legs"], 19))
        out.append(ellipse(202, 594, 20, 9, sh))
        out.append(ellipse(222, 595, 22, 9, sh))
        out.append(path("M170 390 L236 390 L250 522 Q206 532 160 522 Z", fill=o["bottom"]))
        for x in (180, 200, 222):
            out.append(line(x, 404, x - 4 + (x - 200) * 0.3, 524, o["bottom_line"], 2))
    else:
        w = 36 if pants == "wide" else 30
        out.append(f'<path d="M196 400 L192 586" stroke="{o["bottom_line"]}" stroke-width="{w}" stroke-linecap="round"/>')
        out.append(f'<path d="M208 400 L214 586" stroke="{o["bottom"]}" stroke-width="{w}" stroke-linecap="round"/>')
        out.append(path("M172 390 L234 390 L230 430 L176 430 Z", fill=o["bottom"]))
        out.append(ellipse(200, 594, 24, 10, sh))
        out.append(ellipse(224, 596, 26, 10, sh))
        out.append(ellipse(228, 592, 14, 4, shi, 'opacity="0.7"'))
    # torso (facing right)
    tor = "M176 238 C176 224 188 218 204 218 C222 218 230 228 232 244 L238 394 Q204 404 168 394 Z"
    if c["id"] == "mori-mori":
        out.append('<g transform="translate(72 28)">' +
                   path("M76 120 C72 74 98 52 128 52 C160 52 178 74 178 104 L150 104 L132 118 L134 176 "
                        "C116 182 92 182 72 174 Z", fill=c["hair"]) + "</g>")
    out.append(path(tor, fill=o["jacket"]))
    if o["style"] == "tweed":
        out.append(path(tor, fill="url(#tweed)"))
        out.append(path("M218 222 Q230 236 230 250 L236 396 L222 398 Z", fill=o["inner"]))
        out.append(path("M218 226 L222 398", stroke="#FFFFFF", sw=4, extra='stroke-dasharray="2 2"'))
    elif o["style"] == "sweater":
        out.append(path(tor, fill="url(#knit)", extra='opacity="0.6"'))
        out.append(path("M170 382 L236 382 L238 394 Q204 404 168 394 Z", fill=o["lapel"]))
    elif o["style"] == "coat":
        out.append(path("M168 392 L238 392 L242 454 Q204 462 164 454 Z", fill=o["jacket"]))
        out.append(path("M214 220 Q224 226 228 236 L222 246 L210 228 Z", fill=o["inner"]))
        out.append(path("M212 224 L226 256 L232 300 L222 300 L208 252 Z", fill=o["lapel"]))
        out.append(line(232, 300, 240, 456, o["jacket_line"], 2.5))
    elif o["style"] == "blazer":
        out.append(path("M214 220 L230 240 L222 250 Z", fill="#FFFFFF"))
        out.append(path("M214 222 L226 252 L232 300 L222 300 L210 250 Z", fill=o["lapel"]))
        out.append(line(230, 300, 236, 396, o["jacket_line"], 2))
    else:
        out.append(path("M214 220 L230 240 L222 252 Z", fill="#FFFFFF"))
        out.append(path("M212 222 L226 256 L232 312 L220 312 L208 252 Z", fill=o["lapel"]))
        out.append(line(232, 312, 236, 396, "#4A4652", 2))
    if o["strap"]:
        out.append(strap_band((206, 220), (214, 366), 11))
        out.append(bag(214, 372))
    out.append(f'<g transform="translate(72 28)">{headg}</g>')
    out.append(arm(c, outfit, (200, 242), (196, 318), (204, 388), "fist"))
    return "\n".join(out)


def body_back(c, outfit, headg):
    o = c["outfits"][outfit]
    out = []
    legs = legs_front(c, outfit)
    out.append(legs)
    out.append(path(TORSO, fill=o["jacket"]))
    if o["style"] == "coat":
        out.append(path("M146 390 Q200 402 254 390 L258 452 Q200 462 142 452 Z", fill=o["jacket"]))
        out.append(line(200, 232, 200, 458, o["jacket_line"], 2.5))
        out.append(path("M180 220 Q200 228 220 220 L218 232 Q200 238 182 232 Z", fill=o["lapel"]))
    elif o["style"] == "tweed":
        out.append(path(TORSO, fill="url(#tweed)"))
        out.append(path("M146 390 Q200 402 254 390", stroke="#FFFFFF", sw=4, extra='stroke-dasharray="2 2"'))
    elif o["style"] == "sweater":
        out.append(path(TORSO, fill="url(#knit)", extra='opacity="0.6"'))
        out.append(path("M146 380 Q200 392 254 380 L256 394 Q200 406 144 394 Z", fill=o["lapel"]))
    else:
        out.append(line(200, 230, 200, 398, o["jacket_line"], 2))
        out.append(path("M180 220 Q200 228 220 220 L218 232 Q200 238 182 232 Z", fill=o["lapel"]))
    out.append(strap_and_bag_front(c, outfit, back=True))
    out.append(f'<g transform="translate(72 28)">{headg}</g>')
    out.append(arm(c, outfit, L_SH, (146, 318), (150, 390), "fist"))
    out.append(arm(c, outfit, R_SH, (254, 318), (250, 390), "fist"))
    return "\n".join(out)


# ----------------------------------------------------------------------------
# Wrappers
# ----------------------------------------------------------------------------

def svg_doc(w, h, inner, comment=""):
    cm = f"<!-- {comment} -->\n" if comment else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n{cm}'
            f'<defs>{TWEED_DEF}</defs>\n{inner}\n</svg>\n')


def figure_svg(c, outfit, view, pose, expr):
    return svg_doc(400, 640, figure(c, outfit, view, pose, expr),
                   f"{c['name']} ({c['work_name']}), {outfit}, {view}, {pose}, {expr}. Twin Star Codes character kit.")


def bust_svg(c, outfit, expr, bg=True):
    return svg_doc(256, 256, bust(c, outfit, expr, bg),
                   f"{c['name']} ({c['work_name']}) bust, {outfit}, {expr}. Twin Star Codes character kit.")
