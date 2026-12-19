# bunker

System monitor for the terminal with a character on every theme. CPU, memory, disk, network, busiest processes, listening ports, and a portrait drawn with half-block characters. On launch a large crop of the artwork scrolls past for a few seconds, then the monitor takes over.

## Install

```
pip install git+https://github.com/questionmarking/bunker.git
bunker
```

`python -m bunker` works too.

## Themes

| key | character | from |
| --- | --- | --- |
| `1` 2b | 2B | NieR:Automata |
| `2` makima | Makima | Chainsaw Man |
| `3` nazuna | Nazuna Nanakusa | Call of the Night |
| `4` himeno | Himeno | Chainsaw Man |
| `5` mei | Mei Misaki | Another |
<<<<<<< HEAD
=======
<<<<<<< HEAD
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
| `6` lain | Lain Iwakura | Serial Experiments Lain |
| `7` a2 | A2 | NieR:Automata |

The last theme you used is remembered in `~/.bunker.json`. Start on a given one with `bunker --theme makima`.

## Keys

| key | action |
| --- | --- |
| `t` / `p` | next / previous theme (the intro replays with the new artwork and palette) |
| `1`-`7` | jump to a theme |
| `r` | replay the intro |
| `c` / `m` | sort processes by CPU / memory |
| `space` | pause and resume |
| `s` | save the current screen as an SVG in the working directory |
| `q` | quit (Ctrl+C works too) |
<<<<<<< HEAD
=======
=======

Press `t` for the next theme, `p` for the previous one, or a number to jump to one. The intro replays with the new artwork and palette. `q` or Ctrl+C quits. Start on a given theme with `bunker --theme makima`.
>>>>>>> 6d499c055cc54147031db2cf2cfd9aaaaa4e5186
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a

## Options

| option | effect |
| --- | --- |
<<<<<<< HEAD
| `--theme KEY` | starting theme (default: the last one used) |
=======
<<<<<<< HEAD
| `--theme KEY` | starting theme (default: the last one used) |
=======
| `--theme KEY` | starting theme |
>>>>>>> 6d499c055cc54147031db2cf2cfd9aaaaa4e5186
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a
| `--once` | print one frame and exit |
| `--no-intro` | skip the scrolling artwork |
| `--no-boot` | skip the startup lines |
| `--no-portrait` | hide the portrait and the intro |
| `--width N` | portrait width in columns |
<<<<<<< HEAD
| `--render quad\|half` | quad (default) paints 4 pixels per character, half paints 2 |
=======
>>>>>>> 24c2df0c5fad34c362c36e551314eb859a11a72a

The portrait needs a truecolor terminal (Windows Terminal, iTerm2, kitty, most Linux terminals) and at least 90 columns; otherwise it is skipped or degraded. Resolution follows the number of columns, so zooming the terminal out (Ctrl + scroll in Windows Terminal) gives a finer picture. The LISTENING panel flags sockets bound to all interfaces in the alert color; on macOS it needs elevated rights.

## Adding a theme

Drop an image in `src/bunker/assets/` and add an entry to `themes.py`: the file name, a square crop for the side portrait, a tall crop for the intro (both as `(left, top, right, bottom)` in image pixels), five colors, and a few labels. The tests check that the crops fit inside the image.

## Windows Terminal skin

Colors, icon and a faint background image for the default theme. Add the scheme under `schemes` and the profile under `profiles.list` in `settings.json`, with your own paths (assets are in `src/bunker/assets`).

```json
{
  "name": "YoRHa",
  "background": "#1b1a17", "foreground": "#cfc9b0",
  "cursorColor": "#cfc9b0", "selectionBackground": "#4a463d",
  "black": "#1b1a17", "red": "#c4503f", "green": "#8f9a6b", "yellow": "#cfc09a",
  "blue": "#7d8b94", "purple": "#a08a94", "cyan": "#8aa39b", "white": "#cfc9b0",
  "brightBlack": "#4a463d", "brightRed": "#d9604d", "brightGreen": "#a3ae7e", "brightYellow": "#e0d2aa",
  "brightBlue": "#93a2ac", "brightPurple": "#b79faa", "brightCyan": "#9fb8b0", "brightWhite": "#e6e0c6"
}
```

```json
{
  "name": "bunker",
  "commandline": "bunker",
  "colorScheme": "YoRHa",
  "icon": "C:\\path\\to\\icon.png",
  "backgroundImage": "C:\\path\\to\\2b.jpg",
  "backgroundImageOpacity": 0.12,
  "backgroundImageAlignment": "right",
  "backgroundImageStretchMode": "uniformToFill",
  "font": { "face": "Cascadia Mono", "size": 11 }
}
```

## Notes

The characters belong to their respective creators and studios, and the artwork in `assets/` is not mine. Swap the images for anything you like.

MIT license.
