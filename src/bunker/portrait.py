<<<<<<< HEAD
"""Draw images in the terminal with block characters.

"quad" mode paints four pixels per cell (2x2) using the quadrant glyphs, "half" mode two (1x2).
"""
=======
"""Draw images in the terminal with half-block characters (two pixels per cell)."""
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageFilter
from rich.color import Color
from rich.style import Style
from rich.text import Text

<<<<<<< HEAD
# Glyph for a 4-bit mask: 1 = upper left, 2 = upper right, 4 = lower left, 8 = lower right.
GLYPHS = " ▘▝▀▖▌▞▛▗▚▐▜▄▙▟█"

_styles: dict = {}


def _mean(pixels) -> tuple:
    n = len(pixels)
    return (sum(p[0] for p in pixels) // n, sum(p[1] for p in pixels) // n, sum(p[2] for p in pixels) // n)


def _cell(tl, tr, bl, br):
    """Best two-color split of four pixels, returned as (glyph, foreground, background)."""
    px = (tl, tr, bl, br)
    lum = [p[0] * 299 + p[1] * 587 + p[2] * 114 for p in px]
    order = sorted(range(4), key=lum.__getitem__)
    best = None
    for k in (1, 2, 3):
        low, high = order[:k], order[k:]
        fg, bg = _mean([px[i] for i in high]), _mean([px[i] for i in low])
        err = sum((px[i][c] - fg[c]) ** 2 for i in high for c in range(3))
        err += sum((px[i][c] - bg[c]) ** 2 for i in low for c in range(3))
        if best is None or err < best[0]:
            best = (err, sum(1 << i for i in high), fg, bg)
    _, mask, fg, bg = best
    return GLYPHS[mask], fg, bg


def load(width: int, box, path: Path, mode: str = "quad") -> list:
    """Return the cropped image as rows of (glyph, foreground, background), one per terminal cell."""
    img = Image.open(path).convert("RGB").crop(box)
    rows = max(1, round(width * img.height / img.width / 2))
    across = 2 if mode == "quad" else 1
    img = img.resize((width * across, rows * 2), Image.LANCZOS)
    img = img.filter(ImageFilter.UnsharpMask(radius=1.0, percent=70, threshold=3))
    px = img.load()
    if mode == "quad":
        return [
            [_cell(px[2 * x, 2 * y], px[2 * x + 1, 2 * y], px[2 * x, 2 * y + 1], px[2 * x + 1, 2 * y + 1]) for x in range(width)]
            for y in range(rows)
        ]
    return [[("▀", px[x, 2 * y], px[x, 2 * y + 1]) for x in range(width)] for y in range(rows)]
=======
_styles: dict = {}


def load(width: int, box, path: Path) -> list:
    """Return the cropped image as rows of (top, bottom) RGB pairs, one pair per terminal cell."""
    width -= width % 2
    img = Image.open(path).convert("RGB").crop(box)
    height = round(width * img.height / img.width)
    height -= height % 2
    img = img.resize((width, height), Image.LANCZOS)
    img = img.filter(ImageFilter.UnsharpMask(radius=1.0, percent=70, threshold=3))
    px = img.load()
    return [[(px[x, y], px[x, y + 1]) for x in range(width)] for y in range(0, height, 2)]
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a


def line(row) -> Text:
    out = Text(no_wrap=True, overflow="crop")
<<<<<<< HEAD
    for glyph, fg, bg in row:
        key = (fg, bg)
        if key not in _styles:
            _styles[key] = Style(color=Color.from_rgb(*fg), bgcolor=Color.from_rgb(*bg))
        out.append(glyph, _styles[key])
    return out


def render(width: int, box, path: Path, mode: str = "quad") -> Text:
    rows = load(width, box, path, mode)
=======
    for pair in row:
        if pair not in _styles:
            _styles[pair] = Style(color=Color.from_rgb(*pair[0]), bgcolor=Color.from_rgb(*pair[1]))
        out.append("▀", _styles[pair])
    return out


def render(width: int, box, path: Path) -> Text:
    rows = load(width, box, path)
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
    out = Text(no_wrap=True)
    for i, row in enumerate(rows):
        out.append_text(line(row))
        if i < len(rows) - 1:
            out.append("\n")
    return out
