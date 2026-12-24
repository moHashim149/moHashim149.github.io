#!/usr/bin/env python3
"""Draws the MH apple-touch-icon.png (favicon.svg is hand-written). macOS fonts; needs Pillow."""
from PIL import Image, ImageDraw, ImageFont

# Full square, no rounded corners: Google crops search icons to a circle.
img = Image.new("RGB", (192, 192), "#6c5ce7")
font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 90)
ImageDraw.Draw(img).text((96, 96), "MH", font=font, fill="white", anchor="mm")
img.resize((180, 180), Image.LANCZOS).save("assets/apple-touch-icon.png")
