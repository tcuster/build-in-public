"""Build the whole character kit into an output folder.

    python3 build.py /mnt/project-files/character-kits
"""
import json, os, sys
import cairosvg
from rig import CHARS, EXPRESSIONS, POSES, TWEED_DEF, FONT, figure, bust, figure_svg, bust_svg, svg_doc
from scenes import SCENES, scene_svg
from compose import compose
from samples import SAMPLES

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
VIEWS = ["front", "three-quarter", "side", "back"]
POSE_EXPR = {"stand": "happy", "wave": "happy", "point": "determined", "coffee": "happy", "tea": "proud",
             "present": "happy", "thinking": "thinking", "cheer": "excited", "hands-on-hips": "proud",
             "shrug": "confused", "phone": "surprised", "clipboard": "neutral", "laptop": "determined",
             "hands-folded": "neutral", "sit": "happy", "sit-coffee": "happy", "typing": "determined",
             "sit-wave": "happy"}
count = {"svg": 0, "png": 0}


def save(path, svg, png_w=None):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(svg)
    count["svg"] += 1
    if png_w:
        cairosvg.svg2png(bytestring=svg.encode(), write_to=path[:-4] + ".png", output_width=png_w)
        count["png"] += 1


def model_sheet(c):
    W, H = 1800, 1160
    work, wk = c["outfits"]["work"], c["outfits"]["weekend"]
    o = [f'<rect width="{W}" height="{H}" fill="#FBF8F3"/>',
         f'<rect width="{W}" height="110" fill="{work["bg"]}"/>',
         f'<text x="48" y="58" font-family="{FONT}" font-size="42" font-weight="800" fill="#2B2233">{c["name"]}</text>',
         f'<text x="48" y="92" font-family="{FONT}" font-size="21" fill="#6B6475">'
         f'{c["work_name"]} at work  ·  character model sheet</text>',
         f'<text x="{W-48}" y="70" text-anchor="end" font-family="{FONT}" font-size="22" fill="#6B6475">Twin Star Codes</text>']
    # turnaround (work)
    o.append(f'<text x="48" y="160" font-family="{FONT}" font-size="22" font-weight="700" fill="#2B2233">TURNAROUND · WORK</text>')
    # height guide
    for k in range(6):
        y = 170 + (50 + k * 110) * 416 / 640
        o.append(f'<path d="M30 {y:.0f} L960 {y:.0f}" stroke="#D9D3CB" stroke-width="1" stroke-dasharray="4 6"/>')
    for i, v in enumerate(VIEWS):
        x = 30 + i * 230
        o.append(f'<svg x="{x}" y="170" width="260" height="416" viewBox="0 0 400 640">{figure(c, "work", v, "stand", "neutral")}</svg>')
        o.append(f'<text x="{x+130}" y="606" text-anchor="middle" font-family="{FONT}" font-size="18" fill="#6B6475">{v}</text>')
    o.append(f'<text x="960" y="200" text-anchor="end" font-family="{FONT}" font-size="15" fill="#9A93A3">about 4.5 heads tall</text>')
    # weekend
    o.append(f'<text x="1010" y="160" font-family="{FONT}" font-size="22" font-weight="700" fill="#2B2233">WEEKEND</text>')
    for i, v in enumerate(["front", "three-quarter", "back"]):
        x = 990 + i * 200
        o.append(f'<svg x="{x}" y="170" width="260" height="416" viewBox="0 0 400 640">{figure(c, "weekend", v, "stand", "happy")}</svg>')
    # expressions
    o.append(f'<text x="48" y="660" font-family="{FONT}" font-size="22" font-weight="700" fill="#2B2233">EXPRESSIONS</text>')
    for i, ex in enumerate(EXPRESSIONS):
        x, y = 40 + (i % 8) * 140, 680 + (i // 8) * 200
        o.append(f'<svg x="{x}" y="{y}" width="130" height="130" viewBox="0 0 256 256">{bust(c, "work", ex[0])}</svg>')
        o.append(f'<text x="{x+65}" y="{y+154}" text-anchor="middle" font-family="{FONT}" font-size="16" fill="#6B6475">{ex[0]}</text>')
    # palette + notes
    px = 1200
    o.append(f'<text x="{px}" y="660" font-family="{FONT}" font-size="22" font-weight="700" fill="#2B2233">PALETTE</text>')
    sw = [("hair", c["hair"]), ("skin", c["face"]), ("blush", c["blush"]), ("mouth", c["mouth"]),
          ("work top", work["jacket"]), ("work bottom", work["bottom"]), ("weekend top", wk["jacket"]), ("weekend bottom", wk["bottom"])]
    if c["glasses"]:
        sw.insert(2, ("glasses", c["glasses"]))
    for i, (n, col) in enumerate(sw):
        x, y = px + (i % 3) * 190, 680 + (i // 3) * 70
        o.append(f'<rect x="{x}" y="{y}" width="48" height="48" rx="10" fill="{col}" stroke="#D9D3CB"/>')
        o.append(f'<text x="{x+58}" y="{y+22}" font-family="{FONT}" font-size="15" fill="#2B2233">{n}</text>')
        o.append(f'<text x="{x+58}" y="{y+42}" font-family="{FONT}" font-size="13" fill="#9A93A3">{col}</text>')
    notes = NOTES[c["id"]]
    o.append(f'<text x="{px}" y="910" font-family="{FONT}" font-size="22" font-weight="700" fill="#2B2233">ALWAYS KEEP</text>')
    for i, n in enumerate(notes):
        o.append(f'<text x="{px}" y="{946 + i*30}" font-family="{FONT}" font-size="17" fill="#2B2233">•  {n}</text>')
    return svg_doc(W, H, "\n".join(o), f"{c['name']} model sheet")


NOTES = {
    "mori-mori": ["Blunt black bob with full bangs", "Round brown glasses, always on", "Saekdong striped bag strap, left shoulder",
                  "Small leaf: lapel pin at work, sweater at weekends", "Warm peach backgrounds", "Never romantic, always friendly"],
    "tomi": ["Short dark hair with a little gray", "Thick dark mustache: the signature", "Short, even stubble",
             "Work (Thomas): black blazer, white shirt, black trousers",
             "Weekend (Tomi): deep teal coat, cream sweater, khakis", "Broad build, warm friendly smile"],
    "mumu": ["High bun with a silver kanzashi and red bead", "Closed, smiling eyes with a lash flick", "Small silver earrings",
             "Work: black, white and grey, sharp lines", "Weekend: pink tweed with dotted white trim", "Never romantic, always friendly"],
}

manifest = {"characters": {}, "scenes": {}, "samples": {}}
for cid, c in CHARS.items():
    base = os.path.join(OUT, cid)
    m = manifest["characters"][cid] = {"turnaround": [], "expressions": [], "poses": []}
    save(f"{base}/model-sheet.svg", model_sheet(c), 1800)
    for outfit in c["outfits"]:
        for v in VIEWS:
            p = f"{base}/turnaround/{outfit}-{v}.svg"
            save(p, figure_svg(c, outfit, v, "stand", "neutral"), 800); m["turnaround"].append(p[len(OUT)+1:])
        for ex in EXPRESSIONS:
            p = f"{base}/expressions/{outfit}/{ex[0]}.svg"
            save(p, bust_svg(c, outfit, ex[0]), 512); m["expressions"].append(p[len(OUT)+1:])
            save(f"{base}/expressions/{outfit}/transparent/{ex[0]}.svg", bust_svg(c, outfit, ex[0], bg=False), 512)
        for pose in POSES:
            p = f"{base}/poses/{outfit}/{pose}.svg"
            save(p, figure_svg(c, outfit, "front", pose, POSE_EXPR[pose]), 800); m["poses"].append(p[len(OUT)+1:])
for name, (fn, desc) in SCENES.items():
    svg, anchors, desc = scene_svg(name)
    p = f"{OUT}/scenes/{name}.svg"
    save(p, svg, 1600)
    anchors = {k: v for k, v in anchors.items() if k != "front"}
    manifest["scenes"][name] = {"file": p[len(OUT)+1:], "description": desc, "anchors": anchors}
for n, sc, t, specs in SAMPLES:
    p = f"{OUT}/samples/{n}.svg"
    save(p, compose(sc, specs, t), 1600)
    manifest["samples"][n] = {"file": p[len(OUT)+1:], "title": t, "scene": sc, "characters": specs}
json.dump(manifest, open(f"{OUT}/manifest.json", "w"), indent=1)
print(count)
