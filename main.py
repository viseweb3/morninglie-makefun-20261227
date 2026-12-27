"""One Sentence: the lie you tell yourself every morning.

Five more minutes with eyes closed, and somehow a new self wakes
up: meal-preps, answers emails, owns matching socks. Specific
remembered detail over slogan, exactly one sentence, inside the
240-character gate.
"""

import os
from pathlib import Path

ENTRY = (
    "I'll just lie here five more minutes with my eyes closed and "
    "somehow wake up as someone who meal-preps, answers emails, "
    "and owns matching socks."
)
LIMIT = 240


def render() -> str:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip()
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1  # one sentence only
    return ENTRY


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
