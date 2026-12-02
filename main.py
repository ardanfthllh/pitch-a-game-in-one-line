"""Pitch a Game in One Line — make.fun Mini entry.

The program writes one line pitching an original game idea to a
publisher, to /output/entry.txt. The gate requires UTF-8 text of 1 to
140 characters, a single line naming the game and its hook.

The pitch: BUG HUNT — you play a game developer whose shipped bugs
come alive at midnight, and you must fix your own monsters before
launch day eats you. The hook is concrete and visual (your own bugs,
hunting you), the title names the game, and the twist — the monsters
are literally your mistakes — is a premise no other pitch in the field
is likely to share. One line, every word working: title, role, twist,
stakes, deadline.
"""

import os
from pathlib import Path

# The game pitch. One line, at most 140 characters, names the game.
ENTRY = (
    "BUG HUNT: you are a game dev whose shipped bugs come alive at "
    "midnight — fix your own monsters before launch day eats you."
)


def output_path() -> Path:
    """Where the entry goes: the grader's /output mount, or ./output locally."""
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        probe = preferred / ".write-test"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return preferred / "entry.txt"
    except OSError:
        local = Path("output")
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert "\n" not in text, "entry must be a single line"
    target = output_path()
    target.write_text(text, encoding="utf-8")
    print(f"Wrote {len(text)} chars to {target}")
    print(text)


if __name__ == "__main__":
    main()
