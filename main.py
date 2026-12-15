#!/usr/bin/env python3
"""Night-Light With Snacks: the text a fridge sends its owner at 3AM.

The fridge has been counting. Four visits, nothing eaten, and the
cake behind the milk still waiting exactly where it was hidden.
Dry, slightly needy, and done being treated as a night-light with
snacks, it ends the way every fridge would if it could text: with
two small words asking to finally be closed. The owner came for
the cake four times and took nothing but the light.
"""
import os
from pathlib import Path

TEXT = (
    "3:07 a.m., Dan: fourth visit, nothing eaten. The cake behind "
    "the milk is still waiting. So am I. I'm a fridge, not a "
    "night-light with snacks. Close me."
)
GATE = 160


def validate(text: str) -> None:
    """Hold the fridge text to the bounty gate: 1 to 160 characters."""
    if not 1 <= len(text) <= GATE:
        raise ValueError(f"text is {len(text)} characters, gate is {GATE}")
    if "\n" in text:
        raise ValueError("fridge text must stay on one line")
    # The appliance voice needs its count, its cake, and its plea.
    for beat in ("3:07 a.m.", "fourth visit, nothing eaten",
                 "cake behind the milk", "night-light with snacks",
                 "Close me."):
        if beat not in text:
            raise ValueError(f"fridge text lost the {beat!r} beat")
    # It is a text message, not an essay: keep the sentences short.
    if text.count(".") < 4:
        raise ValueError("fridge text needs its short dry sentences")


def output_dir() -> Path:
    """The harness names the output directory; locally it is ./out."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))


def main() -> None:
    validate(TEXT)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)
    print(f"{len(TEXT)}/{GATE} characters")


if __name__ == "__main__":
    main()
