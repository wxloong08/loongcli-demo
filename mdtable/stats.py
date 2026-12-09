"""Per-column statistics for a Table."""
from __future__ import annotations

import unicodedata
from dataclasses import dataclass

from .parser import Table


def _cell_width(text: str) -> int:
    # Same rule as render.display_width: wide (CJK) characters take two columns.
    total = 0
    for ch in text:
        if unicodedata.combining(ch):
            continue
        if unicodedata.east_asian_width(ch) in ("W", "F"):
            total += 2
        else:
            total += 1
    return total


@dataclass
class ColumnStats:
    name: str
    max_width: int
    empty: int
    numeric: bool


def _is_number(text: str) -> bool:
    try:
        float(text.replace(",", ""))
    except ValueError:
        return False
    return True


def column_stats(table: Table) -> list[ColumnStats]:
    out = []
    for i, name in enumerate(table.header):
        values = [row[i] for row in table.rows]
        filled = [v for v in values if v]
        out.append(ColumnStats(
            name=name,
            max_width=max([_cell_width(name), *(_cell_width(v) for v in values)]),
            empty=len(values) - len(filled),
            numeric=bool(filled) and all(_is_number(v) for v in filled),
        ))
    return out
