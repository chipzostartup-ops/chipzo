"""Draws brand/share-image.png (1200x630), the link preview picture used by the blog theme.
    py brand/make_share_image.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

NAVY, BLUE, ORANGE, WHITE, SOFT = "#0A2540", "#07549B", "#F5821F", "#FFFFFF", "#C9DCF2"
BOLD, REG = "C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/segoeui.ttf"

img = Image.new("RGB", (1200, 630), NAVY)
d = ImageDraw.Draw(img)
f = lambda p, s: ImageFont.truetype(p, s)

# a simple chip with traces on the right
for y in (205, 265, 325, 385):
    d.line([(850, y), (905, y)], fill=BLUE, width=8)
    d.line([(1095, y), (1150, y)], fill=ORANGE, width=8)
for x in (940, 1000, 1060):
    d.line([(x, 112), (x, 165)], fill=ORANGE, width=8)
    d.line([(x, 425), (x, 478)], fill=BLUE, width=8)
d.rounded_rectangle([905, 165, 1095, 425], radius=22, fill=BLUE)
d.rounded_rectangle([945, 240, 1055, 350], radius=10, outline=WHITE, width=6)

d.text((80, 90), "CHIPZO", font=f(BOLD, 54), fill=ORANGE)
for i, line in enumerate(("VLSI Interview Prep", "& Career Guides")):
    d.text((80, 200 + i * 92), line, font=f(BOLD, 72), fill=WHITE)
d.text((80, 420), "For ECE students and VLSI freshers", font=f(REG, 36), fill=SOFT)
d.rectangle([80, 500, 260, 508], fill=ORANGE)
d.text((80, 530), "chipzovlsi.blogspot.com", font=f(REG, 32), fill=SOFT)
img.save(Path(__file__).with_name("share-image.png"), optimize=True)
