"""Image editing and multi-image composition with the Nano Banana API.

    INPUT_IMAGE_URL=https://example.com/photo.jpg python examples/edit.py
"""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from nano_banana import NanoBanana, download  # noqa: E402

source = os.environ.get("INPUT_IMAGE_URL")
if not source:
    sys.exit("Set INPUT_IMAGE_URL to a public https image URL (or pass base64 in images=[...])")

nb = NanoBanana()
image = nb.edit(
    "Keep the subject and composition exactly; change the lighting to a warm golden-hour sunset",
    images=[source],      # up to 10 reference images for Pro / 2.x
    model="pro",
    quality="2k",
)
print(image["result_image_url"])
print("saved:", download(image["result_image_url"], "edited.png"))
