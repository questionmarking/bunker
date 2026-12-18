"""bunker: a system monitor with a different character on every theme."""
from __future__ import annotations

import argparse
import os
import platform
import socket
import time
from collections import deque
from datetime import datetime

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


def panel(t: Theme, body, title: str) -> Panel:
    label = Text.assemble(("// ", t.dark), (title, f"bold {t.accent}"))
    return Panel(body, title=label, title_align="left", box=box.SQUARE, border_style=t.dark, padding=(0, 1))


class Monitor:
    def __init__(self):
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
        now, io = time.monotonic(), psutil.net_io_counters()
        dt = max(now - self.stamp, 1e-6)
        self.rates = ((io.bytes_recv - self.net.bytes_recv) / dt, (io.bytes_sent - self.net.bytes_sent) / dt)
        self.net, self.stamp = io, now
        self.mem = psutil.virtual_memory()
        self.disk = psutil.disk_usage(os.path.abspath(os.sep))
        self.procs = self._procs()
        if now - self.listen_at > 3:
            self.listen, self.listen_at = self._listening(), now

    @staticmethod
    def _procs(limit: int = 8):
        rows = []
        for p in psutil.process_iter(["pid", "name", "cpu_percent", "memory_percent"]):
            info = p.info
            if info["pid"] and info["name"]:
                rows.append((info["cpu_percent"] or 0.0, info["memory_percent"] or 0.0, info["pid"], info["name"]))
        return sorted(rows, reverse=True)[:limit]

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
    return panel(t, grid, "SYSTEM")


def process_panel(t: Theme, m: Monitor) -> Panel:
    table = Table.grid(padding=(0, 2), expand=True)
    table.add_column(justify="right", style=t.dim)
    table.add_column(ratio=1, no_wrap=True, overflow="ellipsis", style=t.fg)
    table.add_column(justify="right")
    table.add_column(justify="right", style=t.dim)
    for cpu, mem, pid, name in m.procs:
        table.add_row(str(pid), Text(name), Text(f"{cpu:.1f}%", style=t.alert if cpu > 60 else t.fg), f"{mem:.1f}%")
    return panel(t, table, "PROCESSES")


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


def header_panel(t: Theme) -> Panel:
    left = Text.assemble((t.brand, f"bold {t.accent}"), ("   bunker terminal", t.dim))
    right = Text(f"{socket.gethostname()}  ·  {platform.system()} {platform.release()}  ·  {datetime.now():%H:%M:%S}", style=t.dim)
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
    body = Layout()
    if art is None:
        body.update(main)
    else:
        body.split_row(Layout(side_panel(t, art, width // 2), size=width + 4), main)
    screen = Layout()
    screen.split_column(body, Layout(footer(t, index), size=1))
    return screen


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
        while True:
            deadline = time.monotonic() + 1.0
            while time.monotonic() < deadline:
                key = keys.read()
                action = next_index(key, index) if key else None
                if action is not None:
                    return action
                time.sleep(0.03)
            monitor.sample()
            live.update(frame(t, monitor, art, width, index), refresh=True)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="bunker", description="System monitor with a different character on every theme.")
    ap.add_argument("--theme", default=KEYS[0], choices=KEYS, help="starting theme")
    ap.add_argument("--once", action="store_true", help="print a single frame and exit")
    ap.add_argument("--no-intro", action="store_true", help="skip the scrolling artwork")
    ap.add_argument("--no-boot", action="store_true", help="skip the startup lines")
    ap.add_argument("--no-portrait", action="store_true", help="hide the portrait and the intro")
    ap.add_argument("--width", type=int, default=0, help="portrait width in columns")
    ap.add_argument("--version", action="version", version=f"bunker {__version__}")
    args = ap.parse_args(argv)

    console = Console()
    index = KEYS.index(args.theme)
    width = portrait_width(console, args.width)
    show_art = not args.no_portrait and console.width >= 90
    monitor = Monitor()

    def make_art(t: Theme):
        return portrait.render(width, t.face, t.path) if show_art and t.path.exists() else None

    if args.once:
        time.sleep(0.6)
        monitor.sample()
        theme = THEMES[index]
        console.print(frame(theme, monitor, make_art(theme), width, index))
        return 0

    first = True
    try:
        while True:
            theme = THEMES[index]
            art = make_art(theme)
            if console.is_terminal and not args.no_intro and not args.no_portrait and art is not None and console.width >= 60:
                intro.play(console, theme)
            if first and not args.no_boot:
                boot(console, theme, art is not None)
            first = False
            action = dashboard(console, monitor, theme, art, width, index)
            if action == "quit":
                break
            index = action
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
