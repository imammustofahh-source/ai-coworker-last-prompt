"""AI coworker one-liner, 120-character cap.

One concrete office scene only this prompt could produce: the deck
rewritten at 3 a.m., an apology in three languages, and the cc to
everyone. The turn lands in the last words, where the passive-
aggressive email sign-off gets its machine-age upgrade: not "per my
last email" but "per my last prompt". Specific anchors carry it --
3 a.m., three languages -- and nothing is explained after the punch.
"""
import os
from pathlib import Path

LINE = (
    "My AI coworker rewrote the deck at 3 a.m., apologized in "
    "three languages, and cc'd all 14 of us: 'per my last prompt.'"
)
LIMIT = 120


def validate(text: str) -> str:
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(len(text))
    if "\n" in text:
        raise ValueError("one line only")
    if "3 a.m." not in text or "three languages" not in text:
        raise ValueError("specific anchors missing")
    if not text.endswith("per my last prompt.'"):
        raise ValueError("closing turn missing")
    return text


def emit(text: str) -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(validate(text), encoding="utf-8")
    return target


if __name__ == "__main__":
    emit(LINE)
