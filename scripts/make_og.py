#!/usr/bin/env python3
"""Draws assets/og.png, the 1200x630 preview shown when the site link is shared. macOS fonts; needs Pillow."""
from PIL import Image, ImageDraw, ImageFont

F = "/System/Library/Fonts/Supplemental/"
font = lambda name, size: ImageFont.truetype(F + name, size)
W, H = 1200, 630
BG, TEXT, MUTED, LINE, ACCENT, TEAL = "#0b0d14", "#e9ecf5", "#99a1b8", "#262c3d", "#7c6cf5", "#38d9c4"

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
for x in range(W):                      # accent bar along the top
    t = x / W
    d.line([(x, 0), (x, 9)], fill=tuple(int(a + (b - a) * t) for a, b in zip((124, 108, 245), (56, 217, 196))))

d.rounded_rectangle([80, 72, 156, 148], 20, fill=ACCENT)
d.text((118, 110), "MH", font=font("Arial Bold.ttf", 32), fill="white", anchor="mm")
d.text((178, 92), "Mohamed Hashim", font=font("Arial Bold.ttf", 36), fill=TEXT, anchor="lm")
d.text((178, 130), "Flutter Developer", font=font("Arial.ttf", 25), fill=MUTED, anchor="lm")

head = font("Arial Bold.ttf", 68)
d.text((80, 215), "I ship Flutter apps that", font=head, fill=TEXT)
d.text((80, 300), "real customers", font=head, fill=TEAL)
d.text((80 + d.textlength("real customers ", font=head), 300), "use daily.", font=head, fill=TEXT)
d.text((80, 415), "9 apps live on the App Store and Google Play", font=font("Arial.ttf", 30), fill=MUTED)

x, chip = 80, font("Arial.ttf", 23)
for label in ["E-commerce", "Auctions", "Delivery & drivers", "Real-time", "Payments"]:
    w = d.textlength(label, font=chip) + 40
    d.rounded_rectangle([x, 490, x + w, 540], 25, outline=LINE, width=2)
    d.text((x + w / 2, 515), label, font=chip, fill=TEXT, anchor="mm")
    x += w + 14
d.text((80, 590), "mohashim149.github.io", font=font("Arial.ttf", 22), fill=ACCENT, anchor="lm")
img.save("assets/og.png", optimize=True)
