"""Display width of text, as terminal columns."""
from __future__ import annotations

import unicodedata

ELLIPSIS = "…"


def _char_width(ch: str) -> int:
    if unicodedata.combining(ch):
        return 0
    return 2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1


def display_width(text: str) -> int:
    """Terminal columns a string occupies: CJK and other wide characters count as 2."""
    return sum(_char_width(ch) for ch in text)


def truncate(text: str, limit: int) -> str:
    """Cut ``text`` to at most ``limit`` display columns, marking the cut with ``…``."""
    if limit < 1:
        raise ValueError("limit must be at least 1")
    if display_width(text) <= limit:
        return text
    budget = limit - display_width(ELLIPSIS)
    kept: list[str] = []
    used = 0
    for ch in text:
        width = _char_width(ch)
        if width and used + width > budget:
            break
        kept.append(ch)
        used += width
    prefix = "".join(kept)
    # A cut in the middle of an escape would otherwise swallow the ellipsis.
    if (len(prefix) - len(prefix.rstrip("\\"))) % 2 == 1:
        prefix = prefix[:-1]
    return prefix + ELLIPSIS
