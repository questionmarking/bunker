"""bunker: a system monitor with a different character on every theme."""
from __future__ import annotations

import argparse
<<<<<<< HEAD
import io
import json
=======
<<<<<<< HEAD
import io
import json
=======
>>>>>>> 6d499c055cc54147031db2cf2cfd9aaaaa4e5186
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
import os
import platform
import socket
import time
from collections import deque
<<<<<<< HEAD
=======
<<<<<<< HEAD
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Optional
<<<<<<< HEAD
=======
=======
from datetime import datetime
>>>>>>> 6d499c055cc54147031db2cf2cfd9aaaaa4e5186
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a

import psutil
from rich import box
from rich.console import Console
from rich.layout import Layout
from rich.live import Live
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from . import __version__, intro, portrait
from .keys import Keys
from .themes import KEYS, THEMES, Theme

SPARK = "▁▂▃▄▅▆▇█"
<<<<<<< HEAD
=======
<<<<<<< HEAD
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
CONFIG = Path.home() / ".bunker.json"


def load_theme(path: Path = CONFIG) -> Optional[str]:
    try:
        key = json.loads(path.read_text(encoding="utf-8")).get("theme")
    except (OSError, ValueError, AttributeError):
        return None
    return key if key in KEYS else None


def save_theme(key: str, path: Path = CONFIG) -> None:
    try:
        path.write_text(json.dumps({"theme": key}), encoding="utf-8")
    except OSError:
        pass
<<<<<<< HEAD
=======
=======
>>>>>>> 6d499c055cc54147031db2cf2cfd9aaaaa4e5186
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a


def bar(t: Theme, value: float, width: int = 26) -> Text:
    value = min(max(value, 0), 100)
    filled = round(width * value / 100)
    text = Text()
    text.append("━" * filled, style=t.alert if value >= 85 else t.fg)
    text.append("─" * (width - filled), style=t.dark)
    return text


def spark(values) -> str:
    return "".join(SPARK[min(int(v / 100 * 8), 7)] for v in values)


def size(n: float) -> str:
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if n < 1024 or unit == "TB":
            return f"{n:.0f} {unit}" if unit == "B" else f"{n:.1f} {unit}"
        n /= 1024


<<<<<<< HEAD
=======
<<<<<<< HEAD
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
def duration(seconds: float) -> str:
    minutes = int(seconds // 60)
    days, minutes = divmod(minutes, 1440)
    hours, minutes = divmod(minutes, 60)
    if days:
        return f"{days}d {hours}h"
    return f"{hours}h {minutes:02d}m" if hours else f"{minutes}m"


def panel(t: Theme, body, title: str, note: str = "") -> Panel:
    label = Text.assemble(("// ", t.dark), (title, f"bold {t.accent}"), (f"  {note}" if note else "", t.dim))
    return Panel(body, title=label, title_align="left", box=box.SQUARE, border_style=t.dark, padding=(0, 1))


@dataclass
class State:
    paused: bool = False
    message: str = ""
    until: float = 0.0

    def note(self, text: str, seconds: float = 3.0) -> None:
        self.message, self.until = text, time.monotonic() + seconds

    @property
    def current(self) -> str:
        return self.message if time.monotonic() < self.until else ""


class Monitor:
    def __init__(self):
        self.sort = "cpu"
<<<<<<< HEAD
=======
=======
def panel(t: Theme, body, title: str) -> Panel:
    label = Text.assemble(("// ", t.dark), (title, f"bold {t.accent}"))
    return Panel(body, title=label, title_align="left", box=box.SQUARE, border_style=t.dark, padding=(0, 1))


class Monitor:
    def __init__(self):
>>>>>>> 6d499c055cc54147031db2cf2cfd9aaaaa4e5186
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
        self.history = deque([0.0] * 36, maxlen=36)
        self.cores, self.total = [0.0], 0.0
        self.net, self.stamp, self.rates = psutil.net_io_counters(), time.monotonic(), (0.0, 0.0)
        self.listen, self.listen_at = [], 0.0
        psutil.cpu_percent(percpu=True)
        self.sample()

    def sample(self) -> None:
        self.cores = psutil.cpu_percent(percpu=True) or [0.0]
        self.total = sum(self.cores) / len(self.cores)
        self.history.append(self.total)
<<<<<<< HEAD
=======
<<<<<<< HEAD
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
        now, io_counters = time.monotonic(), psutil.net_io_counters()
        dt = max(now - self.stamp, 1e-6)
        self.rates = (
            (io_counters.bytes_recv - self.net.bytes_recv) / dt,
            (io_counters.bytes_sent - self.net.bytes_sent) / dt,
        )
        self.net, self.stamp = io_counters, now
        self.mem = psutil.virtual_memory()
        self.disk = psutil.disk_usage(os.path.abspath(os.sep))
        self.uptime = time.time() - psutil.boot_time()
        self.battery = self._battery()
<<<<<<< HEAD
=======
=======
        now, io = time.monotonic(), psutil.net_io_counters()
        dt = max(now - self.stamp, 1e-6)
        self.rates = ((io.bytes_recv - self.net.bytes_recv) / dt, (io.bytes_sent - self.net.bytes_sent) / dt)
        self.net, self.stamp = io, now
        self.mem = psutil.virtual_memory()
        self.disk = psutil.disk_usage(os.path.abspath(os.sep))
>>>>>>> 6d499c055cc54147031db2cf2cfd9aaaaa4e5186
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
        self.procs = self._procs()
        if now - self.listen_at > 3:
            self.listen, self.listen_at = self._listening(), now

    @staticmethod
<<<<<<< HEAD
=======
<<<<<<< HEAD
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
    def _battery() -> str:
        try:
            battery = psutil.sensors_battery()
        except (AttributeError, OSError):
            return ""
        if battery is None:
            return ""
        return f"BAT {battery.percent:.0f}%" + (" charging" if battery.power_plugged else "")

    @staticmethod
    def _procs():
<<<<<<< HEAD
=======
=======
    def _procs(limit: int = 8):
>>>>>>> 6d499c055cc54147031db2cf2cfd9aaaaa4e5186
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
        rows = []
        for p in psutil.process_iter(["pid", "name", "cpu_percent", "memory_percent"]):
            info = p.info
            if info["pid"] and info["name"]:
                rows.append((info["cpu_percent"] or 0.0, info["memory_percent"] or 0.0, info["pid"], info["name"]))
<<<<<<< HEAD
=======
<<<<<<< HEAD
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
        return rows

    def top(self, limit: int = 8):
        column = 1 if self.sort == "mem" else 0
        return sorted(self.procs, key=lambda row: (row[column], row[1 - column]), reverse=True)[:limit]
<<<<<<< HEAD
=======
=======
        return sorted(rows, reverse=True)[:limit]
>>>>>>> 6d499c055cc54147031db2cf2cfd9aaaaa4e5186
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a

    @staticmethod
    def _listening(limit: int = 14):
        try:
            conns = psutil.net_connections(kind="inet")
        except (psutil.AccessDenied, OSError):
            return None
        seen, rows = set(), []
        for c in conns:
            if c.status != psutil.CONN_LISTEN or not c.laddr:
                continue
            try:
                name = psutil.Process(c.pid).name() if c.pid else "-"
            except psutil.Error:
                name = "-"
            key = (c.laddr.port, name)
            if key not in seen:
                seen.add(key)
                rows.append((c.laddr.port, c.laddr.ip, name))
        return sorted(rows)[:limit]


def system_panel(t: Theme, m: Monitor) -> Panel:
    grid = Table.grid(padding=(0, 2))
    grid.add_column(style=t.dim)
    grid.add_column()
    grid.add_column(justify="right", style=t.fg)
    grid.add_row("CPU", bar(t, m.total), f"{m.total:4.0f}%  {spark(m.history)}")
    grid.add_row("", Text(spark(m.cores), style=t.dim), f"{len(m.cores)} cores")
    grid.add_row("MEM", bar(t, m.mem.percent), f"{size(m.mem.used)} / {size(m.mem.total)}")
    grid.add_row("DSK", bar(t, m.disk.percent), f"{size(m.disk.used)} / {size(m.disk.total)}")
    grid.add_row("NET", Text(f"down {size(m.rates[0])}/s", style=t.fg), Text(f"up {size(m.rates[1])}/s", style=t.dim))
<<<<<<< HEAD
    grid.add_row("UP", Text(duration(m.uptime), style=t.fg), Text(m.battery, style=t.dim))
=======
<<<<<<< HEAD
    grid.add_row("UP", Text(duration(m.uptime), style=t.fg), Text(m.battery, style=t.dim))
=======
>>>>>>> 6d499c055cc54147031db2cf2cfd9aaaaa4e5186
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
    return panel(t, grid, "SYSTEM")


def process_panel(t: Theme, m: Monitor) -> Panel:
    table = Table.grid(padding=(0, 2), expand=True)
    table.add_column(justify="right", style=t.dim)
    table.add_column(ratio=1, no_wrap=True, overflow="ellipsis", style=t.fg)
    table.add_column(justify="right")
    table.add_column(justify="right", style=t.dim)
<<<<<<< HEAD
    for cpu, mem, pid, name in m.top():
        table.add_row(str(pid), Text(name), Text(f"{cpu:.1f}%", style=t.alert if cpu > 60 else t.fg), f"{mem:.1f}%")
    return panel(t, table, "PROCESSES", f"by {m.sort}")
=======
<<<<<<< HEAD
    for cpu, mem, pid, name in m.top():
        table.add_row(str(pid), Text(name), Text(f"{cpu:.1f}%", style=t.alert if cpu > 60 else t.fg), f"{mem:.1f}%")
    return panel(t, table, "PROCESSES", f"by {m.sort}")
=======
    for cpu, mem, pid, name in m.procs:
        table.add_row(str(pid), Text(name), Text(f"{cpu:.1f}%", style=t.alert if cpu > 60 else t.fg), f"{mem:.1f}%")
    return panel(t, table, "PROCESSES")
>>>>>>> 6d499c055cc54147031db2cf2cfd9aaaaa4e5186
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a


def listening_panel(t: Theme, m: Monitor) -> Panel:
    if m.listen is None:
        return panel(t, Text("needs elevated rights on this system", style=t.dim), "LISTENING")
    table = Table.grid(padding=(0, 2), expand=True)
    table.add_column(justify="right", style=t.fg)
    table.add_column(style=t.dim)
    table.add_column(ratio=1, no_wrap=True, overflow="ellipsis", style=t.fg)
    for port, ip, name in m.listen:
        exposed = ip in ("0.0.0.0", "::")
        table.add_row(str(port), Text("all" if exposed else "local", style=t.alert if exposed else t.dim), Text(name))
    return panel(t, table, "LISTENING")


<<<<<<< HEAD
=======
<<<<<<< HEAD
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
def header_panel(t: Theme, state: State) -> Panel:
    left = Text.assemble((t.brand, f"bold {t.accent}"), ("   bunker terminal", t.dim))
    right = Text()
    if state.paused:
        right.append("PAUSED   ", style=f"bold {t.alert}")
    right.append(f"{socket.gethostname()}  ·  {platform.system()} {platform.release()}  ·  {datetime.now():%H:%M:%S}", style=t.dim)
<<<<<<< HEAD
=======
=======
def header_panel(t: Theme) -> Panel:
    left = Text.assemble((t.brand, f"bold {t.accent}"), ("   bunker terminal", t.dim))
    right = Text(f"{socket.gethostname()}  ·  {platform.system()} {platform.release()}  ·  {datetime.now():%H:%M:%S}", style=t.dim)
>>>>>>> 6d499c055cc54147031db2cf2cfd9aaaaa4e5186
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
    row = Table.grid(expand=True)
    row.add_column()
    row.add_column(justify="right")
    row.add_row(left, right)
    return Panel(row, box=box.SQUARE, border_style=t.dark, padding=(0, 1))


def side_panel(t: Theme, art: Text, rows: int) -> Layout:
    info = Table.grid(padding=(0, 2))
    info.add_column(style=t.dim)
    info.add_column(style=t.fg)
    for label, value in t.rows:
        info.add_row(label, value)
    side = Layout()
    side.split_column(Layout(panel(t, art, t.label), size=rows + 2), Layout(panel(t, info, "STATUS")))
    return side


<<<<<<< HEAD
=======
<<<<<<< HEAD
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
def footer(t: Theme, index: int, state: State) -> Text:
    line = Text(" ", no_wrap=True, overflow="ellipsis")
    for i, theme in enumerate(THEMES):
        line.append(f"{i + 1} {theme.key}", style=f"bold {t.accent}" if i == index else t.dim)
        line.append("  ")
    line.append("│  ", style=t.dark)
    if state.current:
        line.append(state.current, style=t.accent)
        return line
    for key, label in (("t/p", "theme"), ("r", "replay"), ("c/m", "sort"), ("space", "pause"), ("s", "save"), ("q", "quit")):
        line.append(key, style=t.fg)
        line.append(f" {label}  ", style=t.dim)
    return line


def frame(t: Theme, m: Monitor, art, width: int, index: int, state: State) -> Layout:
    lower = Layout()
    lower.split_row(Layout(process_panel(t, m)), Layout(listening_panel(t, m)))
    main = Layout()
    main.split_column(Layout(header_panel(t, state), size=3), Layout(system_panel(t, m), size=8), lower)
<<<<<<< HEAD
=======
=======
def footer(t: Theme, index: int) -> Text:
    tabs = Text(" ")
    for i, theme in enumerate(THEMES):
        current = i == index
        tabs.append(f"{i + 1} {theme.key}", style=f"bold {t.accent}" if current else t.dim)
        tabs.append("   ")
    tabs.append("t", style=t.fg)
    tabs.append(" next   ", style=t.dim)
    tabs.append("q", style=t.fg)
    tabs.append(" quit", style=t.dim)
    return tabs


def frame(t: Theme, m: Monitor, art, width: int, index: int) -> Layout:
    lower = Layout()
    lower.split_row(Layout(process_panel(t, m)), Layout(listening_panel(t, m)))
    main = Layout()
    main.split_column(Layout(header_panel(t), size=3), Layout(system_panel(t, m), size=7), lower)
>>>>>>> 6d499c055cc54147031db2cf2cfd9aaaaa4e5186
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
    body = Layout()
    if art is None:
        body.update(main)
    else:
        body.split_row(Layout(side_panel(t, art, width // 2), size=width + 4), main)
    screen = Layout()
<<<<<<< HEAD
=======
<<<<<<< HEAD
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
    screen.split_column(body, Layout(footer(t, index, state), size=1))
    return screen


def save_screenshot(t: Theme, m: Monitor, art, width: int, index: int, console: Console, directory: Optional[Path] = None) -> Path:
    recorder = Console(file=io.StringIO(), record=True, width=console.width, height=console.height,
                       force_terminal=True, color_system="truecolor")
    recorder.print(frame(t, m, art, width, index, State()))
    path = (directory or Path.cwd()) / f"bunker-{t.key}-{datetime.now():%Y%m%d-%H%M%S}.svg"
    recorder.save_svg(str(path), title="bunker")
    return path


<<<<<<< HEAD
=======
=======
    screen.split_column(body, Layout(footer(t, index), size=1))
    return screen


>>>>>>> 6d499c055cc54147031db2cf2cfd9aaaaa4e5186
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
def boot(console: Console, t: Theme, has_art: bool) -> None:
    checks = [
        ("color", console.color_system == "truecolor", console.color_system or "none"),
        ("terminal", True, f"{console.width}x{console.height}"),
        ("psutil", True, psutil.__version__),
        ("portrait", has_art, t.image if has_art else "skipped"),
    ]
    for name, ok, info in checks:
        console.print(Text("[  ok  ] " if ok else "[ warn ] ", style=t.fg if ok else t.alert), Text(f"{name:<9}", style=t.dim), Text(info))
        time.sleep(0.08)
    time.sleep(0.25)


def portrait_width(console: Console, forced: int = 0) -> int:
    return forced or max(16, min(48, console.width // 3, 2 * (console.height - 9)) // 2 * 2)


<<<<<<< HEAD
=======
<<<<<<< HEAD
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
def classify(key: str, index: int):
    """Map a key press to an action tuple, or None."""
    count = len(THEMES)
    if key in ("q", "Q", "\x03"):
        return ("quit",)
    if key in ("t", "T", "\t"):
        return ("theme", (index + 1) % count)
    if key in ("p", "P"):
        return ("theme", (index - 1) % count)
    if key in ("r", "R"):
        return ("theme", index)
    if key.isdigit() and 1 <= int(key) <= count:
        return ("theme", int(key) - 1)
    if key in ("c", "C"):
        return ("sort", "cpu")
    if key in ("m", "M"):
        return ("sort", "mem")
    if key == " ":
        return ("pause",)
    if key in ("s", "S"):
        return ("shot",)
    return None


def dashboard(console: Console, monitor: Monitor, t: Theme, art, width: int, index: int, state: State):
    def render():
        return frame(t, monitor, art, width, index, state)

    with Keys() as keys, Live(render(), console=console, screen=True, auto_refresh=False) as live:
<<<<<<< HEAD
=======
=======
def next_index(key: str, index: int):
    """Map a key press to 'quit', a new theme index, or None."""
    if key in ("q", "Q", "\x03"):
        return "quit"
    if key in ("t", "T", "\t"):
        return (index + 1) % len(THEMES)
    if key in ("p", "P"):
        return (index - 1) % len(THEMES)
    if key.isdigit() and 1 <= int(key) <= len(THEMES) and int(key) - 1 != index:
        return int(key) - 1
    return None


def dashboard(console: Console, monitor: Monitor, t: Theme, art, width: int, index: int):
    with Keys() as keys, Live(frame(t, monitor, art, width, index), console=console, screen=True, auto_refresh=False) as live:
>>>>>>> 6d499c055cc54147031db2cf2cfd9aaaaa4e5186
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
        while True:
            deadline = time.monotonic() + 1.0
            while time.monotonic() < deadline:
                key = keys.read()
<<<<<<< HEAD
=======
<<<<<<< HEAD
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
                action = classify(key, index) if key else None
                if action:
                    kind = action[0]
                    if kind == "quit":
                        return "quit"
                    if kind == "theme":
                        return action[1]
                    if kind == "sort":
                        monitor.sort = action[1]
                    elif kind == "pause":
                        state.paused = not state.paused
                    elif kind == "shot":
                        try:
                            state.note(f"saved {save_screenshot(t, monitor, art, width, index, console).name}")
                        except OSError as exc:
                            state.note(f"could not save: {exc.strerror or exc}")
                    live.update(render(), refresh=True)
                time.sleep(0.03)
            if not state.paused:
                monitor.sample()
            live.update(render(), refresh=True)
<<<<<<< HEAD
=======
=======
                action = next_index(key, index) if key else None
                if action is not None:
                    return action
                time.sleep(0.03)
            monitor.sample()
            live.update(frame(t, monitor, art, width, index), refresh=True)
>>>>>>> 6d499c055cc54147031db2cf2cfd9aaaaa4e5186
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="bunker", description="System monitor with a different character on every theme.")
<<<<<<< HEAD
    ap.add_argument("--theme", choices=KEYS, help="starting theme (default: the last one you used)")
=======
<<<<<<< HEAD
    ap.add_argument("--theme", choices=KEYS, help="starting theme (default: the last one you used)")
=======
    ap.add_argument("--theme", default=KEYS[0], choices=KEYS, help="starting theme")
>>>>>>> 6d499c055cc54147031db2cf2cfd9aaaaa4e5186
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
    ap.add_argument("--once", action="store_true", help="print a single frame and exit")
    ap.add_argument("--no-intro", action="store_true", help="skip the scrolling artwork")
    ap.add_argument("--no-boot", action="store_true", help="skip the startup lines")
    ap.add_argument("--no-portrait", action="store_true", help="hide the portrait and the intro")
    ap.add_argument("--width", type=int, default=0, help="portrait width in columns")
<<<<<<< HEAD
    ap.add_argument("--render", choices=("quad", "half"), default="quad", help="quad: 4 pixels per character (finer), half: 2 pixels per character")
=======
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
    ap.add_argument("--version", action="version", version=f"bunker {__version__}")
    args = ap.parse_args(argv)

    console = Console()
<<<<<<< HEAD
=======
<<<<<<< HEAD
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
    index = KEYS.index(args.theme or load_theme() or KEYS[0])
    width = portrait_width(console, args.width)
    show_art = not args.no_portrait and console.width >= 90
    monitor, state = Monitor(), State()
<<<<<<< HEAD

    def make_art(t: Theme):
        return portrait.render(width, t.face, t.path, args.render) if show_art and t.path.exists() else None
=======
=======
    index = KEYS.index(args.theme)
    width = portrait_width(console, args.width)
    show_art = not args.no_portrait and console.width >= 90
    monitor = Monitor()
>>>>>>> 6d499c055cc54147031db2cf2cfd9aaaaa4e5186

    def make_art(t: Theme):
        return portrait.render(width, t.face, t.path) if show_art and t.path.exists() else None
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a

    if args.once:
        time.sleep(0.6)
        monitor.sample()
        theme = THEMES[index]
<<<<<<< HEAD
        console.print(frame(theme, monitor, make_art(theme), width, index, state))
=======
<<<<<<< HEAD
        console.print(frame(theme, monitor, make_art(theme), width, index, state))
=======
        console.print(frame(theme, monitor, make_art(theme), width, index))
>>>>>>> 6d499c055cc54147031db2cf2cfd9aaaaa4e5186
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
        return 0

    first = True
    try:
        while True:
            theme = THEMES[index]
<<<<<<< HEAD
            save_theme(theme.key)
            art = make_art(theme)
            if console.is_terminal and not args.no_intro and not args.no_portrait and art is not None and console.width >= 60:
                intro.play(console, theme, mode=args.render)
            if first and not args.no_boot:
                boot(console, theme, art is not None)
            first = False
            action = dashboard(console, monitor, theme, art, width, index, state)
=======
<<<<<<< HEAD
            save_theme(theme.key)
=======
>>>>>>> 6d499c055cc54147031db2cf2cfd9aaaaa4e5186
            art = make_art(theme)
            if console.is_terminal and not args.no_intro and not args.no_portrait and art is not None and console.width >= 60:
                intro.play(console, theme)
            if first and not args.no_boot:
                boot(console, theme, art is not None)
            first = False
<<<<<<< HEAD
            action = dashboard(console, monitor, theme, art, width, index, state)
=======
            action = dashboard(console, monitor, theme, art, width, index)
>>>>>>> 6d499c055cc54147031db2cf2cfd9aaaaa4e5186
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
            if action == "quit":
                break
            index = action
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
