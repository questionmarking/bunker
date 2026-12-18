import io

import pytest
from PIL import Image
from rich.console import Console

from bunker import app, intro, portrait
from bunker.themes import THEMES


@pytest.mark.parametrize("theme", THEMES, ids=lambda t: t.key)
def test_crops_are_inside_the_image(theme):
    width, height = Image.open(theme.path).size
    for box in (theme.face, theme.scene):
        left, top, right, bottom = box
        assert 0 <= left < right <= width and 0 <= top < bottom <= height
    left, top, right, bottom = theme.face
    assert right - left == bottom - top  # the portrait crop is square


@pytest.mark.parametrize("theme", THEMES, ids=lambda t: t.key)
def test_portrait_and_scene_dimensions(theme):
    art = portrait.render(20, theme.face, theme.path)
    lines = art.plain.splitlines()
    assert len(lines) == 10 and all(len(line) == 20 for line in lines)
    rows = portrait.load(40, theme.scene, theme.path)
    assert len(rows) >= 20 and all(len(row) == 40 for row in rows)


@pytest.mark.parametrize("index", range(len(THEMES)))
def test_frame_renders_for_every_theme(index):
    theme = THEMES[index]
    console = Console(file=io.StringIO(), width=120, height=34, record=True, force_terminal=True)
    monitor = app.Monitor()
    monitor.sample()
    art = portrait.render(30, theme.face, theme.path)
    console.print(app.frame(theme, monitor, art, 30, index))
    text = console.export_text()
    assert "SYSTEM" in text and "PROCESSES" in text and theme.brand in text and "next" in text


@pytest.mark.parametrize("theme", THEMES, ids=lambda t: t.key)
def test_intro_runs_without_a_real_terminal(theme):
    console = Console(file=io.StringIO(), width=100, height=30, force_terminal=True)
    intro.play(console, theme, duration=0, hold=0)
    assert theme.caption in console.file.getvalue()


def test_key_mapping():
    n = len(THEMES)
    assert app.next_index("q", 0) == "quit"
    assert app.next_index("t", n - 1) == 0
    assert app.next_index("p", 0) == n - 1
    assert app.next_index("3", 0) == 2
    assert app.next_index("1", 0) is None and app.next_index("x", 0) is None
