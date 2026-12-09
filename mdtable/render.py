"""Render a Table back to aligned Markdown."""
from __future__ import annotations

import unicodedata

from .parser import Table

MIN_WIDTH = 3


def display_width(text: str) -> int:
    """Terminal columns a string occupies: CJK and other wide characters count as 2."""
    width = 0
    for ch in text:
        if unicodedata.combining(ch):
            continue
        width += 2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1
    return width


def pad(text: str, width: int, align: str) -> str:
    gap = width - display_width(text)
    if gap <= 0:
        return text
    if align == "right":
        return " " * gap + text
    if align == "center":
        left = gap // 2
        return " " * left + text + " " * (gap - left)
    return text + " " * gap


def _escape(cell: str) -> str:
    return cell.replace("|", "\\|")


def _delimiter(width: int, align: str) -> str:
    if align == "center":
        return ":" + "-" * (width - 2) + ":"
    if align == "right":
        return "-" * (width - 1) + ":"
    if align == "left":
        return ":" + "-" * (width - 1)
    return "-" * width


def render(table: Table) -> str:
    """Render with every column padded to its widest cell."""
    cells = [[_escape(c) for c in row] for row in [table.header, *table.rows]]
    widths = [max(MIN_WIDTH, *(display_width(row[i]) for row in cells)) for i in range(table.width)]
    lines = []
    for n, row in enumerate(cells):
        lines.append("| " + " | ".join(pad(c, w, a) for c, w, a in zip(row, widths, table.align)) + " |")
        if n == 0:
            lines.append("| " + " | ".join(_delimiter(w, a) for w, a in zip(widths, table.align)) + " |")
    return "\n".join(lines) + "\n"
