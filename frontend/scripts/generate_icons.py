"""Generate the PWA PNG icons (run once; outputs are committed in public/).

Usage: python3 scripts/generate_icons.py   (requires Pillow)
"""

from pathlib import Path

from PIL import Image, ImageDraw

BG = (31, 27, 36)
GOLD = (201, 169, 110)
OUT = Path(__file__).resolve().parent.parent / "public"


def icon(size: int) -> Image.Image:
    img = Image.new("RGB", (size, size), BG)
    d = ImageDraw.Draw(img)
    s = size / 64
    # Generous padding so the maskable safe zone (80%) contains the bottle.
    d.rounded_rectangle([26 * s, 14 * s, 38 * s, 20 * s], radius=2 * s, fill=GOLD)
    d.rounded_rectangle([19 * s, 21 * s, 45 * s, 50 * s], radius=7 * s, fill=GOLD)
    return img


for name, size in (("pwa-192x192.png", 192), ("pwa-512x512.png", 512), ("apple-touch-icon.png", 180)):
    icon(size).save(OUT / name, optimize=True)
    print("wrote", name)
