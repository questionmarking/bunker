"""Non-blocking single key reads on Windows and Unix."""
from __future__ import annotations

import os
import sys
from typing import Optional


class Keys:
    def __enter__(self):
        self._fd = None
        if os.name != "nt" and sys.stdin.isatty():
            import termios
            import tty

            self._fd = sys.stdin.fileno()
            self._saved = termios.tcgetattr(self._fd)
            tty.setcbreak(self._fd)
        return self

    def __exit__(self, *exc):
        if self._fd is not None:
            import termios

            termios.tcsetattr(self._fd, termios.TCSADRAIN, self._saved)

    def read(self) -> Optional[str]:
        if os.name == "nt":
            import msvcrt

            if not msvcrt.kbhit():
                return None
            char = msvcrt.getwch()
            if char in ("\x00", "\xe0"):  # arrows and function keys send two codes
                msvcrt.getwch()
                return None
            return char
        if self._fd is None:
            return None
        import select

        if not select.select([sys.stdin], [], [], 0)[0]:
            return None
        char = sys.stdin.read(1)
        if char == "\x1b":  # drain escape sequences (arrows)
            while select.select([sys.stdin], [], [], 0)[0]:
                sys.stdin.read(1)
            return None
        return char
