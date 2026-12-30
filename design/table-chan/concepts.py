"""Table-chan concept sheet: three takes on the team mascot, in the kit's flat style.

    pip install cairosvg
    python3 design/table-chan/concepts.py

A: a little turtle whose shell is a round table top.
B: a living low table (chabudai) with a face on its apron.
C: a loaf-shaped office cat with a table top on its back.
The three mugs on every top are the team's colours: Mori Mori's cream, Mumu's pink, Tomi's teal.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
INK = "#2B2233"
BLUSH = "#F29E98"
FONT = "font-family=\"Inter, 'Helvetica Neue', Arial, 'DejaVu Sans', sans-serif\""
MUGS = [("#EDE4D3", "#C9BBA3"), ("#E7A3B5", "#C9677F"), ("#1F5C5E", "#164446")]


def face(cx, cy, s=1.0, mood="happy"):
    o = []
    ex = 20 * s
    if mood == "happy":
        for dx in (-ex, ex):
            o.append(f'<circle cx="{cx + dx:.1f}" cy="{cy:.1f}" r="{6.5 * s:.1f}" fill="{INK}"/>')
            o.append(f'<circle cx="{cx + dx + 2 * s:.1f}" cy="{cy - 2.5 * s:.1f}" r="{2.2 * s:.1f}" fill="#FFFFFF"/>')
    elif mood == "joy":
        for dx in (-ex, ex):
            o.append(f'<path d="M{cx + dx - 7 * s:.1f} {cy + 2 * s:.1f} Q{cx + dx:.1f} {cy - 7 * s:.1f} '
                     f'{cx + dx + 7 * s:.1f} {cy + 2 * s:.1f}" stroke="{INK}" stroke-width="{3.5 * s:.1f}" '
                     f'fill="none" stroke-linecap="round"/>')
    for dx in (-ex - 12 * s, ex + 12 * s):
        o.append(f'<ellipse cx="{cx + dx:.1f}" cy="{cy + 14 * s:.1f}" rx="{9 * s:.1f}" ry="{5.5 * s:.1f}" '
                 f'fill="{BLUSH}" opacity="0.75"/>')
    m = cy + 14 * s
    o.append(f'<path d="M{cx - 8 * s:.1f} {m:.1f} Q{cx - 4 * s:.1f} {m + 6 * s:.1f} {cx:.1f} {m:.1f} '
             f'Q{cx + 4 * s:.1f} {m + 6 * s:.1f} {cx + 8 * s:.1f} {m:.1f}" stroke="{INK}" '
             f'stroke-width="{3 * s:.1f}" fill="none" stroke-linecap="round"/>')
    return "\n".join(o)


def mugs(cx, top, s=1.0):
    o = []
    for i, (col, rim) in enumerate(MUGS):
        x = cx + (i - 1) * 46 * s
        y = top - (6 if i == 1 else 0) * s
        o.append(f'<rect x="{x - 13 * s:.1f}" y="{y - 26 * s:.1f}" width="{26 * s:.1f}" height="{26 * s:.1f}" '
                 f'rx="{5 * s:.1f}" fill="{col}" stroke="{rim}" stroke-width="{2 * s:.1f}"/>')
        o.append(f'<path d="M{x + 13 * s:.1f} {y - 20 * s:.1f} q{9 * s:.1f} 0 {9 * s:.1f} {8 * s:.1f} '
                 f't{-9 * s:.1f} {8 * s:.1f}" stroke="{rim}" stroke-width="{3 * s:.1f}" fill="none"/>')
        o.append(f'<path d="M{x - 3 * s:.1f} {y - 32 * s:.1f} q{-4 * s:.1f} {-6 * s:.1f} 0 {-12 * s:.1f}" '
                 f'stroke="#FFFFFF" stroke-width="{2.5 * s:.1f}" fill="none" opacity="0.9" stroke-linecap="round"/>')
    return "\n".join(o)


def wood_top(cx, cy, rx, ry, thick, top="#E2B07A", edge="#B98552", grain="#CF9B63"):
    return "\n".join([
        f'<path d="M{cx - rx} {cy} L{cx - rx} {cy + thick} A{rx} {ry} 0 0 0 {cx + rx} {cy + thick} '
        f'L{cx + rx} {cy} Z" fill="{edge}"/>',
        f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{top}"/>',
        f'<ellipse cx="{cx}" cy="{cy}" rx="{rx * 0.72}" ry="{ry * 0.62}" fill="none" stroke="{grain}" stroke-width="3"/>',
        f'<ellipse cx="{cx}" cy="{cy}" rx="{rx * 0.42}" ry="{ry * 0.34}" fill="none" stroke="{grain}" stroke-width="3"/>',
        f'<ellipse cx="{cx - rx * 0.35}" cy="{cy - ry * 0.35}" rx="{rx * 0.18}" ry="{ry * 0.12}" fill="#FFFFFF" opacity="0.35"/>',
    ])


def turtle(cx=200, base=340, s=1.0, mood="happy"):
    """Option A. Mint turtle, the shell is a round wooden table top."""
    body, body2 = "#9FD3A8", "#7FBF8C"
    o = [f'<g transform="translate({cx - 200 * s:.1f} {base - 340 * s:.1f}) scale({s})">',
         '<ellipse cx="200" cy="340" rx="140" ry="14" fill="#000000" opacity="0.10"/>',
         # legs
         f'<ellipse cx="98" cy="300" rx="34" ry="26" fill="{body2}"/>',
         f'<ellipse cx="302" cy="300" rx="34" ry="26" fill="{body2}"/>',
         f'<ellipse cx="140" cy="322" rx="30" ry="20" fill="{body}"/>',
         f'<ellipse cx="260" cy="322" rx="30" ry="20" fill="{body}"/>',
         # tail
         '<path d="M330 250 q32 6 30 28 q-14 -6 -34 -8 Z" fill="#7FBF8C"/>',
         # belly dome under the top
         f'<ellipse cx="200" cy="262" rx="132" ry="62" fill="{body2}"/>',
         # shell = table top, with a scalloped rim
         wood_top(200, 196, 158, 52, 26),
         ]
    for i in range(9):
        x = 62 + i * 34.5
        o.append(f'<circle cx="{x:.1f}" cy="{222 + abs(i - 4) * -3 + 12:.1f}" r="5" fill="#9E6E44" opacity="0.45"/>')
    o += [mugs(200, 192),
          # head
          f'<circle cx="200" cy="286" r="62" fill="{body}"/>',
          '<ellipse cx="200" cy="322" rx="34" ry="14" fill="#B9E2C0" opacity="0.8"/>',
          face(200, 280, 1.15, mood),
          '</g>']
    return "\n".join(o)


def chabudai(cx=200, base=340, s=1.0, mood="happy"):
    """Option B. A living low table with a face on its apron and little socks."""
    o = [f'<g transform="translate({cx - 200 * s:.1f} {base - 340 * s:.1f}) scale({s})">',
         '<ellipse cx="200" cy="340" rx="130" ry="13" fill="#000000" opacity="0.10"/>']
    for x in (112, 168, 232, 288):
        o.append(f'<rect x="{x - 13}" y="248" width="26" height="78" rx="11" fill="#B98552"/>')
        o.append(f'<ellipse cx="{x}" cy="328" rx="21" ry="12" fill="#F6EFE6"/>')
    o += [  # arms
          '<path d="M74 214 q-40 -14 -46 -50" stroke="#B98552" stroke-width="20" fill="none" stroke-linecap="round"/>',
          '<circle cx="28" cy="162" r="14" fill="#F6EFE6"/>',
          '<path d="M326 214 q34 4 44 24" stroke="#B98552" stroke-width="20" fill="none" stroke-linecap="round"/>',
          '<circle cx="372" cy="242" r="14" fill="#F6EFE6"/>',
          # apron
          '<rect x="70" y="160" width="260" height="104" rx="34" fill="#C99260"/>',
          '<rect x="70" y="160" width="260" height="30" fill="#B98552"/>',
          wood_top(200, 150, 160, 46, 18),
          mugs(200, 144),
          face(200, 214, 1.15, mood),
          '</g>']
    return "\n".join(o)


def loaf_cat(cx=200, base=340, s=1.0, mood="happy"):
    """Option C. A loaf-shaped office cat carrying a little table top on its back."""
    fur, patch, inner = "#F4E7D8", "#E9A86B", "#F7C6C0"
    o = [f'<g transform="translate({cx - 200 * s:.1f} {base - 340 * s:.1f}) scale({s})">',
         '<ellipse cx="200" cy="340" rx="140" ry="14" fill="#000000" opacity="0.10"/>',
         # tail
         f'<path d="M318 318 q60 -6 52 -64 q-6 -26 -24 -22" stroke="{patch}" stroke-width="24" fill="none" stroke-linecap="round"/>',
         # loaf
         f'<rect x="70" y="200" width="260" height="140" rx="62" fill="{fur}"/>',
         f'<path d="M250 210 q60 6 76 70 l0 -20 q-6 -48 -76 -50 Z" fill="{patch}"/>',
         # paws
         f'<ellipse cx="150" cy="334" rx="28" ry="14" fill="#FFFFFF"/>',
         f'<ellipse cx="250" cy="334" rx="28" ry="14" fill="#FFFFFF"/>',
         # table top on the back
         '<rect x="64" y="166" width="272" height="20" rx="8" fill="#B98552"/>',
         '<rect x="58" y="150" width="284" height="22" rx="10" fill="#E2B07A"/>',
         '<rect x="80" y="156" width="120" height="5" rx="2.5" fill="#FFFFFF" opacity="0.35"/>',
         mugs(200, 150),
         # head
         f'<path d="M136 228 l-10 -58 l44 30 Z" fill="{patch}"/>',
         f'<path d="M264 228 l10 -58 l-44 30 Z" fill="{fur}"/>',
         f'<path d="M140 220 l-6 -36 l26 20 Z" fill="{inner}"/>',
         f'<path d="M260 220 l6 -36 l-26 20 Z" fill="{inner}"/>',
         f'<ellipse cx="200" cy="262" rx="78" ry="64" fill="{fur}"/>',
         f'<path d="M140 232 q20 -26 50 -24 q-6 20 -50 40 Z" fill="{patch}"/>',
         face(200, 262, 1.1, mood),
         '<path d="M150 284 l-30 -4 M150 292 l-28 6 M250 284 l30 -4 M250 292 l28 6" stroke="#C9B8A6" stroke-width="2.5" stroke-linecap="round"/>',
         '</g>']
    return "\n".join(o)


DRAW = {"turtle": turtle, "chabudai": chabudai, "loaf-cat": loaf_cat}


def sheet():
    W, H = 1500, 640
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
         f'<rect width="{W}" height="{H}" fill="#FFF7EE"/>',
         f'<text x="{W / 2}" y="64" font-size="36" font-weight="bold" {FONT} fill="{INK}" text-anchor="middle">'
         'Table-chan: three concepts</text>',
         f'<text x="{W / 2}" y="102" font-size="20" {FONT} fill="#6B5E6F" text-anchor="middle">'
         'The three mugs on top are Mori Mori, Mumu and Tomi. Same flat style as the character kits.</text>']
    cards = [("A", "Turtle with a table-top shell", "Slow and steady; the table is part of it", "turtle", "#E4F0DF"),
             ("B", "Living low table (chabudai)", "Most literal; a talking piece of furniture", "chabudai", "#FBE3D6"),
             ("C", "Office loaf cat with a table top", "Office-pet feel; table rides on its back", "loaf-cat", "#F7E3E8")]
    for i, (k, name, note, key, bg) in enumerate(cards):
        x = 60 + i * 470
        o.append(f'<rect x="{x}" y="140" width="440" height="460" rx="28" fill="{bg}"/>')
        o.append(f'<g transform="translate({x + 20} 150)">{DRAW[key]()}</g>')
        o.append(f'<text x="{x + 220}" y="536" font-size="24" font-weight="bold" {FONT} fill="{INK}" '
                 f'text-anchor="middle">{k}. {name}</text>')
        o.append(f'<text x="{x + 220}" y="568" font-size="18" {FONT} fill="#6B5E6F" text-anchor="middle">{note}</text>')
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    svg = sheet()
    path = os.path.join(HERE, "table-chan-concepts.svg")
    with open(path, "w") as f:
        f.write(svg)
    try:
        import cairosvg
        cairosvg.svg2png(bytestring=svg.encode(), write_to=path.replace(".svg", ".png"))
    except ImportError:
        pass
    print(path)
