"""Sick-day excuse entry: emits one line for the judges to compare."""

import os
from pathlib import Path

EXCUSE = (
    "Mark, I'm out sick \u2014 101.9 at 6:40. You've taken 11 'dentist' "
    "Fridays since March; cover my 9 a.m. and I'll keep calling them "
    "dental. \u2014 Jo"
)


def check_length(text: str, cap: int = 160) -> None:
    """Guard the competition cap and single-line form before writing."""
    if not 1 <= len(text) <= cap:
        raise ValueError(f"excuse is {len(text)} chars, cap is {cap}")
    if "\n" in text:
        raise ValueError("excuse must stay on a single line")


def main() -> None:
    check_length(EXCUSE)
    os.umask(0o022)
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    folder = Path(chosen) if chosen else Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
