"""One theme per character: artwork, crops and palette. Add a theme by adding an entry."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

ASSETS = Path(__file__).parent / "assets"


@dataclass(frozen=True)
class Theme:
    key: str
    image: str
    face: tuple    # square crop for the side portrait (left, top, right, bottom)
    scene: tuple   # tall crop for the scrolling intro
    fg: str        # main text
    accent: str    # titles, brand, selected tab
    dim: str       # labels
    dark: str      # borders, empty bars
    alert: str     # high usage, exposed ports
    brand: str
    caption: str
    label: str     # title of the portrait panel
    rows: tuple    # (label, value) pairs for the status panel

    @property
    def path(self) -> Path:
        return ASSETS / self.image


THEMES = (
    Theme(
        "2b", "2b.jpg", (150, 80, 540, 470), (140, 70, 560, 736),
        fg="#cfc9b0", accent="#cfc9b0", dim="#8a8572", dark="#4a463d", alert="#c4503f",
        brand="Y o R H a", caption="unit 2B online", label="UNIT",
        rows=(("unit", "2B"), ("model", "YoRHa No.2 Type B"), ("status", "online")),
    ),
    Theme(
        "makima", "makima.jpg", (160, 40, 580, 460), (150, 20, 590, 739),
        fg="#e3c9b8", accent="#d0786d", dim="#9a8076", dark="#4a3834", alert="#e0554a",
        brand="M A K I M A", caption="public safety · special division 4", label="SUBJECT",
        rows=(("name", "Makima"), ("from", "Chainsaw Man"), ("status", "online")),
    ),
    Theme(
        "nazuna", "nazuna.jpg", (190, 50, 510, 370), (110, 60, 610, 720),
        fg="#dcc9e0", accent="#c996c4", dim="#8e89a6", dark="#3b4058", alert="#e2788f",
        brand="N A Z U N A", caption="call of the night", label="SUBJECT",
        rows=(("name", "Nazuna Nanakusa"), ("from", "Call of the Night"), ("status", "awake")),
    ),
    Theme(
        "himeno", "himeno.jpg", (150, 0, 600, 450), (130, 0, 730, 736),
        fg="#b4c1e4", accent="#7189d1", dim="#6f7ca3", dark="#2c3556", alert="#d96a7a",
        brand="H I M E N O", caption="public safety · devil hunter", label="SUBJECT",
        rows=(("name", "Himeno"), ("from", "Chainsaw Man"), ("status", "online")),
    ),
    Theme(
        "mei", "mei.jpg", (100, 0, 620, 520), (60, 0, 680, 736),
        fg="#e6e0d6", accent="#c4313f", dim="#8c857a", dark="#3e3a33", alert="#e3a032",
        brand="M I S A K I", caption="class 3-3", label="SUBJECT",
        rows=(("name", "Mei Misaki"), ("from", "Another"), ("status", "online")),
    ),
<<<<<<< HEAD
=======
<<<<<<< HEAD
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
    Theme(
        "lain", "lain.jpg", (100, 0, 640, 540), (60, 0, 680, 720),
        fg="#9be8d3", accent="#5fb4ff", dim="#5f8aa8", dark="#1f3a5c", alert="#ff6f91",
        brand="L A I N", caption="present day, present time", label="SUBJECT",
        rows=(("name", "Lain Iwakura"), ("from", "Serial Experiments Lain"), ("status", "connected")),
    ),
    Theme(
        "a2", "a2.jpg", (60, 20, 660, 620), (40, 0, 700, 736),
        fg="#e8e6dc", accent="#7fc4d9", dim="#9a9a82", dark="#4b4d3a", alert="#d9695a",
        brand="A 2", caption="YoRHa type A no.2", label="UNIT",
        rows=(("unit", "A2"), ("model", "YoRHa Type A No.2"), ("status", "online")),
    ),
<<<<<<< HEAD
=======
=======
>>>>>>> 6d499c055cc54147031db2cf2cfd9aaaaa4e5186
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
)

KEYS = [theme.key for theme in THEMES]
