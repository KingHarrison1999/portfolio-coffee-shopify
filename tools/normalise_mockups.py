"""Give every product bag mockup the same size and position.

Reads images-ready/<handle>-front.jpg and <handle>-angle.jpg, finds the bag (including its soft
shadow), crops tightly to it and centres it on a new 2048 x 2048 pure white canvas:

- front bags are scaled to exactly 78% of the canvas height
- angled bags are scaled to exactly 80% of the canvas width

The background that touches the image edges is set to pure white first, so no off-white
rectangle shows where the crop was. Pixels inside the bag are never changed.
Results go to images-ready/normalised/ with the same file names. The sources are only read.

Usage, from the project root:
    py tools/normalise_mockups.py
"""

import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SRC = PROJECT_ROOT / "images-ready"
OUT = SRC / "normalised"

CANVAS = 2048
FRONT_HEIGHT = round(CANVAS * 0.78)  # 1597
ANGLE_WIDTH = round(CANVAS * 0.80)  # 1638
# How far (0 to 255) a pixel's darkest channel can sit below white and still count as background.
# 2 keeps the faintest edge of the shadow, which starts at about 3.
BACKGROUND_TOLERANCE = 2
JPG_OPTIONS = {"quality": 100, "subsampling": 0, "optimize": True}


def whiten_background(image: Image.Image) -> tuple[Image.Image, tuple[int, int, int, int]]:
    """Set the near-white area joined to the image edges to pure white. Returns the image and the bag's box."""
    rgb = np.asarray(image.convert("RGB"))
    darkness = 255 - rgb.min(axis=2).astype(int)
    # copy() so the mask owns its pixels: fromarray shares the read-only array and floodfill would do nothing.
    near_white = Image.fromarray(np.where(darkness <= BACKGROUND_TOLERANCE, 255, 0).astype(np.uint8)).copy()
    # Flood from every edge pixel that is near white, so light areas inside the bag are left alone.
    w, h = near_white.size
    edge_points = [(x, 0) for x in range(w)] + [(x, h - 1) for x in range(w)]
    edge_points += [(0, y) for y in range(h)] + [(w - 1, y) for y in range(h)]
    for point in edge_points:
        if near_white.getpixel(point) == 255:
            ImageDraw.floodfill(near_white, point, 128)
    background = np.asarray(near_white) == 128

    cleaned = rgb.copy()
    cleaned[background] = 255
    ys, xs = np.where(~background)
    box = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
    return Image.fromarray(cleaned), box


def normalise(path: Path) -> dict:
    with Image.open(path) as opened:
        image, box = whiten_background(opened)
    bag = image.crop(box)

    if path.stem.endswith("-front"):
        scale = FRONT_HEIGHT / bag.height
        size = (round(bag.width * scale), FRONT_HEIGHT)
    else:
        scale = ANGLE_WIDTH / bag.width
        size = (ANGLE_WIDTH, round(bag.height * scale))
    bag = bag.resize(size, Image.Resampling.LANCZOS)

    canvas = Image.new("RGB", (CANVAS, CANVAS), (255, 255, 255))
    position = ((CANVAS - size[0]) // 2, (CANVAS - size[1]) // 2)
    canvas.paste(bag, position)
    canvas.save(OUT / path.name, "JPEG", **JPG_OPTIONS)
    return {"name": path.name, "source_box": box, "scale": scale, "size": size, "position": position}


def main() -> int:
    sources = sorted(SRC.glob("*-front.jpg")) + sorted(SRC.glob("*-angle.jpg"))
    if not sources:
        print(f"No *-front.jpg or *-angle.jpg files in {SRC}")
        return 1
    OUT.mkdir(exist_ok=True)
    for path in sources:
        r = normalise(path)
        print(
            f"  {r['name']:<40} bag {r['source_box'][2] - r['source_box'][0]} x "
            f"{r['source_box'][3] - r['source_box'][1]} -> {r['size'][0]} x {r['size'][1]} "
            f"(x{r['scale']:.3f}) at {r['position']}"
        )
    print(f"\n{len(sources)} image(s) saved to {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
