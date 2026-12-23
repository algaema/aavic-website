"""Stops the build if any photo still carries GPS location data.

This is a second line of defence. A photo that fails here is already in the
repository history, so it must also be removed from the history (HANDOVER.md).
"""
import pathlib, sys
from PIL import Image

root = pathlib.Path(__file__).resolve().parents[1]
bad = []
for folder in ("content", "static", "assets"):
    for f in (root / folder).rglob("*"):
        if f.suffix.lower() in {".jpg", ".jpeg", ".webp", ".png", ".tif", ".tiff"}:
            with Image.open(f) as im:
                if im.getexif().get_ifd(0x8825):
                    bad.append(f.relative_to(root))
        elif f.suffix.lower() in {".heic", ".heif"}:
            bad.append(f"{f.relative_to(root)} (HEIC: convert to JPEG or WebP first)")
for f in bad:
    print("Location data or unsupported format:", f)
sys.exit(1 if bad else 0)
