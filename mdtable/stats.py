"""Per-column statistics for a Table."""
from __future__ import annotations

from dataclasses import dataclass

from .parser import Table
from .width import display_width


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
            max_width=max([display_width(name), *(display_width(v) for v in values)]),
            empty=len(values) - len(filled),
            numeric=bool(filled) and all(_is_number(v) for v in filled),
        ))
    return out
