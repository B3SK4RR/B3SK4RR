"""Render the single animated panel in the GitHub profile README.

Run with Pillow installed: python tools/render_profile.py
"""

from __future__ import annotations

import math
import random
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
SOURCE = ASSETS / "b3sk4r-logo.png"
TARGET = ASSETS / "profile.gif"
WIDTH, HEIGHT = 1000, 1120
FRAMES = 72
FRAME_MS = 60

FONT_PATH = Path("C:/Windows/Fonts/consola.ttf")
BOLD_PATH = Path("C:/Windows/Fonts/consolab.ttf")
if not FONT_PATH.exists():
    FONT_PATH = Path("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf")
if not BOLD_PATH.exists():
    BOLD_PATH = Path("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf")
FONT_12 = ImageFont.truetype(str(FONT_PATH), 12)
FONT_14 = ImageFont.truetype(str(FONT_PATH), 14)
FONT_16 = ImageFont.truetype(str(FONT_PATH), 16)
FONT_18 = ImageFont.truetype(str(FONT_PATH), 18)
TITLE_FONT = ImageFont.truetype(str(BOLD_PATH), 31)

logo = Image.open(SOURCE).convert("RGBA").resize((750, 226), Image.Resampling.NEAREST)
logo_alpha = logo.getchannel("A")
logo_ghost = Image.new("RGB", logo.size, (139, 173, 188))

SECTIONS = (
    ("01 / WHOAMI", 408, ("security researcher", "network tinkerer", "tool builder")),
    ("02 / BUILD", 640, ("Anything",)),
    ("03 / BREAK", 872, ("Everything",)),
)


def pixel_title(value: str) -> Image.Image:
    bbox = TITLE_FONT.getbbox(value)
    small = Image.new("L", (bbox[2] - bbox[0] + 8, 48), 0)
    ImageDraw.Draw(small).text((4, -bbox[1] + 5), value, font=TITLE_FONT, fill=255)
    return small.resize((small.width * 2, small.height * 2), Image.Resampling.NEAREST)


titles = [(pixel_title(label.split(" / ")[1]), y) for label, y, _ in SECTIONS]
rng = random.Random(1337)
STREAM_TOP, STREAM_BOTTOM = 76, 1080
STREAM_HEIGHT = STREAM_BOTTOM - STREAM_TOP
particles = []
for x in rng.sample(range(58, 942, 12), 64):
    # Spread the uninterrupted streams across the full width of the panel.
    particles.append((x, rng.randrange(STREAM_HEIGHT), rng.randint(4, 9),
                      tuple(rng.choice("01.*") for _ in range(9)), rng.randint(10, 14)))
drips = [(rng.randint(134, 865), rng.randint(300, 330), rng.randint(15, 58), rng.randint(0, FRAMES - 1)) for _ in range(90)]


def base_layer() -> Image.Image:
    image = Image.new("RGB", (WIDTH, HEIGHT), (8, 13, 19))
    draw = ImageDraw.Draw(image)
    draw.rectangle((24, 24, 975, 1095), fill=(13, 20, 30), outline=(112, 132, 150), width=2)
    draw.rectangle((25, 25, 974, 74), fill=(21, 30, 42))
    for y in (74, 390, 622, 854, 1080):
        draw.line((25, y, 975, y), fill=(92, 113, 130), width=1)
    draw.line((24, 24, 62, 24), fill=(152, 198, 206), width=3)
    draw.line((24, 24, 24, 56), fill=(152, 198, 206), width=3)
    draw.line((975, 24, 937, 24), fill=(194, 175, 201), width=3)
    draw.line((975, 24, 975, 56), fill=(194, 175, 201), width=3)
    draw.line((24, 1095, 65, 1095), fill=(152, 198, 206), width=3)
    draw.line((975, 1095, 934, 1095), fill=(194, 175, 201), width=3)
    draw.line((45, 80, 45, 1079), fill=(65, 88, 106), width=1)
    draw.line((955, 80, 955, 1079), fill=(83, 82, 102), width=1)
    return image


def draw_labels(image: Image.Image) -> None:
    draw = ImageDraw.Draw(image)
    draw.text((49, 42), "●  TAG://B3SK4R", font=FONT_16, fill=(168, 212, 215))
    draw.text((711, 42), "ALL CITY  ::  0x1337", font=FONT_16, fill=(185, 201, 216))
    draw.text((125, 357), "SECURITY RESEARCH  ::  NETWORK INFRASTRUCTURE  ::  AGENTIC AI",
              font=FONT_14, fill=(197, 208, 220), stroke_width=2, stroke_fill=(13, 20, 30))
    for label, y, lines in SECTIONS:
        draw.text((67, y + 15), label, font=FONT_14, fill=(162, 206, 211),
                  stroke_width=2, stroke_fill=(13, 20, 30))
        for i, line in enumerate(lines):
            line_y = y + (77 if len(lines) > 1 else 109) + i * 31
            draw.text((477, line_y), f"> {line}", font=FONT_18, fill=(208, 218, 227),
                      stroke_width=2, stroke_fill=(13, 20, 30))
    draw.text((55, 1084), "B3SK4R  /  SIGNAL FOUND", font=FONT_12, fill=(157, 181, 194))
    draw.text((798, 1084), "[ was here * ]", font=FONT_12, fill=(185, 174, 193))


background = base_layer()
images: list[Image.Image] = []
for index in range(FRAMES):
    phase = 2 * math.pi * index / FRAMES
    image = background.copy()
    draw = ImageDraw.Draw(image)

    # Every stream crosses the entire image. A stream returns to its starting
    # position after exactly one cycle; the top and bottom fade hide the wrap.
    for x, seed, length, chars, size in particles:
        font = ImageFont.truetype(str(FONT_PATH), size)
        head = seed + index * STREAM_HEIGHT / FRAMES
        for step in range(length):
            y = STREAM_TOP + ((head - step * 18) % STREAM_HEIGHT)
            edge_fade = max(0, min(1, (y - STREAM_TOP) / 52, (STREAM_BOTTOM - y) / 52))
            trail_fade = 1 - step / length
            shade = round(18 + edge_fade * trail_fade * 90)
            draw.text((x, y), chars[step], font=font,
                      fill=(shade, min(255, shade + 12), min(255, shade + 22)))

    draw_labels(image)

    bob = round(3 * math.sin(phase))
    ghost_alpha = ImageChops.multiply(logo_alpha, Image.new("L", logo.size, 30))
    image.paste(logo_ghost, (135, 111 + bob), ghost_alpha)
    image.paste(logo_ghost, (120, 108 + bob), ghost_alpha)
    image.paste(logo, (126, 105 + bob), logo)

    draw = ImageDraw.Draw(image)
    for x, y, length, offset in drips:
        local = phase + 2 * math.pi * offset / FRAMES
        current = round(length * (0.72 + 0.28 * math.sin(local)))
        for step in range(current):
            strength = 1 - step / max(current, 1)
            shade = round(20 + 107 * strength)
            draw.point((x, y + bob + step), fill=(shade, min(255, shade + 10), min(255, shade + 18)))

    for title, y in titles:
        drift = round(2 * math.sin(phase + y / 141))
        mask = ImageChops.multiply(title, Image.new("L", title.size, 28))
        image.paste((116, 149, 163), (82, y + 58 + drift, 82 + title.width, y + 58 + drift + title.height), mask)
        image.paste((204, 211, 218), (75, y + 54 + drift, 75 + title.width, y + 54 + drift + title.height), title)

    images.append(image)

palette = images[0].quantize(colors=96, method=Image.Quantize.MEDIANCUT)
frames = [im.quantize(palette=palette, dither=Image.Dither.NONE) for im in images]
frames[0].save(TARGET, save_all=True, append_images=frames[1:], duration=FRAME_MS, loop=0, optimize=True, disposal=2)
print(TARGET, TARGET.stat().st_size)
