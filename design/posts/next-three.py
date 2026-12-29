"""Blog images for the next three posts, drawn from the character kits.

Posts: the four-book line, the three lenses, and finishing the to-do list.
All three characters wear their work-hours looks.

    pip install cairosvg pillow
    python3 design/posts/next-three.py

Writes SVG sources next to this file and 1200 x 675 JPGs to public/images/posts/.
Books are generic covers with the title in plain text, no real cover art.
Table-chan's design isn't settled, so the fourth seat is a plain "?" placeholder.
"""
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "design", "characters", "tools"))

from compose import compose, FIG_Y  # noqa: E402
from rig import CHARS, TWEED_DEF, bust  # noqa: E402
from scenes import W, H, scene_layers, studio  # noqa: E402

OUT_JPG = os.path.join(ROOT, "public", "images", "posts")

BOOKS = [
    ("The Art of War", "#B5483F", "#F6EFE6"),
    ("Getting to Yes", "#4A78B5", "#F6EFE6"),
    ("Never Split the Difference", "#3E7A5C", "#F6EFE6"),
    ("Crucial Conversations", "#E3A048", "#3A3446"),
]
FONT = "font-family=\"Georgia, 'DejaVu Serif', serif\""
SANS = "font-family=\"'Helvetica Neue', Arial, 'DejaVu Sans', sans-serif\""


# ---------------------------------------------------------------- helpers

def anchors_of(scene):
    return scene_layers(scene)[2]


def to_scene(spec, anchors, fx, fy):
    """Map a point in figure space (400 x 640) to scene pixels, matching compose.place."""
    s = spec.get("scale", 1.0)
    anchor = spec.get("anchor", "floor")
    ay = spec.get("y", anchors.get(anchor) or anchors["floor"])
    tx, ty = spec["x"] - 200 * s, ay - FIG_Y[anchor] * s
    if spec.get("flip"):
        return tx + (400 - fx) * s, ty + fy * s
    return tx + fx * s, ty + fy * s


def add(svg, *parts):
    return svg.replace("</svg>", "\n".join(parts) + "\n</svg>")


def wrap(text, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    lines.append(cur)
    return lines


def book_cover(cx, cy, w, h, title, col, ink, tilt=0, label=True):
    """A plain hardback seen from the front: spine band, page edge, title as plain text."""
    x, y = cx - w / 2, cy - h / 2
    o = [f'<g transform="rotate({tilt} {cx} {cy})">',
         f'<rect x="{x + 4}" y="{y + 4}" width="{w}" height="{h}" rx="4" fill="#000000" opacity="0.12"/>',
         f'<rect x="{x + w - 6}" y="{y + 3}" width="7" height="{h - 6}" rx="2" fill="#F6EFE6" stroke="#D9CDB8" stroke-width="1"/>',
         f'<rect x="{x}" y="{y}" width="{w - 3}" height="{h}" rx="4" fill="{col}"/>',
         f'<rect x="{x}" y="{y}" width="{max(6, w * 0.1)}" height="{h}" rx="3" fill="#000000" opacity="0.15"/>',
         f'<rect x="{x + w * 0.18}" y="{y + h * 0.12}" width="{w * 0.68}" height="2" fill="{ink}" opacity="0.6"/>',
         f'<rect x="{x + w * 0.18}" y="{y + h * 0.86}" width="{w * 0.68}" height="2" fill="{ink}" opacity="0.6"/>']
    if label:
        size = max(7.0, w * 0.115)
        lines = wrap(title, max(6, int(w * 0.68 / (size * 0.55))))
        top = cy - (len(lines) - 1) * size * 0.62
        for i, ln_ in enumerate(lines):
            o.append(f'<text x="{x + w * 0.53}" y="{top + i * size * 1.24:.1f}" font-size="{size:.1f}" {FONT} '
                     f'fill="{ink}" text-anchor="middle" font-weight="bold">{ln_}</text>')
    o.append("</g>")
    return "\n".join(o)


def book_flat(cx, cy, w, title, col, ink, tilt=0):
    """A book lying flat on a table, seen a little from above."""
    h = w * 0.34
    x, y = cx - w / 2, cy - h / 2
    o = [f'<g transform="rotate({tilt} {cx} {cy})">',
         f'<rect x="{x + 3}" y="{y + h - 2}" width="{w}" height="10" rx="3" fill="#F6EFE6" stroke="#D9CDB8" stroke-width="1"/>',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{col}"/>',
         f'<rect x="{x}" y="{y + h - 4}" width="{w}" height="12" rx="3" fill="{col}" opacity="0.85"/>',
         f'<text x="{cx}" y="{cy + 4}" font-size="{w * 0.075:.1f}" {FONT} fill="{ink}" text-anchor="middle" '
         f'font-weight="bold">{title}</text>', "</g>"]
    return "\n".join(o)


def thumbs(c, pts):
    return "\n".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c["face"]}"/>' for x, y, r in pts)


def held_book(spec, anchors, book, tilt=-4):
    """Cover a 'tea' pose's mug with a book held in both hands."""
    c = CHARS[spec["char"]]
    s = spec.get("scale", 1.0)
    cx, cy = to_scene(spec, anchors, 201, 300)
    lx, ly = to_scene(spec, anchors, 180, 330)
    rx, ry = to_scene(spec, anchors, 222, 332)
    return book_cover(cx, cy, 78 * s, 104 * s, *book, tilt=tilt) + thumbs(c, [(lx, ly, 10 * s), (rx, ry, 10 * s)])


def placeholder_seat(cx, floor, s=1.0, label="?"):
    """An empty little stool with a '?' tent card: the seat saved for the fourth member."""
    o = [f'<ellipse cx="{cx}" cy="{floor - 2}" rx="{60 * s}" ry="{10 * s}" fill="#000000" opacity="0.10"/>',
         f'<rect x="{cx - 46 * s}" y="{floor - 120 * s}" width="{92 * s}" height="16" rx="7" fill="#B07A4F"/>',
         f'<rect x="{cx - 38 * s}" y="{floor - 106 * s}" width="10" height="{106 * s}" rx="4" fill="#8C6A55"/>',
         f'<rect x="{cx + 28 * s}" y="{floor - 106 * s}" width="10" height="{106 * s}" rx="4" fill="#8C6A55"/>',
         tent_card(cx, floor - 120 * s, s, label)]
    return "\n".join(o)


def tent_card(cx, base, s=1.0, label="?"):
    return (f'<path d="M{cx - 30 * s} {base} L{cx} {base - 52 * s} L{cx + 30 * s} {base} Z" fill="#FFFFFF" '
            f'stroke="#C9BBA3" stroke-width="2"/>'
            f'<text x="{cx}" y="{base - 10 * s}" font-size="{30 * s}" {SANS} fill="#7A86B8" text-anchor="middle" '
            f'font-weight="bold">{label}</text>')


def lens(spec, anchors, col, icon, s_extra=1.0):
    """A magnifying lens held up in a 'point' pose's hand."""
    s = spec.get("scale", 1.0) * s_extra
    hx, hy = to_scene(spec, anchors, 336, 226)
    flip = -1 if spec.get("flip") else 1
    cx, cy = hx + flip * 26 * s, hy - 56 * s
    r = 40 * s
    o = [f'<line x1="{hx:.1f}" y1="{hy:.1f}" x2="{cx - flip * r * 0.45:.1f}" y2="{cy + r * 0.85:.1f}" '
         f'stroke="#6B5244" stroke-width="{11 * s:.1f}" stroke-linecap="round"/>',
         f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{col}" opacity="0.28"/>',
         f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="none" stroke="{col}" stroke-width="{9 * s:.1f}"/>',
         f'<path d="M{cx - r * 0.5:.1f} {cy - r * 0.35:.1f} Q{cx - r * 0.35:.1f} {cy - r * 0.6:.1f} '
         f'{cx - r * 0.05:.1f} {cy - r * 0.62:.1f}" stroke="#FFFFFF" stroke-width="{4 * s:.1f}" fill="none" '
         f'stroke-linecap="round" opacity="0.8"/>',
         icon_svg(icon, cx, cy + 4 * s, r * 0.55, col),
         f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{11 * spec.get("scale", 1.0):.1f}" fill="{CHARS[spec["char"]]["face"]}"/>']
    return "\n".join(o)


def icon_svg(kind, cx, cy, r, col):
    sw = max(3.0, r * 0.16)
    st = f'stroke="{col}" stroke-width="{sw:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    if kind == "balance":  # a simple pair of scales
        return (f'<line x1="{cx}" y1="{cy - r}" x2="{cx}" y2="{cy + r * 0.8}" {st}/>'
                f'<line x1="{cx - r}" y1="{cy - r * 0.6}" x2="{cx + r}" y2="{cy - r * 0.6}" {st}/>'
                f'<path d="M{cx - r * 1.2} {cy} Q{cx - r} {cy + r * 0.4} {cx - r * 0.8} {cy} Z" {st}/>'
                f'<path d="M{cx + r * 0.8} {cy} Q{cx + r} {cy + r * 0.4} {cx + r * 1.2} {cy} Z" {st}/>'
                f'<line x1="{cx - r}" y1="{cy - r * 0.6}" x2="{cx - r}" y2="{cy}" {st}/>'
                f'<line x1="{cx + r}" y1="{cy - r * 0.6}" x2="{cx + r}" y2="{cy}" {st}/>'
                f'<line x1="{cx - r * 0.5}" y1="{cy + r * 0.8}" x2="{cx + r * 0.5}" y2="{cy + r * 0.8}" {st}/>')
    if kind == "check":  # tried and true
        return f'<path d="M{cx - r * 0.8} {cy} L{cx - r * 0.2} {cy + r * 0.6} L{cx + r * 0.9} {cy - r * 0.6}" {st}/>'
    if kind == "spark":  # experimental: a small flask with a spark
        return (f'<path d="M{cx - r * 0.25} {cy - r} L{cx - r * 0.25} {cy - r * 0.3} L{cx - r * 0.8} {cy + r * 0.8} '
                f'L{cx + r * 0.8} {cy + r * 0.8} L{cx + r * 0.25} {cy - r * 0.3} L{cx + r * 0.25} {cy - r}" {st}/>'
                f'<line x1="{cx - r * 0.45}" y1="{cy - r}" x2="{cx + r * 0.45}" y2="{cy - r}" {st}/>'
                f'<path d="M{cx - r * 0.55} {cy + r * 0.35} L{cx + r * 0.55} {cy + r * 0.35}" {st}/>'
                f'<path d="M{cx + r * 0.95} {cy - r * 0.95} l0 {-r * 0.4} M{cx + r * 0.95} {cy - r * 0.95} l{r * 0.4} 0 '
                f'M{cx + r * 0.95} {cy - r * 0.95} l{-r * 0.3} {r * 0.3}" {st}/>')
    return ""


def checklist(x, y, w, rows, title="", done=None, pen_row=None):
    """A to-do sheet on a board. done = how many rows are ticked (all by default)."""
    done = len(rows) if done is None else done
    rh = 46
    h = 70 + rh * len(rows) + (36 if title else 0)
    o = [f'<rect x="{x + 6}" y="{y + 8}" width="{w}" height="{h}" rx="10" fill="#000000" opacity="0.10"/>',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#FFFFFF" stroke="#C9BBA3" stroke-width="3"/>',
         f'<rect x="{x + w / 2 - 50}" y="{y - 14}" width="100" height="26" rx="8" fill="#B8B8C0"/>']
    yy = y + 44
    if title:
        o.append(f'<text x="{x + 30}" y="{yy + 6}" font-size="26" {SANS} fill="#3A3446" font-weight="bold">{title}</text>')
        yy += 40
    for i, (label, frac) in enumerate(rows):
        bx, by = x + 30, yy + i * rh
        o.append(f'<rect x="{bx}" y="{by - 14}" width="28" height="28" rx="6" fill="#FFFFFF" stroke="#7A86B8" stroke-width="3"/>')
        if label:
            o.append(f'<text x="{bx + 46}" y="{by + 8}" font-size="22" {SANS} fill="#3A3446">{label}</text>')
        else:
            o.append(f'<rect x="{bx + 46}" y="{by - 4}" width="{(w - 120) * frac:.0f}" height="9" rx="4" fill="#C9C3D3"/>')
        if i < done:
            o.append(f'<path d="M{bx + 5} {by} L{bx + 12} {by + 9} L{bx + 26} {by - 12}" stroke="#5FA36B" '
                     f'stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
            if not label:
                o.append(f'<line x1="{bx + 42}" y1="{by}" x2="{bx + 50 + (w - 120) * frac:.0f}" y2="{by}" '
                         f'stroke="#5FA36B" stroke-width="3" opacity="0.6"/>')
    if pen_row is not None:
        px, py = x + 70, yy + pen_row * rh
        o.append(f'<g transform="rotate(35 {px} {py})"><rect x="{px - 6}" y="{py - 70}" width="12" height="62" rx="3" '
                 f'fill="#F2C14E"/><path d="M{px - 6} {py - 8} L{px} {py + 6} L{px + 6} {py - 8} Z" fill="#3A3446"/></g>')
    return "\n".join(o)


def confetti(seed, n, x0, x1, y0, y1):
    import random
    rnd = random.Random(seed)
    cols = ("#F2C14E", "#E88BA6", "#5FA36B", "#4A78B5", "#7A86B8", "#E3A07A")
    o = []
    for _ in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        o.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="12" height="6" rx="2" fill="{rnd.choice(cols)}" '
                 f'transform="rotate({rnd.uniform(0, 180):.0f} {x:.0f} {y:.0f})"/>')
    return "\n".join(o)


def bust_card(c_id, expr, cx, cy, r, ring, icon, label):
    """A round portrait with a coloured ring, an icon badge and a plain label."""
    c = CHARS[c_id]
    k = r * 2 / 256
    cid = f"clip_{c_id}"
    return "\n".join([
        f'<defs><clipPath id="{cid}"><circle cx="128" cy="128" r="128"/></clipPath></defs>',
        f'<circle cx="{cx + 6}" cy="{cy + 8}" r="{r + 14}" fill="#000000" opacity="0.10"/>',
        f'<circle cx="{cx}" cy="{cy}" r="{r + 14}" fill="{ring}"/>',
        f'<g transform="translate({cx - r} {cy - r}) scale({k:.4f})"><g clip-path="url(#{cid})">{bust(c, "work", expr)}</g></g>',
        f'<circle cx="{cx + r * 0.72}" cy="{cy + r * 0.72}" r="{r * 0.3}" fill="#FFFFFF" stroke="{ring}" stroke-width="6"/>',
        icon_svg(icon, cx + r * 0.72, cy + r * 0.74, r * 0.15, ring),
        f'<text x="{cx}" y="{cy + r + 70}" font-size="40" {SANS} fill="#3A3446" text-anchor="middle" '
        f'font-weight="bold">{label}</text>'])


def plain(scene_name):
    back, front, anchors, desc = scene_layers(scene_name)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">\n'
            f'<defs>{TWEED_DEF}</defs>\n{back}\n{front}\n</svg>')


# ---------------------------------------------------------------- images

def four_books_hero():
    sc = "bookstore"
    a = anchors_of(sc)
    specs = [dict(char="mumu", outfit="work", pose="tea", expr="proud", x=430, y=870),
             dict(char="tomi", outfit="work", pose="tea", expr="happy", x=780, y=878, scale=1.05),
             dict(char="mori-mori", outfit="work", pose="tea", expr="excited", x=1130, y=870)]
    svg = compose(sc, specs, "The four-book line")
    parts = [held_book(sp, a, BOOKS[i], tilt=(-5, 3, -3)[i]) for i, sp in enumerate(specs)]
    parts.append(placeholder_seat(1420, 870, 1.1))
    parts.append(book_cover(1420, 870 - 132 * 1.1 - 92, 70, 92, *BOOKS[3], tilt=6))
    return add(svg, *parts)


def four_books_lineup():
    svg = plain("studio-peach")
    shelf_y = 700
    o = [f'<rect x="170" y="{shelf_y}" width="1260" height="26" rx="8" fill="#B07A4F"/>',
         f'<rect x="170" y="{shelf_y + 22}" width="1260" height="10" rx="4" fill="#8C6A55"/>']
    for i, (t, col, ink) in enumerate(BOOKS):
        cx = 335 + i * 310
        o.append(book_cover(cx, shelf_y - 190, 230, 380, t, col, ink, tilt=(-2, 1, -1, 2)[i]))
        o.append(f'<text x="{cx}" y="{shelf_y + 96}" font-size="34" {SANS} fill="#8C6A55" text-anchor="middle" '
                 f'font-weight="bold">{i + 1}</text>')
    return add(svg, *o)


def three_lenses_hero():
    sc = "studio-lavender"
    a = anchors_of(sc)
    specs = [dict(char="tomi", outfit="work", pose="point", expr="thinking", x=300, y=810, scale=1.05),
             dict(char="mumu", outfit="work", pose="point", expr="proud", x=730, y=800),
             dict(char="mori-mori", outfit="work", pose="point", expr="excited", x=1320, y=800, flip=True)]
    svg = compose(sc, specs, "The three lenses")
    looks = [("#2F8C8C", "balance"), ("#C98A2E", "check"), ("#D9668F", "spark")]
    return add(svg, *[lens(sp, a, *looks[i], s_extra=1.25) for i, sp in enumerate(specs)])


def three_lenses_trio():
    svg = plain("studio-lavender")
    cards = [bust_card("tomi", "thinking", 330, 380, 170, "#2F8C8C", "balance", "Balance"),
             bust_card("mumu", "proud", 800, 380, 170, "#C98A2E", "check", "Tried and true"),
             bust_card("mori-mori", "excited", 1270, 380, 170, "#D9668F", "spark", "Experimental")]
    return add(svg, *cards)


TODO_ROWS = [("", 0.9), ("", 0.7), ("", 0.8), ("", 0.6), ("", 0.85), ("", 0.75)]


def todo_done_hero():
    sc = "office-desk"
    specs = [dict(char="mumu", outfit="work", pose="clipboard", expr="happy", x=250, y=890),
             dict(char="mori-mori", outfit="work", pose="typing", expr="proud", x=620, anchor="desk"),
             dict(char="tomi", outfit="work", pose="cheer", expr="excited", x=1000, y=895, scale=1.05)]
    svg = compose(sc, specs, "Finishing the to-do list")
    board = checklist(1180, 250, 330, TODO_ROWS, title="To do")
    stamp = (f'<g transform="rotate(-12 1350 640)"><rect x="1250" y="606" width="200" height="66" rx="10" fill="none" '
             f'stroke="#5FA36B" stroke-width="6"/><text x="1350" y="652" font-size="40" {SANS} fill="#5FA36B" '
             f'text-anchor="middle" font-weight="bold">DONE</text></g>')
    return add(svg, board, stamp, confetti(7, 40, 760, 1560, 60, 520))


def todo_last_item():
    sc = "kitchen-table"
    specs = [dict(char="mori-mori", outfit="work", pose="sit", expr="determined", x=520, anchor="desk"),
             dict(char="tomi", outfit="work", pose="sit", expr="happy", x=800, anchor="desk", scale=1.04),
             dict(char="mumu", outfit="work", pose="sit", expr="excited", x=1080, anchor="desk")]
    svg = compose(sc, specs, "The last item on the list")
    a = anchors_of(sc)
    top = a["desk"]
    sheet = (f'<g transform="rotate(-6 800 {top + 40})">'
             f'<rect x="640" y="{top - 6}" width="320" height="120" rx="6" fill="#FFFFFF" stroke="#C9BBA3" stroke-width="2"/>')
    for i in range(3):
        y = top + 22 + i * 32
        sheet += (f'<rect x="664" y="{y - 10}" width="20" height="20" rx="4" fill="#FFFFFF" stroke="#7A86B8" stroke-width="2.5"/>'
                  f'<rect x="698" y="{y - 4}" width="{(200, 230, 170)[i]}" height="8" rx="4" fill="#C9C3D3"/>')
        if i < 2:
            sheet += (f'<path d="M667 {y} L672 {y + 6} L682 {y - 8}" stroke="#5FA36B" stroke-width="4" fill="none" '
                      f'stroke-linecap="round"/>')
    sheet += (f'<g transform="rotate(30 688 {top + 86})"><rect x="682" y="{top + 30}" width="12" height="56" rx="3" '
              f'fill="#F2C14E"/><path d="M682 {top + 86} L688 {top + 98} L694 {top + 86} Z" fill="#3A3446"/></g></g>')
    return add(svg, sheet)


IMAGES = [
    ("four-books-hero", four_books_hero),
    ("four-books-lineup", four_books_lineup),
    ("three-lenses-hero", three_lenses_hero),
    ("three-lenses-trio", three_lenses_trio),
    ("todo-done-hero", todo_done_hero),
    ("todo-last-item", todo_last_item),
]


def main():
    import cairosvg
    from PIL import Image
    os.makedirs(OUT_JPG, exist_ok=True)
    only = set(sys.argv[1:])
    for name, fn in IMAGES:
        if only and name not in only:
            continue
        svg = fn()
        with open(os.path.join(HERE, name + ".svg"), "w") as fh:
            fh.write(svg)
        png = cairosvg.svg2png(bytestring=svg.encode(), output_width=1200, output_height=675)
        Image.open(io.BytesIO(png)).convert("RGB").save(os.path.join(OUT_JPG, name + ".jpg"), quality=88,
                                                         optimize=True)
        print("wrote", name)


if __name__ == "__main__":
    main()
