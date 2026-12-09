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
    """Split one table line into stripped cell texts.

    A pipe escaped with ``\\|`` is a literal pipe inside the cell, not a
    column separator (GFM rule); the escaping backslash is removed.
    """
    line = line.strip()
    cells: list[str] = []
    buf: list[str] = []
    run = 0  # length of the backslash run ending at the previous character
    ended_with_sep = False
    for ch in line:
        if ch == "\\":
            buf.append(ch)
            run += 1
            ended_with_sep = False
        elif ch == "|" and run % 2 == 0:
            cells.append("".join(buf).strip())
            buf = []
            run = 0
            ended_with_sep = True
        else:
            if ch == "|":  # escaped by the preceding backslash
                buf.pop()
            buf.append(ch)
            run = 0
            ended_with_sep = False
    cells.append("".join(buf).strip())
    # Drop the cells produced by the optional outer pipes.
    if cells and line.startswith("|"):
        cells.pop(0)
    if cells and ended_with_sep:
        cells.pop()
    return cells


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
