# Character kits: Mori Mori, Mumu and Tomi

Source for the cartoon art in `public/characters/`. Drawn in the same flat style as the team avatars.

- `tools/rig.py` draws the characters from parts: 4 views, 16 expressions, 18 poses, work and weekend outfits.
- `tools/scenes.py` draws 14 generic backgrounds (10 everyday places, 4 plain backdrops).
- `tools/compose.py` puts characters into a scene and writes an SVG (and a PNG if `cairosvg` is installed).
- `tools/build.py` rebuilds the full kit; `tools/samples.py` lists the 10 sample scenes.

Make a new blog image:

```
pip install cairosvg
cd design/characters/tools
python3 compose.py park-bench out.svg mori-mori:weekend:sit-wave:excited@700,seat,0.9 mumu:weekend:sit:happy@920,seat,0.9
```

Names, outfits, poses and expressions are listed at the top of `rig.py` (`POSES`, `EXPRESSIONS`). Scenes are in `scenes.py` (`SCENES`).

What's in `public/characters/`:

| Path | Format |
|---|---|
| `samples/` | 18 finished scenes, 1200 x 675 JPG, good as post hero images |
| `scenes/` | 14 empty backgrounds, 1200 x 675 JPG |
| `model-sheets/` | One reference page per character |
| `<character>/poses/<outfit>/` | Full-body poses, transparent SVG |
| `<character>/expressions/<outfit>/` | Bust portraits, transparent SVG |
| `<character>/turnaround/` | Front, three-quarter, side and back, transparent SVG |

All settings are generic, original places, and the characters stay friendly and non-romantic.
