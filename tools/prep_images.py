"""Prepare theme images for upload to Shopify.

Reads raw images from images-raw/, crops and resizes each one to the shape
listed in ADMIN-SETUP.md (step 26), and saves the result in images-ready/.

Photos are centre-cropped to their shape and saved as compressed JPGs.
Logos, icons, badges and illustrations keep their transparency, so they are
scaled to fit (never cropped) and saved as PNGs.

Name each raw file after the image it is for (any of .jpg, .jpeg, .png,
.webp, .tif or .tiff). Run with --list to print every expected file name.

Usage, from the project root:
    py tools/prep_images.py
    py tools/prep_images.py --list
    py tools/prep_images.py --src images-raw --out images-ready
"""

import argparse
import sys
from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageOps

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff"}
JPG_QUALITY = 82


@dataclass(frozen=True)
class Spec:
    description: str
    width: int
    height: int
    # "crop": centre-crop to fill width x height, save as JPG.
    # "fit": scale to fit inside width x height, keep transparency, save as PNG.
    # "fit_square": as "fit", then centre on a transparent square canvas.
    mode: str = "crop"
    required: bool = True

    @property
    def shape(self) -> str:
        if self.width == self.height:
            return "square"
        return "landscape" if self.width > self.height else "portrait"


PRODUCT_HANDLES = [
    "tasting-set",
    "hilltop-house-blend",
    "night-shift-espresso",
    "ethiopia-gedeo-washed",
    "colombia-huila-las-flores",
    "kenya-kirinyaga-aa",
    "guatemala-huehuetenango",
    "sumatra-gayo",
    "peru-swiss-water-decaf",
]
TILES = ["shop-coffee", "our-story", "start-a-subscription", "read-the-guides", "get-in-touch"]
BREW_METHODS = ["pour-over", "espresso", "aeropress", "moka-pot", "cafetiere", "chemex"]

# File name (without extension) -> how to prepare it. Order matches ADMIN-SETUP.md.
SPECS: dict[str, Spec] = {
    **{
        f"product-{handle}": Spec(f"Product photo: {handle}", 2048, 2048)
        for handle in PRODUCT_HANDLES
    },
    "logo": Spec("Header logo", 1200, 400, mode="fit", required=False),
    "favicon": Spec("Favicon", 512, 512, mode="fit_square", required=False),
    "footer-logo": Spec("Footer logo (light version)", 1200, 400, mode="fit", required=False),
    "hero": Spec("Home page hero", 2400, 1200),
    "hero-mobile": Spec("Home page hero, mobile", 1200, 1200, required=False),
    "feature-banner": Spec("Feature banner slide", 2400, 1200),
    "feature-banner-mobile": Spec("Feature banner slide, mobile", 1200, 1200, required=False),
    "never-run-out": Spec("Steps with image photo", 1800, 1200),
    "never-run-out-illustration": Spec(
        "Steps with image illustration", 800, 800, mode="fit_square", required=False
    ),
    "carousel-background": Spec("Product carousel background", 2400, 1200, required=False),
    **{
        f"tile-{tile}": Spec(f"Explore tile: {tile} (home and product page)", 1000, 1430)
        for tile in TILES
    },
    "about-illustration": Spec(
        "Product page About illustration", 800, 1100, mode="fit", required=False
    ),
    "how-to-brew-background": Spec("Product page How to brew background", 2400, 1200),
    **{
        f"icon-{method}": Spec(
            f"Brew method icon: {method}", 256, 256, mode="fit_square", required=False
        )
        for method in BREW_METHODS
    },
    "contact": Spec("Contact page photo (4:5)", 1200, 1500),
    # About page. Prefixed so they don't clash with the product page's about-illustration.
    "about-page-hero": Spec("About page hero", 2400, 1200),
    "about-page-hero-mobile": Spec("About page hero, mobile", 1200, 1200, required=False),
    "about-page-intro": Spec("About page intro photo", 1600, 800),
    "about-page-how-we-work": Spec("About page How we work photo", 1500, 1500),
    "about-page-history": Spec("About page History photo", 1500, 1500),
    **{
        f"about-page-photo-{number}": Spec(f"About page slideshow photo {number}", 2400, 1000)
        for number in (1, 2, 3)
    },
}

# Any number of footer badges: badge-<name>, for example badge-organic.
BADGE_PREFIX = "badge-"
BADGE_SPEC = Spec("Footer badge", 400, 400, mode="fit_square", required=False)


def spec_for(stem: str) -> Spec | None:
    if stem in SPECS:
        return SPECS[stem]
    if stem.startswith(BADGE_PREFIX) and len(stem) > len(BADGE_PREFIX):
        return BADGE_SPEC
    return None


def crop_to_fill(image: Image.Image, width: int, height: int) -> Image.Image:
    """Centre-crop to the target ratio, then scale down (never up) to the target size."""
    target_ratio = width / height
    if image.width / image.height > target_ratio:
        crop_width = round(image.height * target_ratio)
        left = (image.width - crop_width) // 2
        image = image.crop((left, 0, left + crop_width, image.height))
    else:
        crop_height = round(image.width / target_ratio)
        top = (image.height - crop_height) // 2
        image = image.crop((0, top, image.width, top + crop_height))
    if image.width > width:
        image = image.resize((width, height), Image.Resampling.LANCZOS)
    return image


def fit_inside(image: Image.Image, width: int, height: int) -> Image.Image:
    image = image.copy()
    image.thumbnail((width, height), Image.Resampling.LANCZOS)
    return image


def pad_to_square(image: Image.Image) -> Image.Image:
    side = max(image.size)
    canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    canvas.paste(image, ((side - image.width) // 2, (side - image.height) // 2))
    return canvas


def to_rgb(image: Image.Image) -> Image.Image:
    """Flatten any transparency onto white so the image can be saved as a JPG."""
    if image.mode in ("RGBA", "LA", "P"):
        image = image.convert("RGBA")
        background = Image.new("RGB", image.size, (255, 255, 255))
        background.paste(image, mask=image.getchannel("A"))
        return background
    return image.convert("RGB")


def prepare(source: Path, stem: str, spec: Spec, out_dir: Path) -> tuple[Path, list[str]]:
    warnings = []
    with Image.open(source) as opened:
        # Apply the camera's rotation before cropping, then drop the EXIF data.
        image = ImageOps.exif_transpose(opened)
        icc_profile = opened.info.get("icc_profile")

    if spec.mode == "crop":
        image = crop_to_fill(to_rgb(image), spec.width, spec.height)
        if image.width < spec.width:
            warnings.append(
                f"smaller than the recommended {spec.width} x {spec.height}px, "
                f"saved at {image.width} x {image.height}px"
            )
        target = out_dir / f"{stem}.jpg"
        save_options = {"quality": JPG_QUALITY, "optimize": True, "progressive": True}
        if icc_profile:
            save_options["icc_profile"] = icc_profile
        image.save(target, "JPEG", **save_options)
    else:
        image = fit_inside(image.convert("RGBA"), spec.width, spec.height)
        if spec.mode == "fit_square":
            image = pad_to_square(image)
        if source.suffix.lower() in (".jpg", ".jpeg"):
            warnings.append("JPGs have no transparency, so use a transparent PNG if you can")
        target = out_dir / f"{stem}.png"
        image.save(target, "PNG", optimize=True)

    return target, warnings


def print_list() -> None:
    print("Name each raw file like this (any of " + ", ".join(sorted(RAW_EXTENSIONS)) + "):\n")
    for stem, spec in SPECS.items():
        output = "png" if spec.mode != "crop" else "jpg"
        need = "required" if spec.required else "optional"
        print(f"  {stem:<36} {spec.shape:<9} -> {spec.width} x {spec.height} {output}  ({need})")
    print(f"  {BADGE_PREFIX + '<name>':<36} square    -> 400 x 400 png  (optional, any number)")


def main() -> int:
    parser = argparse.ArgumentParser(description="Crop and resize theme images for Shopify.")
    parser.add_argument("--src", type=Path, default=PROJECT_ROOT / "images-raw")
    parser.add_argument("--out", type=Path, default=PROJECT_ROOT / "images-ready")
    parser.add_argument("--list", action="store_true", help="print the expected file names")
    args = parser.parse_args()

    if args.list:
        print_list()
        return 0

    if not args.src.is_dir():
        print(f"No folder at {args.src}. Create it and add your images, or pass --src.")
        return 1
    args.out.mkdir(parents=True, exist_ok=True)

    done, skipped = set(), []
    for source in sorted(args.src.iterdir()):
        if not source.is_file() or source.suffix.lower() not in RAW_EXTENSIONS:
            continue
        stem = source.stem.lower()
        spec = spec_for(stem)
        if spec is None:
            skipped.append(source.name)
            continue
        if stem in done:
            print(f"  skipped  {source.name}: another file already used the name {stem}")
            continue
        try:
            target, warnings = prepare(source, stem, spec, args.out)
        except OSError as error:
            print(f"  failed   {source.name}: {error}")
            continue
        done.add(stem)
        print(f"  saved    {target.name}  ({spec.description}, {spec.shape})")
        for warning in warnings:
            print(f"           note: {warning}")

    if skipped:
        print("\nNot recognised (run with --list to see the expected names):")
        for name in skipped:
            print(f"  {name}")

    missing = [stem for stem, spec in SPECS.items() if spec.required and stem not in done]
    if missing:
        print("\nStill needed:")
        for stem in missing:
            print(f"  {stem}")

    print(f"\n{len(done)} image(s) saved to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
