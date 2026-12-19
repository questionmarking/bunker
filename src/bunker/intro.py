"""Opening sequence: a large crop of the artwork scrolls past before the monitor starts."""
from __future__ import annotations

import time

from rich.console import Console
from rich.text import Text

from . import portrait
from .themes import Theme


def play(console: Console, theme: Theme, duration: float = 2.6, hold: float = 0.6, mode: str = "quad") -> None:
    rows = portrait.load(console.width - 1, theme.scene, theme.path, mode)
    pace = duration / len(rows)
    console.set_alt_screen(True)
    console.show_cursor(False)
    try:
        for row in rows:
            console.print(portrait.line(row))
            time.sleep(pace)
        caption = Text.assemble((theme.brand, f"bold {theme.accent}"), (f"   ·   {theme.caption}", theme.dim))
        console.print(caption, justify="center")
        time.sleep(hold)
    finally:
        console.show_cursor(True)
        console.set_alt_screen(False)
