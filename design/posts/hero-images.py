"""Hero images for every published blog post, drawn from the character kits.

    pip install cairosvg pillow
    python3 design/posts/hero-images.py            # all of them
    python3 design/posts/hero-images.py true-start # just one

Writes an SVG source per post next to this file and a 1200 x 675 JPG to
public/images/posts/<slug>-hero.jpg.

Thomas's solo posts show Tomi on his own: the weekend look (dark teal coat) at
home and in cafes, the office look ("the professional salary man") at work and
in the library. The two team posts from Dec 15 show all three of us.
Every scene is a generic, original place. Moods stay light, even when the post
is about a build that won't build.
"""
import io
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "design", "characters", "tools"))

import scenes  # noqa: E402
from compose import compose, FIG_Y  # noqa: E402
from rig import CHARS  # noqa: E402
from scenes import W, H, r, p, c, e, ln, window, books, plant, pendant, chair, floor_planks, scene_layers  # noqa: E402

OUT_JPG = os.path.join(ROOT, "public", "images", "posts")
SANS = "font-family=\"Inter, 'Helvetica Neue', Arial, 'DejaVu Sans', sans-serif\""
MONO = "font-family=\"'JetBrains Mono', 'DejaVu Sans Mono', monospace\""
INK = "#3A3446"


# ---------------------------------------------------------------- a library scene

def library():
    """A sunny reading room: arched windows, tall shelves, a long table with green lamps."""
    o = [r(0, 0, W, H, "#F4EADB")]
    # tall shelves left and right
    for (x0, x1) in ((0, 360), (1240, 1600)):
        o.append(r(x0, 40, x1 - x0, 620, "#8C6A55"))
        for i, yy in enumerate(range(60, 640, 116)):
            o.append(r(x0 + 16, yy, x1 - x0 - 32, 100, "#6B5244"))
            o.append(books(x0 + 24, yy + 10, x1 - x0 - 48, 88, 300 + i + x0))
            o.append(r(x0 + 10, yy + 100, x1 - x0 - 20, 14, "#9E7258"))
    # three arched windows with sun
    for i, x in enumerate((430, 690, 950)):
        w, h = 220, 400
        o.append(f'<defs><linearGradient id="lsky{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFE0F2"/>'
                 f'<stop offset="1" stop-color="#FFF6E0"/></linearGradient></defs>')
        o.append(p(f"M{x - 14} {120 + h + 14} L{x - 14} 220 A{w / 2 + 14} {w / 2 + 14} 0 0 1 {x + w + 14} 220 "
                   f"L{x + w + 14} {120 + h + 14} Z", fill="#FFFFFF"))
        o.append(p(f"M{x} {120 + h} L{x} 220 A{w / 2} {w / 2} 0 0 1 {x + w} 220 L{x + w} {120 + h} Z",
                   fill=f"url(#lsky{i})"))
        if i == 1:
            o.append(c(x + w / 2, 230, 46, "#FFE08A", 'opacity="0.9"'))
        o.append(r(x + w / 2 - 4, 110, 8, h + 10, "#FFFFFF"))
        o.append(r(x, 330, w, 8, "#FFFFFF"))
        o.append(r(x - 24, 120 + h + 10, w + 48, 14, "#FFFFFF", 4))
    # sunbeams on the floor
    o.append(r(0, 640, W, H - 640, "#D9B48F"))
    for yy in range(680, H, 56):
        o.append(ln(0, yy, W, yy, "#C9A27E", 2))
    for x in (430, 690, 950):
        o.append(p(f"M{x} 640 L{x + 220} 640 L{x + 330} 900 L{x + 80} 900 Z", fill="#FFF3C9", extra='opacity="0.35"'))
    o.append(plant(1180, 640, 0.8, "#F6EFE6"))
    front = len(o)
    # long reading table with two green banker's lamps
    o.append(r(300, 640, 1000, 32, "#B07A4F", 8))
    o.append(r(320, 672, 960, 18, "#9E7258"))
    o += [r(340, 690, 26, 210, "#8C6A55"), r(1234, 690, 26, 210, "#8C6A55")]
    for x in (450, 1150):
        o.append(r(x - 4, 590, 8, 50, "#C9A24E"))
        o.append(e(x, 640, 28, 6, "#C9A24E"))
        o.append(p(f"M{x - 54} 600 Q{x} 556 {x + 54} 600 Z", fill="#4E8059"))
        o.append(e(x, 604, 40, 6, "#FFF3C9", 'opacity="0.9"'))
    o.append(books(560, 600, 90, 40, 91))
    o.append(r(1000, 628, 90, 12, "#F6EFE6", 2, 'transform="rotate(-3 1045 634)"'))
    return o, {"floor": 860, "seat": 712, "desk": 640, "front": front}


scenes.SCENES["library"] = (library, "Sunny reading room with arched windows and a long table")


# ---------------------------------------------------------------- helpers

def add(svg, *parts):
    return svg.replace("</svg>", "\n".join(x for x in parts if x) + "\n</svg>")


def to_scene(spec, anchors, fx, fy):
    """Map a point in figure space (400 x 640) to scene pixels, as compose.place does."""
    s = spec.get("scale", 1.0)
    anchor = spec.get("anchor", "floor")
    ay = spec.get("y", anchors.get(anchor) or anchors["floor"])
    tx, ty = spec["x"] - 200 * s, ay - FIG_Y[anchor] * s
    if spec.get("flip"):
        return tx + (400 - fx) * s, ty + fy * s
    return tx + fx * s, ty + fy * s


def text(x, y, s, size=28, fill=INK, anchor="middle", weight="bold", font=SANS, extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" {font} fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="{weight}" {extra}>{s}</text>')


def card(x, y, w, h, fill="#FFFFFF", rx=18, stroke="#E3D6C4", shadow=True):
    o = []
    if shadow:
        o.append(r(x + 6, y + 8, w, h, "#000000", rx, 'opacity="0.10"'))
    o.append(r(x, y, w, h, fill, rx, f'stroke="{stroke}" stroke-width="3"'))
    return "\n".join(o)


def bubble(x, y, w, h, tail_x, tail_y, fill="#FFFFFF", stroke="#E3D6C4"):
    """A rounded speech bubble with a pointed tail toward (tail_x, tail_y)."""
    bx = min(max(tail_x, x + 40), x + w - 40)
    by = y + h if tail_y > y + h else y
    return "\n".join([
        r(x + 5, y + 7, w, h, "#000000", 26, 'opacity="0.08"'),
        p(f"M{bx - 22} {by} L{tail_x} {tail_y} L{bx + 22} {by} Z", fill=fill, stroke=stroke, sw=3),
        r(x, y, w, h, fill, 26, f'stroke="{stroke}" stroke-width="3"'),
        p(f"M{bx - 20} {by + (-2 if by == y + h else 2)} L{bx + 20} {by + (-2 if by == y + h else 2)}", stroke=fill, sw=6),
    ])


def thought(x, y, w, h, toward):
    """A cloud-shaped thought bubble with three little puffs trailing to `toward`."""
    tx, ty = toward
    o = [f'<g opacity="0.97">']
    for (dx, dy, rr) in ((0.18, 0.3, 0.32), (0.45, 0.18, 0.38), (0.75, 0.3, 0.32), (0.3, 0.7, 0.32),
                         (0.65, 0.72, 0.34), (0.9, 0.55, 0.26), (0.08, 0.6, 0.24)):
        o.append(c(x + w * dx, y + h * dy, min(w, h) * rr + 30, "#FFFFFF"))
    o.append(r(x + w * 0.1, y + h * 0.25, w * 0.8, h * 0.5, "#FFFFFF", 30))
    for i, k in enumerate((0.25, 0.55, 0.8)):
        px = x + w * 0.2 + (tx - x - w * 0.2) * k
        py = y + h + (ty - y - h) * k
        o.append(c(px, py, 18 - i * 5, "#FFFFFF"))
    o.append("</g>")
    return "\n".join(o)


def sparkle(x, y, s=1.0, col="#F2C14E"):
    return p(f"M{x} {y - 18 * s} Q{x + 3 * s} {y - 3 * s} {x + 18 * s} {y} Q{x + 3 * s} {y + 3 * s} {x} {y + 18 * s} "
             f"Q{x - 3 * s} {y + 3 * s} {x - 18 * s} {y} Q{x - 3 * s} {y - 3 * s} {x} {y - 18 * s} Z", fill=col)


def heart(x, y, s=1.0, col="#E88BA6"):
    return p(f"M{x} {y + 14 * s} C{x - 30 * s} {y - 6 * s} {x - 14 * s} {y - 26 * s} {x} {y - 10 * s} "
             f"C{x + 14 * s} {y - 26 * s} {x + 30 * s} {y - 6 * s} {x} {y + 14 * s} Z", fill=col)


def check(x, y, s=1.0, col="#5FA36B", bg="#E4F0DF"):
    return c(x, y, 22 * s, bg) + p(f"M{x - 10 * s} {y} L{x - 3 * s} {y + 8 * s} L{x + 11 * s} {y - 9 * s}",
                                   stroke=col, sw=5 * s)


def duck(x, y, s=1.0):
    """A rubber duck sitting at (x, y) on a surface."""
    o = [f'<g transform="translate({x} {y}) scale({s})">',
         e(0, -2, 52, 8, "#000000", 'opacity="0.10"'),
         p("M-46 -30 Q-50 -2 -10 0 L34 0 Q56 -2 52 -30 Q46 -52 10 -50 Q-30 -56 -46 -30 Z", fill="#FFD54A"),
         p("M-40 -34 Q-60 -44 -54 -18 Q-46 -28 -40 -34 Z", fill="#FFC21F"),
         c(18, -66, 30, "#FFD54A"),
         p("M40 -64 Q66 -66 64 -56 Q60 -48 40 -52 Z", fill="#F49A3B"),
         c(24, -72, 5, INK), c(26, -74, 1.8, "#FFFFFF"),
         e(10, -58, 7, 4, "#F29E98", 'opacity="0.7"'),
         p("M-14 -28 Q4 -18 22 -30", stroke="#FFC21F", sw=5),
         "</g>"]
    return "\n".join(o)


def folder(x, y, w, h, col, label=None):
    o = [p(f"M{x} {y + 10} L{x} {y + h} L{x + w} {y + h} L{x + w} {y + 18} L{x + w * 0.45} {y + 18} "
           f"L{x + w * 0.36} {y} L{x + 8} {y} Q{x} {y} {x} {y + 10} Z", fill=col)]
    if label:
        o.append(text(x + w + 16, y + h - 8, label, 30, INK, "start", "bold", MONO))
    return "\n".join(o)


def envelope(x, y, s=1.0, col="#FFFFFF", flap="#E3D6C4", rot=0, dot="#E88BA6"):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            + r(-40, -26, 80, 52, col, 8, f'stroke="{flap}" stroke-width="3"')
            + p("M-38 -22 L0 6 L38 -22", stroke=flap, sw=3)
            + c(26, 14, 7, dot) + "</g>")


def dashed(d, col="#7A86B8", sw=6, dash="2 16"):
    return p(d, stroke=col, sw=sw, extra=f'stroke-dasharray="{dash}"')


def glow(x, y, rx, ry, col="#FFF3C9", op=0.5):
    return e(x, y, rx, ry, col, f'opacity="{op}"')


# ---------------------------------------------------------------- the posts

def typescript_x_markdown():
    """May 30: TypeScript in MDX won't build. Tomi nods off at the desk, dreaming they get along."""
    sc = "home-office-night"
    spec = dict(char="tomi", outfit="weekend", pose="typing", expr="sleepy", x=760, anchor="desk")
    svg = compose(sc, [spec], "Using TypeScript in MDX")
    o = [thought(980, 150, 440, 250, (850, 400)),
         card(1040, 210, 140, 110, "#4A78B5", 22, "#3B66A0"), text(1110, 285, "TS", 56, "#FFFFFF"),
         card(1240, 210, 140, 110, "#F6EFE6", 22, "#D9CDB8"), text(1310, 285, "MD", 56, INK),
         heart(1210, 250, 1.3),
         sparkle(1200, 190, 0.8), sparkle(1400, 340, 0.6, "#E88BA6"),
         text(930, 350, "z", 42, "#B9C4E8", "middle", "bold"), text(960, 310, "z", 54, "#B9C4E8", "middle", "bold")]
    return add(svg, *o)


def ssh_reverse_tunnel():
    """May 31: the cafe's network closes the ports. A dotted tunnel loops out to the PC at home."""
    sc = "coffee-shop"
    a = scene_layers(sc)[2]
    spec = dict(char="tomi", outfit="weekend", pose="typing", expr="confused", x=800, anchor="desk")
    svg = compose(sc, [spec], "Gotta learn Reverse SSH tunnel")
    lx, ly = to_scene(spec, a, 200, 392)
    o = [  # closed-port badge over the laptop
        card(lx - 170, ly - 330, 130, 96, "#FFFFFF", 22),
        p(f"M{lx - 135} {ly - 290} Q{lx - 105} {ly - 316} {lx - 75} {ly - 290}", stroke="#7A86B8", sw=6),
        p(f"M{lx - 124} {ly - 278} Q{lx - 105} {ly - 294} {lx - 86} {ly - 278}", stroke="#7A86B8", sw=6),
        c(lx - 105, ly - 264, 6, "#7A86B8"),
        r(lx - 72, ly - 276, 26, 22, "#D9534F", 4), p(f"M{lx - 67} {ly - 276} L{lx - 67} {ly - 284} "
                                                      f"Q{lx - 59} {ly - 294} {lx - 51} {ly - 284} L{lx - 51} {ly - 276}",
                                                      stroke="#D9534F", sw=4),
        # the tunnel
        dashed(f"M{lx + 60} {ly - 40} C{lx + 260} {ly - 120} {lx + 180} {ly - 520} {lx + 520} {ly - 430}",
               "#5FA36B", 7, "3 18"),
        # home PC in a little house
        card(1420, 120, 150, 140, "#FFF7EE", 20, "#E3D6C4"),
        p("M1430 160 L1495 108 L1560 160 Z", fill="#E88BA6"),
        r(1448, 170, 94, 64, INK, 8), r(1456, 178, 78, 48, "#7FC8A9", 4),
        r(1486, 234, 18, 14, INK), heart(1495, 196, 0.6, "#FFFFFF"),
        sparkle(1395, 120, 0.7)]
    return add(svg, *o)


def true_start():
    """Jun 09: the rubber duck method. Tomi explains the plan to a duck and finds the true start."""
    sc = "office-desk"
    spec = dict(char="tomi", outfit="weekend", pose="present", expr="idea", x=520)
    svg = compose(sc, [spec], "The True Start")
    o = [duck(820, 602, 1.3),
         bubble(700, 330, 200, 100, 800, 500), text(800, 396, "quack?", 40, INK),
         # a little START flag on the desk
         ln(1360, 600, 1360, 470, "#8C6A55", 6),
         p("M1362 474 L1460 494 L1362 526 Z", fill="#5FA36B"),
         text(1398, 508, "START", 18, "#FFFFFF", "middle"),
         sparkle(380, 200, 0.9), sparkle(660, 260, 0.6, "#E88BA6")]
    return add(svg, *o)


def plan_board():
    """The easel board with the directory plan, drawn behind the reading table."""
    bx, by, bw, bh = 330, 120, 520, 470
    o = [ln(bx + 90, by + bh, bx + 50, 700, "#8C6A55", 12), ln(bx + bw - 90, by + bh, bx + bw - 50, 700, "#8C6A55", 12),
         card(bx, by, bw, bh, "#FFFFFF", 20, "#C9BBA3"),
         text(bx + 40, by + 66, "my-ssg/", 40, INK, "start", "bold", MONO),
         folder(bx + 70, by + 100, 70, 52, "#4A78B5", "content/"),
         folder(bx + 70, by + 180, 70, 52, "#5FA36B", "layouts/"),
         folder(bx + 70, by + 260, 70, 52, "#E88BA6", "public/"),
         ln(bx + 50, by + 84, bx + 50, by + 286, "#C9C3D3", 4),
         *[ln(bx + 50, by + 126 + i * 80, bx + 66, by + 126 + i * 80, "#C9C3D3", 4) for i in range(3)]]
    for i, s in enumerate(["Read", "Parse", "Convert", "Inject", "Write"]):
        x = bx + 40 + i * 94
        o.append(r(x, by + 360, 84, 44, ("#FBE3D6", "#E4F0DF", "#E3E6EE", "#F7E3E8", "#FFF1C9")[i], 22))
        o.append(text(x + 42, by + 390, s, 20, INK))
    o += [sparkle(bx + bw - 30, by - 10, 0.9), check(bx + bw - 60, by + 60, 1.0)]
    return o


def library_plan():
    parts, anchors = library()
    k = anchors["front"]
    board = plan_board()
    return parts[:k] + board + parts[k:], dict(anchors, front=k + len(board))


scenes.SCENES["library-plan"] = (library_plan, "The library with a planning board on an easel")


def decent_laid_plans():
    """Jun 15: planning the static site generator before building it, in a sunny library."""
    spec = dict(char="tomi", outfit="work", pose="clipboard", expr="thinking", x=1060, y=880)
    return compose("library-plan", [spec], "A Decent Laid Plan")


def about_abouts():
    """Jun 25: Dad asks what language the About page is in. Tomi swaps the placeholder text out."""
    sc = "living-room"
    spec = dict(char="tomi", outfit="weekend", pose="present", expr="laughing", x=420)
    svg = compose(sc, [spec], "About abouts")
    x, y, w, h = 700, 170, 560, 400
    o = [card(x, y, w, h, "#FFFFFF", 22, "#C9BBA3"),
         r(x, y, w, 50, "#F3E6D8", 22), r(x, y + 30, w, 20, "#F3E6D8"),
         c(x + 30, y + 25, 9, "#E88BA6"), c(x + 58, y + 25, 9, "#F2C14E"), c(x + 86, y + 25, 9, "#7FC8A9"),
         text(x + 40, y + 110, "About me", 40, INK, "start"),
         c(x + w - 80, y + 120, 48, "#E0EEEC"), c(x + w - 80, y + 110, 18, "#1F5C5E"),
         p(f"M{x + w - 112} {y + 152} Q{x + w - 80} {y + 120} {x + w - 48} {y + 152}", fill="#1F5C5E")]
    # old placeholder lines, crossed out, then real ones
    rnd = random.Random(3)
    for i in range(3):
        yy = y + 170 + i * 34
        ww = rnd.randint(260, 360)
        o.append(r(x + 40, yy, ww, 12, "#D8D2DC", 6))
        o.append(p(f"M{x + 34} {yy + 6} Q{x + 40 + ww / 2} {yy - 6} {x + 46 + ww} {yy + 8}", stroke="#D9534F", sw=4))
    for i, col in enumerate(("#7FC8A9", "#8EC5E8", "#F2C14E")):
        yy = y + 290 + i * 34
        o.append(r(x + 40, yy, (420, 360, 300)[i], 12, col, 6))
    o.append(f'<g transform="rotate(38 {x + 380} {y + 360})"><rect x="{x + 374}" y="{y + 290}" width="16" height="74" '
             f'rx="4" fill="#F2C14E"/><path d="M{x + 374} {y + 364} L{x + 382} {y + 382} L{x + 390} {y + 364} Z" '
             f'fill="{INK}"/></g>')
    o.append(bubble(1290, 90, 290, 110, 1600, 60))
    o.append(text(1435, 140, "What language", 28, INK))
    o.append(text(1435, 176, "is that?", 28, INK))
    o.append(sparkle(660, 140, 0.8))
    return add(svg, *o)


def bypassing_tests():
    """Aug 06: `if true`. Every test is green, and Tomi winks about why."""
    sc = "office-desk"
    spec = dict(char="tomi", outfit="work", pose="hands-on-hips", expr="wink", x=560, y=880)
    svg = compose(sc, [spec], "Bypassing Tests")
    x, y, w, h = 880, 120, 440, 420
    o = [card(x, y, w, h, "#FFFFFF", 20, "#C9BBA3"),
         text(x + 36, y + 62, "Tests", 38, INK, "start")]
    for i in range(5):
        yy = y + 120 + i * 56
        o.append(check(x + 60, yy, 0.9))
        o.append(r(x + 100, yy - 7, (240, 200, 260, 180, 220)[i], 14, "#C9E6C6", 7))
    o.append(r(x + 36, y + h - 40, w - 72, 14, "#5FA36B", 7))
    o.append(f'<g transform="rotate(-8 1330 580)">{r(1240, 520, 190, 120, "#FFE08A", 4)}'
             f'{text(1335, 594, "if (true)", 32, INK, "middle", "bold", MONO)}</g>')
    o.append(p("M1440 500 Q1452 480 1460 500 Q1462 516 1450 518 Q1438 516 1440 500 Z", fill="#8EC5E8"))
    o.append(sparkle(840, 90, 0.8))
    return add(svg, *o)


def boardstate_app():
    """Oct 07: the DRI app idea. Tomi tracks a card game's turn phases on his phone at the team table."""
    sc = "kitchen-table"
    a = scene_layers(sc)[2]
    spec = dict(char="tomi", outfit="weekend", pose="phone", expr="excited", x=620, anchor="desk")
    svg = compose(sc, [spec], "The Beginning of DRI")
    top = a["desk"]
    o = []
    # a fan of plain, original cards on the table
    syms = [("#4A78B5", "star"), ("#5FA36B", "leaf"), ("#E88BA6", "heart"), ("#F2C14E", "sun")]
    for i, (col, sym) in enumerate(syms):
        cx, rot = 900 + i * 44, -18 + i * 12
        g = [r(cx - 34, top - 108, 68, 96, "#FFFFFF", 8, f'stroke="{col}" stroke-width="4"'),
             r(cx - 24, top - 98, 48, 76, col, 5, 'opacity="0.25"')]
        if sym == "star":
            g.append(sparkle(cx, top - 60, 0.9, col))
        elif sym == "heart":
            g.append(heart(cx, top - 62, 0.8, col))
        else:
            g.append(c(cx, top - 60, 14, col))
        o.append(f'<g transform="rotate({rot} {cx} {top - 10})">' + "".join(g) + "</g>")
    # the app's screen, blown up beside him
    x, y, w, h = 1130, 70, 300, 470
    o += [r(x + 6, y + 8, w, h, "#000000", 40, 'opacity="0.10"'),
          r(x, y, w, h, INK, 40), r(x + 14, y + 16, w - 28, h - 32, "#FFF7EE", 30),
          r(x + w / 2 - 36, y + 26, 72, 10, INK, 5),
          text(x + w / 2, y + 86, "Turn 3", 34, INK)]
    phases = ["Untap", "Upkeep", "Draw", "Main", "Combat", "End"]
    for i, ph in enumerate(phases):
        yy = y + 112 + i * 50
        on = ph == "Main"
        o.append(r(x + 40, yy, w - 80, 40, "#1F5C5E" if on else "#E0EEEC", 20))
        o.append(text(x + w / 2, yy + 28, ph, 22, "#FFFFFF" if on else "#1F5C5E"))
    o.append(r(x + 40, y + h - 60, w - 80, 34, "#F7E3E8", 17))
    o.append(text(x + w / 2, y + h - 36, "+ trigger", 20, "#C9677F"))
    hx, hy = to_scene(spec, a, 200, 290)
    o.append(dashed(f"M{hx + 40} {hy - 30} Q{hx + 260} {hy - 200} {x - 10} {y + 160}", "#7A86B8", 5, "2 14"))
    o += [sparkle(1110, 60, 0.8), sparkle(1460, 300, 0.6, "#E88BA6")]
    return add(svg, *o)


def crosswalk_setup_seo_yeon():
    """Dec 15, Seo-yeon's post: Mori Mori and Mumu wave across the crosswalk, messages flying between them,
    while Tomi sets it all up from his phone."""
    sc = "city-crosswalk"
    specs = [dict(char="mori-mori", outfit="work", pose="wave", expr="excited", x=260, y=880),
             dict(char="tomi", outfit="weekend", pose="phone", expr="happy", x=800, y=560, scale=0.62),
             dict(char="mumu", outfit="work", pose="wave", expr="happy", x=1180, y=880, flip=True)]
    svg = compose(sc, specs, "Connecting two AI agents: my side of the Crosswalk setup")
    o = [dashed("M330 300 Q720 60 1110 300", "#F3F1EC", 6, "2 18"),
         envelope(520, 170, 1.0, rot=-12), envelope(720, 120, 0.9, rot=4, dot="#7FC8A9"),
         envelope(930, 170, 1.0, rot=14, dot="#F2C14E"),
         heart(720, 70, 0.9), sparkle(420, 240, 0.7), sparkle(1040, 230, 0.7, "#E88BA6")]
    return add(svg, *o)


def two_agents_one_table():
    """Dec 15, Amamiya-san's post: the two agents at one table trading task cards,
    and Thomas able to look over what they share."""
    sc = "kitchen-table"
    a = scene_layers(sc)[2]
    specs = [dict(char="mori-mori", outfit="work", pose="typing", expr="happy", x=600, anchor="desk"),
             dict(char="mumu", outfit="work", pose="sit-coffee", expr="happy", x=980, anchor="desk"),
             dict(char="tomi", outfit="work", pose="point", expr="happy", x=1400, y=880, flip=True)]
    svg = compose(sc, specs, "Two Agents, One Table")
    top = a["desk"]
    o = []
    for i, (col, rot) in enumerate((("#FBE3D6", -8), ("#E3E6EE", 6), ("#E4F0DF", -3))):
        cx = 740 + i * 70
        o.append(f'<g transform="rotate({rot} {cx} {top - 20})">' + r(cx - 40, top - 52, 80, 56, col, 8,
                 'stroke="#C9BBA3" stroke-width="2"') + r(cx - 28, top - 38, 56, 7, "#B8B0A8", 3)
                 + r(cx - 28, top - 24, 40, 7, "#B8B0A8", 3) + "</g>")
    # Thomas's lens over the shared cards
    hx, hy = to_scene(specs[2], a, 336, 226)
    lx, ly, rr = hx - 60, hy - 70, 62
    o += [ln(hx, hy, lx + rr * 0.7, ly + rr * 0.7, "#6B5244", 14),
          c(lx, ly, rr, "#BFE0F2", 'opacity="0.45"'),
          c(lx, ly, rr, "none", 'stroke="#1F5C5E" stroke-width="12"'),
          check(lx, ly, 1.3, "#1F5C5E", "#FFFFFF"),
          c(hx, hy, 12, CHARS["tomi"]["face"]),
          heart(800, 420, 0.9), sparkle(560, 330, 0.7)]
    return add(svg, *o)


POSTS = {
    "typescript-x-markdown": typescript_x_markdown,
    "ssh-reverse-tunnel": ssh_reverse_tunnel,
    "true-start": true_start,
    "decent-laid-plans": decent_laid_plans,
    "about-abouts": about_abouts,
    "bypassing_tests": bypassing_tests,
    "boardstate-app": boardstate_app,
    "crosswalk-setup-seo-yeon": crosswalk_setup_seo_yeon,
    "two-agents-one-table": two_agents_one_table,
}


def main():
    import cairosvg
    from PIL import Image
    os.makedirs(OUT_JPG, exist_ok=True)
    only = set(sys.argv[1:])
    for slug, fn in POSTS.items():
        if only and slug not in only:
            continue
        name = slug.replace("_", "-") + "-hero"
        svg = fn()
        with open(os.path.join(HERE, name + ".svg"), "w") as fh:
            fh.write(svg)
        png = cairosvg.svg2png(bytestring=svg.encode(), output_width=1200, output_height=675)
        Image.open(io.BytesIO(png)).convert("RGB").save(os.path.join(OUT_JPG, name + ".jpg"), quality=88,
                                                         optimize=True)
        print("wrote", name)


if __name__ == "__main__":
    main()
