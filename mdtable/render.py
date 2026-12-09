"""Render a Table back to aligned Markdown."""
from __future__ import annotations

from .parser import Table
from .width import display_width, truncate

MIN_WIDTH = 3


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


def render(table: Table, max_width: int | None = None) -> str:
    """Render with every column padded to its widest cell.

    With ``max_width``, cells wider than that many display columns are cut
    and end with an ellipsis.
    """
    cells = [[_escape(c) for c in row] for row in [table.header, *table.rows]]
    if max_width is not None:
        cells = [[truncate(c, max_width) for c in row] for row in cells]
    widths = [max(MIN_WIDTH, *(display_width(row[i]) for row in cells)) for i in range(table.width)]
    lines = []
    for n, row in enumerate(cells):
        lines.append("| " + " | ".join(pad(c, w, a) for c, w, a in zip(row, widths, table.align)) + " |")
        if n == 0:
            lines.append("| " + " | ".join(_delimiter(w, a) for w, a in zip(widths, table.align)) + " |")
    return "\n".join(lines) + "\n"
