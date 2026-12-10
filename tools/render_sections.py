"""Render the animated section headers used by the profile README.

Run with Pillow installed: python tools/render_sections.py
"""

from __future__ import annotations

import math
import random
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
WIDTH, HEIGHT = 1100, 230
FRAMES = 36
FRAME_MS = 80

FONT_PATH = Path("C:/Windows/Fonts/consolab.ttf")
if not FONT_PATH.exists():
    FONT_PATH = Path("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf")
TITLE_FONT = ImageFont.truetype(str(FONT_PATH), 43)
SMALL_FONT = ImageFont.truetype(str(FONT_PATH), 15)
TINY_FONT = ImageFont.truetype(str(FONT_PATH), 12)

SECTIONS = (
    ("whoami", "01 / WHOAMI", "SECURITY :: NETWORKS :: AGENTS", "identity / curiosity / craft"),
    ("build", "02 / BUILD", "TOOLS :: MESH :: ORCHESTRATION", "from the sketch to the system"),
    ("break", "03 / BREAK", "CTF :: REVERSE ENGINEERING :: RESEARCH", "follow the evidence"),
)


def make_title(text: str) -> Image.Image:
    # Render at half size, then scale with nearest-neighbor pixels.
    bounds = TITLE_FONT.getbbox(text)
    low = Image.new("L", (bounds[2] - bounds[0] + 8, 58), 0)
    ImageDraw.Draw(low).text((4, -bounds[1] + 5), text, font=TITLE_FONT, fill=255)
    return low.resize((low.width * 2, low.height * 2), Image.Resampling.NEAREST)


def render_section(key: str, label: str, signal: str, subtitle: str) -> Path:
    title = make_title(label.split(" / ", 1)[1])
    rng = random.Random(sum(ord(c) for c in key) + 1337)
    particles = [
        (rng.randint(665, 1030), rng.randint(0, 119), rng.choice("01.*"), rng.randint(10, 14))
        for _ in range(32)
    ]
    drips = [
        (rng.randint(96, min(95 + title.width, 630)), rng.randint(128, 157), rng.randint(10, 47), rng.randint(0, FRAMES - 1))
        for _ in range(35)
    ]

    images: list[Image.Image] = []
    for frame_index in range(FRAMES):
        phase = 2 * math.pi * frame_index / FRAMES
        image = Image.new("RGB", (WIDTH, HEIGHT), (8, 13, 19))
        draw = ImageDraw.Draw(image)
        draw.rectangle((24, 17, 1075, 212), fill=(13, 20, 30), outline=(110, 130, 148), width=2)
        draw.rectangle((25, 18, 1074, 55), fill=(21, 30, 42))
        draw.line((25, 55, 1075, 55), fill=(83, 106, 122), width=1)
        draw.line((25, 185, 1075, 185), fill=(83, 106, 122), width=1)
        draw.line((25, 211, 65, 211), fill=(152, 198, 206), width=3)
        draw.line((1035, 211, 1075, 211), fill=(194, 175, 201), width=3)
        draw.text((43, 28), f"B3SK4R://{key.upper()}", font=SMALL_FONT, fill=(168, 212, 215))
        draw.text((773, 28), "ALL CITY  ::  0x1337", font=SMALL_FONT, fill=(185, 201, 216))
        draw.text((44, 191), subtitle, font=TINY_FONT, fill=(156, 179, 194))
        draw.text((720, 191), signal, font=TINY_FONT, fill=(202, 212, 224))

        # The particles travel exactly one field height during the cycle.
        # Dimming at the edges hides their re-entry, including the loop seam.
        for x, seed_y, char, size in particles:
            y = 62 + ((seed_y + frame_index * 120 / FRAMES) % 120)
            fade = max(0, min(1, (y - 62) / 18, (182 - y) / 18))
            shade = round(20 + fade * 115)
            font = ImageFont.truetype(str(FONT_PATH), size)
            draw.text((x, y), char, font=font, fill=(shade, min(255, shade + 12), min(255, shade + 22)))

        bob = round(2 * math.sin(phase))
        # Ghost copies provide the print offset of the main B3SK4R banner.
        ghost = Image.new("RGB", title.size, (100, 131, 146))
        foreground = Image.new("RGB", title.size, (202, 208, 215))
        image.paste(ghost, (79, 68 + bob), ImageChops.multiply(title, Image.new("L", title.size, 32)))
        image.paste(ghost, (68, 65 + bob), ImageChops.multiply(title, Image.new("L", title.size, 24)))
        image.paste(foreground, (73, 63 + bob), title)

        draw = ImageDraw.Draw(image)
        for x, y, length, offset in drips:
            local = phase + 2 * math.pi * offset / FRAMES
            current = round(length * (0.76 + 0.24 * math.sin(local)))
            for step in range(current):
                alpha = 1 - step / max(current, 1)
                shade = round(20 + alpha * 100)
                draw.point((x, y + bob + step), fill=(shade, min(255, shade + 9), min(255, shade + 18)))

        images.append(image)

    palette = images[0].quantize(colors=96, method=Image.Quantize.MEDIANCUT)
    frames = [im.quantize(palette=palette, dither=Image.Dither.NONE) for im in images]
    path = ASSETS / f"{key}.gif"
    frames[0].save(path, save_all=True, append_images=frames[1:], duration=FRAME_MS, loop=0, optimize=True, disposal=2)
    return path


if __name__ == "__main__":
    ASSETS.mkdir(parents=True, exist_ok=True)
    for section in SECTIONS:
        path = render_section(*section)
        print(path.name, path.stat().st_size)
