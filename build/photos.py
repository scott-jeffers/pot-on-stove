"""Crop the photos for the web, convert to sRGB and drop all metadata.

Usage: python3 build/photos.py ORIGINALS_DIR
"""
import glob
import io
import os
import sys

from PIL import Image, ImageCms, ImageOps

OUT = os.path.join(os.path.dirname(__file__), "..", "site", "img")
# name: (original, width it is scaled to, crop left, crop top); every crop is 1160x870
CROPS = {
    "big": ("IMG_7300", 2000, 300, 400),
    "small": ("IMG_7299", 2000, 400, 540),
    "none": ("IMG_7297", 1500, 180, 470),
    "knob-left": ("20261226_024214", 2000, 500, 560),
    "knob-right": ("20261226_024222", 2000, 560, 650),
}


def load(folder, stem):
    im = Image.open(glob.glob(os.path.join(folder, f"*{stem}.jpeg"))[0])
    icc = im.info.get("icc_profile")
    im = ImageOps.exif_transpose(im).convert("RGB")
    if icc:
        im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), ImageCms.createProfile("sRGB"))
    return im


for name, (stem, width, x, y) in CROPS.items():
    im = load(sys.argv[1], stem)
    im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS).crop((x, y, x + 1160, y + 870))
    clean = Image.frombytes("RGB", im.size, im.tobytes())  # new image, so no EXIF or GPS
    clean.save(os.path.join(OUT, f"{name}.jpg"), quality=80, progressive=True)
