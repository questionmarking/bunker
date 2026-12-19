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
<<<<<<< HEAD
    console.print(app.frame(theme, monitor, art, 30, index, app.State()))
    text = console.export_text()
    assert "SYSTEM" in text and "PROCESSES" in text and theme.brand in text and "quit" in text
=======
<<<<<<< HEAD
    console.print(app.frame(theme, monitor, art, 30, index, app.State()))
    text = console.export_text()
    assert "SYSTEM" in text and "PROCESSES" in text and theme.brand in text and "quit" in text
=======
    console.print(app.frame(theme, monitor, art, 30, index))
    text = console.export_text()
    assert "SYSTEM" in text and "PROCESSES" in text and theme.brand in text and "next" in text
>>>>>>> 6d499c055cc54147031db2cf2cfd9aaaaa4e5186
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a


@pytest.mark.parametrize("theme", THEMES, ids=lambda t: t.key)
def test_intro_runs_without_a_real_terminal(theme):
    console = Console(file=io.StringIO(), width=100, height=30, force_terminal=True)
    intro.play(console, theme, duration=0, hold=0)
    assert theme.caption in console.file.getvalue()


def test_key_mapping():
    n = len(THEMES)
<<<<<<< HEAD
=======
<<<<<<< HEAD
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
    assert app.classify("q", 0) == ("quit",)
    assert app.classify("t", n - 1) == ("theme", 0)
    assert app.classify("p", 0) == ("theme", n - 1)
    assert app.classify("r", 2) == ("theme", 2)
    assert app.classify("3", 0) == ("theme", 2)
    assert app.classify("c", 0) == ("sort", "cpu") and app.classify("m", 0) == ("sort", "mem")
    assert app.classify(" ", 0) == ("pause",) and app.classify("s", 0) == ("shot",)
    assert app.classify("x", 0) is None and app.classify("9", 0) is None


def test_sorting_by_memory():
    monitor = app.Monitor()
    monitor.procs = [(50.0, 1.0, 1, "a"), (1.0, 20.0, 2, "b"), (10.0, 5.0, 3, "c")]
    assert monitor.top()[0][3] == "a"
    monitor.sort = "mem"
    assert [row[3] for row in monitor.top()] == ["b", "c", "a"]


def test_theme_is_remembered(tmp_path):
    path = tmp_path / "cfg.json"
    assert app.load_theme(path) is None
    app.save_theme("lain", path)
    assert app.load_theme(path) == "lain"
    path.write_text("not json")
    assert app.load_theme(path) is None


def test_screenshot_is_written(tmp_path):
    theme = THEMES[0]
    console = Console(file=io.StringIO(), width=100, height=30, force_terminal=True)
    monitor = app.Monitor()
    path = app.save_screenshot(theme, monitor, None, 30, 0, console, tmp_path)
    assert path.exists() and path.read_text(encoding="utf-8").lstrip().startswith("<svg")


def test_pause_and_uptime_are_shown():
    theme = THEMES[0]
    console = Console(file=io.StringIO(), width=120, height=34, record=True, force_terminal=True)
    monitor = app.Monitor()
    state = app.State(paused=True)
    console.print(app.frame(theme, monitor, None, 30, 0, state))
    text = console.export_text()
    assert "PAUSED" in text and "UP" in text
    assert app.duration(90061) == "1d 1h" and app.duration(3700) == "1h 01m" and app.duration(59) == "0m"
<<<<<<< HEAD


def test_glyph_table_matches_unicode_names():
    import unicodedata

    cells = {"UPPER LEFT": 1, "UPPER RIGHT": 2, "LOWER LEFT": 4, "LOWER RIGHT": 8}
    halves = {"UPPER HALF": 3, "LOWER HALF": 12, "LEFT HALF": 5, "RIGHT HALF": 10}
    for mask in range(1, 16):
        name = unicodedata.name(portrait.GLYPHS[mask])
        if name == "FULL BLOCK":
            expected = 15
        elif any(h in name for h in halves):
            expected = next(v for h, v in halves.items() if h in name)
        else:
            expected = sum(v for k, v in cells.items() if k in name)
        assert expected == mask, (mask, name)


def test_cell_splits_along_the_edge():
    dark, light = (10, 10, 10), (240, 240, 240)
    glyph, fg, bg = portrait._cell(dark, light, dark, light)
    assert (glyph, fg, bg) == ("▐", light, dark)
    glyph, fg, bg = portrait._cell(light, light, dark, dark)
    assert (glyph, fg, bg) == ("▀", light, dark)


@pytest.mark.parametrize("mode", ["quad", "half"])
def test_both_render_modes_have_the_same_layout(mode):
    theme = THEMES[0]
    rows = portrait.load(30, theme.face, theme.path, mode)
    assert len(rows) == 15 and all(len(row) == 30 for row in rows)
=======
=======
    assert app.next_index("q", 0) == "quit"
    assert app.next_index("t", n - 1) == 0
    assert app.next_index("p", 0) == n - 1
    assert app.next_index("3", 0) == 2
    assert app.next_index("1", 0) is None and app.next_index("x", 0) is None
>>>>>>> 6d499c055cc54147031db2cf2cfd9aaaaa4e5186
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
