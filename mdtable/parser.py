"""Parse GitHub-flavored Markdown tables into a simple data structure."""
from __future__ import annotations

from dataclasses import dataclass, field

ALIGNMENTS = ("none", "left", "center", "right")


@dataclass
class Table:
    header: list[str]
    align: list[str]
    rows: list[list[str]] = field(default_factory=list)

    @property
    def width(self) -> int:
        return len(self.header)


def split_row(line: str) -> list[str]:
    """Split one table line into stripped cell texts."""
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [cell.strip() for cell in line.split("|")]


def parse_align(cell: str) -> str:
    """Map a delimiter cell such as ``:---:`` to an alignment name."""
    cell = cell.strip()
    if not cell or set(cell.strip(":")) - {"-"}:
        raise ValueError(f"not a delimiter cell: {cell!r}")
    left, right = cell.startswith(":"), cell.endswith(":")
    if left and right:
        return "center"
    if right:
        return "right"
    if left:
        return "left"
    return "none"


def parse(text: str) -> Table:
    """Parse the first Markdown table found in ``text``."""
    lines = [line for line in text.splitlines() if line.strip()]
    if len(lines) < 2:
        raise ValueError("a table needs a header row and a delimiter row")
    header = split_row(lines[0])
    align = [parse_align(c) for c in split_row(lines[1])]
    if len(align) != len(header):
        raise ValueError("delimiter row does not match the header width")
    rows = []
    for line in lines[2:]:
        if "|" not in line:
            break
        cells = split_row(line)
        cells = (cells + [""] * len(header))[: len(header)]   # pad short rows, drop extra cells
        rows.append(cells)
    return Table(header=header, align=align, rows=rows)
