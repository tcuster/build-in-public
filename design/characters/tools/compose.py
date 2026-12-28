"""Compose blog images: a scene plus one or more kit characters.

Usage from Python:
    from compose import compose
    svg = compose("coffee-shop", [
        dict(char="mori-mori", outfit="work", pose="coffee", expr="happy", x=520, anchor="floor", scale=1.0),
        dict(char="mumu", outfit="weekend", pose="present", expr="laughing", x=1100, anchor="floor", flip=True),
    ])

Command line:
    python3 compose.py coffee-shop out.svg mori-mori:work:coffee:happy@520 mumu:weekend:tea:proud@1100

Placement
- anchor "floor": feet (figure y=600) land on the scene's floor line.
- anchor "seat":  seated hips (figure y=410) land on the scene's seat line. Use a seated pose.
- anchor "desk":  the figure sits behind the scene's desk or table; its laptop or lap lines up with the top.
- x is the figure's centre in scene pixels; scale defaults to 1.0; flip mirrors the figure.
- y lets you set the anchor line yourself instead of using the scene's.
"""
import sys

from rig import CHARS, TWEED_DEF, figure
from scenes import W, H, scene_layers

FIG_Y = {"floor": 600, "seat": 410, "desk": 396}


def place(spec, anchors):
    c = CHARS[spec["char"]]
    s = spec.get("scale", 1.0)
    anchor = spec.get("anchor", "floor")
    ay = spec.get("y", anchors.get(anchor) or anchors["floor"])
    fy = FIG_Y[anchor]
    x = spec.get("x", W / 2)
    inner = figure(c, spec.get("outfit", "work"), spec.get("view", "front"), spec.get("pose", "stand"),
                   spec.get("expr", "happy"))
    tx, ty = x - 200 * s, ay - fy * s
    if spec.get("flip"):
        return (f'<g transform="translate({tx + 400 * s:.1f} {ty:.1f}) scale({-s} {s})">{inner}</g>')
    return f'<g transform="translate({tx:.1f} {ty:.1f}) scale({s})">{inner}</g>'


def shadow(spec, anchors):
    if spec.get("anchor", "floor") != "floor":
        return ""
    s = spec.get("scale", 1.0)
    ay = spec.get("y", anchors["floor"])
    x = spec.get("x", W / 2)
    return f'<ellipse cx="{x:.1f}" cy="{ay - 2:.1f}" rx="{70 * s:.1f}" ry="{12 * s:.1f}" fill="#000000" opacity="0.12"/>'


def compose(scene, specs, title=""):
    back, front, anchors, desc = scene_layers(scene)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
           f"<!-- {title or scene}: Twin Star Codes character kit composition. -->",
           f"<defs>{TWEED_DEF}</defs>", back]
    behind = [sp for sp in specs if sp.get("anchor") == "desk"]
    others = [sp for sp in specs if sp.get("anchor") != "desk"]
    for sp in behind:
        out.append(place(sp, anchors))
    out.append(front)
    for sp in others:
        out.append(shadow(sp, anchors))
        out.append(place(sp, anchors))
    out.append("</svg>")
    return "\n".join(out)


def parse(arg):
    who, _, rest = arg.partition("@")
    char, outfit, pose, expr = (who.split(":") + ["work", "stand", "happy"])[:4]
    spec = dict(char=char, outfit=outfit, pose=pose, expr=expr)
    parts = rest.split(",") if rest else []
    if parts:
        spec["x"] = float(parts[0])
    if len(parts) > 1:
        spec["anchor"] = parts[1]
    if len(parts) > 2:
        spec["scale"] = float(parts[2])
    if "sit" in pose or pose == "typing":
        spec.setdefault("anchor", "seat")
    return spec


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print(__doc__)
        sys.exit(1)
    scene, out = sys.argv[1], sys.argv[2]
    svg = compose(scene, [parse(a) for a in sys.argv[3:]])
    open(out, "w").write(svg)
    if out.endswith(".svg"):
        try:
            import cairosvg
            cairosvg.svg2png(bytestring=svg.encode(), write_to=out[:-4] + ".png")
        except ImportError:
            pass
