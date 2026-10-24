"""Make coffee bag labels for product mockups.

Reads content/coffee/products.csv and draws one label per product as a
transparent 1500 x 2000 px PNG (3:4), saved to mockups/labels/<handle>.png.

Colours and fonts follow BRAND.md: navy text, a yellow roast band with navy
text, gold for small details, Source Sans 3 throughout. The background is
left transparent so a label can sit on any light bag (white, cream or kraft).
Navy text will not read on a dark bag.

Source Sans 3 is not bundled with the repo. Download the static TTFs
(SourceSans3-Regular.ttf, SourceSans3-Bold.ttf, SourceSans3-Black.ttf) from
github.com/adobe-fonts/source-sans (release/TTF) into a folder and pass it
with --fonts.

Usage, from the project root:
    py tools/make_labels.py --fonts path/to/fonts
    py tools/make_labels.py --fonts path/to/fonts --out mockups/labels
"""

import argparse
import csv
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = PROJECT_ROOT / "content" / "coffee" / "products.csv"

WIDTH, HEIGHT = 1500, 2000
MARGIN = 160  # generous side margin so nothing sits near the bag seams

# Brand colours from BRAND.md.
NAVY = (0, 40, 87, 255)
YELLOW = (252, 182, 0, 255)
GOLD = (120, 109, 85, 255)

ROAST_SCALE = ["Light", "Medium-light", "Medium", "Medium-dark", "Dark"]

# The Tasting Set has no single origin, roast or set of notes, so its label
# uses wording from its product description instead.
TASTING_SET = {
    "origin": "Three coffees, chosen each week",
    "roast": "Light to dark",
    "notes": ["Floral and bright", "Sweet and balanced", "Rich and chocolatey"],
    "weight": "3 x 100g",
}


class Fonts:
    def __init__(self, folder):
        self.folder = Path(folder)
        for name in ("Regular", "Bold", "Black"):
            if not (self.folder / f"SourceSans3-{name}.ttf").exists():
                sys.exit(f"Missing SourceSans3-{name}.ttf in {self.folder}")

    def get(self, weight, size):
        return ImageFont.truetype(str(self.folder / f"SourceSans3-{weight}.ttf"), size)


def text_width(draw, text, font, tracking=0):
    if not tracking:
        return draw.textlength(text, font=font)
    return sum(draw.textlength(c, font=font) for c in text) + tracking * (len(text) - 1)


def draw_centred(draw, y, text, font, fill=NAVY, tracking=0):
    """Draw one line centred horizontally with its top at y. Returns the line height."""
    ascent, descent = font.getmetrics()
    x = (WIDTH - text_width(draw, text, font, tracking)) / 2
    if not tracking:
        draw.text((x, y), text, font=font, fill=fill)
    else:
        for c in text:
            draw.text((x, y), c, font=font, fill=fill)
            x += draw.textlength(c, font=font) + tracking
    return ascent + descent


def wrap(draw, text, font, max_width):
    lines, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if draw.textlength(trial, font=font) <= max_width or not line:
            line = trial
        else:
            lines.append(line)
            line = word
    lines.append(line)
    return lines


def balance(draw, text, font, max_width):
    """Split names of three or more words, or any that overflow, into two even lines."""
    words = text.split()
    if len(words) < 2 or (len(words) < 3 and draw.textlength(text, font=font) <= max_width):
        return [text]
    splits = [(" ".join(words[:i]), " ".join(words[i:])) for i in range(1, len(words))]
    return list(min(splits, key=lambda s: max(draw.textlength(l, font=font) for l in s)))


def fit(draw, fonts, weight, text, size, max_width, max_lines):
    """Largest font (starting at size) where text wraps into max_lines and fits the width."""
    while size > 20:
        font = fonts.get(weight, size)
        lines = wrap(draw, text, font, max_width)
        if len(lines) <= max_lines and all(draw.textlength(l, font=font) <= max_width for l in lines):
            return font, lines
        size -= 4
    return font, lines


def roast_dots(draw, cx, y, roast, size=34, gap=26):
    """Five dots on a light-to-dark scale, filled up to the roast level."""
    if roast in ROAST_SCALE:
        filled = range(ROAST_SCALE.index(roast) + 1)
    else:  # a range, as on the Tasting Set
        filled = range(len(ROAST_SCALE))
    total = len(ROAST_SCALE) * size + (len(ROAST_SCALE) - 1) * gap
    x = cx - total / 2
    for i in range(len(ROAST_SCALE)):
        box = (x, y, x + size, y + size)
        if i in filled:
            draw.ellipse(box, fill=NAVY)
        else:
            draw.ellipse(box, outline=NAVY, width=5)
        x += size + gap
    return size


def make_label(fonts, title, origin, roast, notes, weight):
    img = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    inner = WIDTH - 2 * MARGIN

    # Brand mark at the top.
    y = MARGIN
    y += draw_centred(draw, y, "DRIPSTER", fonts.get("Black", 132), tracking=26)
    y += 10
    draw_centred(draw, y, "COFFEE CO.", fonts.get("Bold", 52), fill=NAVY, tracking=24)
    brand_bottom = y + sum(fonts.get("Bold", 52).getmetrics())

    # Weight and origin town at the bottom, with a gold rule above.
    weight_font = fonts.get("Black", 108)
    small_font = fonts.get("Bold", 40)
    bottom = HEIGHT - MARGIN
    small_h = sum(small_font.getmetrics())
    weight_h = sum(weight_font.getmetrics())
    small_y = bottom - small_h
    weight_y = small_y - 8 - weight_h
    draw_centred(draw, weight_y, weight, weight_font)
    draw_centred(draw, small_y, "ROASTED IN BRISTOL", small_font, tracking=12)
    rule_bottom_y = weight_y - 50
    draw.rectangle((MARGIN + 220, rule_bottom_y, WIDTH - MARGIN - 220, rule_bottom_y + 5), fill=GOLD)

    rule_top_y = brand_bottom + 50
    draw.rectangle((MARGIN + 220, rule_top_y, WIDTH - MARGIN - 220, rule_top_y + 5), fill=GOLD)

    # Middle block, measured first and then centred between the two rules.
    title_lines = balance(draw, title, fonts.get("Bold", 132), inner - 60)
    title_font = fonts.get("Bold", 132)
    while max(draw.textlength(l, font=title_font) for l in title_lines) > inner - 60:
        title_font = fonts.get("Bold", title_font.size - 4)
    origin_font, origin_lines = fit(draw, fonts, "Regular", origin, 64, inner, 2)
    band_font = fonts.get("Black", 60)
    band_text = f"{roast.upper()} ROAST"
    band_h = 112
    label_font = fonts.get("Bold", 42)
    notes_font = fonts.get("Regular", 68)
    for note in notes:
        while draw.textlength(note, font=notes_font) > inner:
            notes_font = fonts.get("Regular", notes_font.size - 4)

    title_lh = int(title_font.size * 1.02)
    origin_lh = int(origin_font.size * 1.15)
    notes_lh = int(notes_font.size * 1.18)
    dots = 34
    gaps = [20, 44, 28, 56, 16]
    block_h = (
        title_lh * len(title_lines)
        + gaps[0]
        + origin_lh * len(origin_lines)
        + gaps[1]
        + band_h
        + gaps[2]
        + dots
        + gaps[3]
        + sum(label_font.getmetrics())
        + gaps[4]
        + notes_lh * len(notes)
    )
    area_top, area_bottom = rule_top_y + 5, rule_bottom_y
    y = area_top + (area_bottom - area_top - block_h) / 2

    for line in title_lines:
        draw_centred(draw, y, line, title_font)
        y += title_lh
    y += gaps[0]
    for line in origin_lines:
        draw_centred(draw, y, line, origin_font)
        y += origin_lh
    y += gaps[1]

    band_w = max(text_width(draw, band_text, band_font, 6) + 110, 680)
    draw.rectangle(((WIDTH - band_w) / 2, y, (WIDTH + band_w) / 2, y + band_h), fill=YELLOW)
    ascent, descent = band_font.getmetrics()
    cap_top = band_font.getbbox("R")[1]
    cap_h = band_font.getbbox("R")[3] - cap_top
    draw_centred(draw, y + (band_h - cap_h) / 2 - cap_top, band_text, band_font, tracking=6)
    y += band_h + gaps[2]

    roast_dots(draw, WIDTH / 2, y, roast, size=dots)
    y += dots + gaps[3]

    y += draw_centred(draw, y, "TASTING NOTES", label_font, fill=GOLD, tracking=14)
    y += gaps[4]
    for note in notes:
        draw_centred(draw, y, note, notes_font)
        y += notes_lh

    return img


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--fonts", required=True, help="folder holding the Source Sans 3 TTFs")
    parser.add_argument("--out", default=str(PROJECT_ROOT / "mockups" / "labels"))
    args = parser.parse_args()

    fonts = Fonts(args.fonts)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    with open(CSV_PATH, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    for row in rows:
        handle = row["URL handle"]
        if handle == "tasting-set":
            details = TASTING_SET
        else:
            details = {
                "origin": row["Origin (product.metafields.custom.origin)"],
                "roast": row["Roast level (product.metafields.custom.roast_level)"],
                "notes": [n.strip().capitalize() for n in row["Tasting notes (product.metafields.custom.tasting_notes)"].split(",")],
                "weight": row["Option1 value"],
            }
        img = make_label(fonts, row["Title"], **details)
        path = out / f"{handle}.png"
        img.save(path, optimize=True)
        print(f"Saved {path.relative_to(PROJECT_ROOT) if path.is_relative_to(PROJECT_ROOT) else path}")


if __name__ == "__main__":
    main()
