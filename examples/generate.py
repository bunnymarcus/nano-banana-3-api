"""Text-to-image with the Nano Banana API.  python examples/generate.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from nano_banana import NanoBanana, download  # noqa: E402

nb = NanoBanana()
image = nb.generate(
    "A tiny glass greenhouse on a mossy forest floor, morning light, macro photo",
    model="pro",          # Nano Banana Pro; "nano-banana-3" as soon as it is live on Runblob
    quality="2k",         # standard | 2k | 4k
    aspect_ratio="16:9",
)
print(image["result_image_url"])
print("saved:", download(image["result_image_url"], "greenhouse.png"))
