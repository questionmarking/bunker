"""Draw images in the terminal with half-block characters (two pixels per cell)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageFilter
from rich.color import Color
from rich.style import Style
from rich.text import Text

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


def line(row) -> Text:
    out = Text(no_wrap=True, overflow="crop")
    for pair in row:
        if pair not in _styles:
            _styles[pair] = Style(color=Color.from_rgb(*pair[0]), bgcolor=Color.from_rgb(*pair[1]))
        out.append("▀", _styles[pair])
    return out


def render(width: int, box, path: Path) -> Text:
    rows = load(width, box, path)
    out = Text(no_wrap=True)
    for i, row in enumerate(rows):
        out.append_text(line(row))
        if i < len(rows) - 1:
            out.append("\n")
    return out
