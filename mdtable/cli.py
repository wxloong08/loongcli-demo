"""Command line: ``python -m mdtable format FILE`` / ``python -m mdtable stats FILE``."""
from __future__ import annotations

import argparse
import json
import sys

from .parser import Table, parse
from .render import render
from .stats import ColumnStats, column_stats


def _read(path: str) -> str:
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()


def _dump(payload: object) -> str:
    return json.dumps(payload, ensure_ascii=False, indent=2) + "\n"


def _table_json(table: Table) -> str:
    return _dump({"header": table.header, "align": table.align, "rows": table.rows})


def _stats_json(cols: list[ColumnStats]) -> str:
    return _dump([
        {"name": c.name, "max_width": c.max_width, "empty": c.empty, "numeric": c.numeric}
        for c in cols
    ])


def _positive_int(value: str) -> int:
    try:
        number = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"invalid integer: {value!r}")
    if number < 1:
        raise argparse.ArgumentTypeError("must be at least 1")
    return number


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="mdtable", description="Format and inspect Markdown tables.")
    sub = parser.add_subparsers(dest="command", required=True)
    fmt = sub.add_parser("format", help="print the table with aligned columns")
    fmt.add_argument("file", help="Markdown file, or - for stdin")
    fmt.add_argument("--json", action="store_true", help="print the parsed table as JSON")
    fmt.add_argument(
        "--max-width",
        type=_positive_int,
        metavar="N",
        help="truncate cells wider than N display columns, ending them with … "
             "(CJK counts as 2; text output only)",
    )
    st = sub.add_parser("stats", help="print per-column statistics")
    st.add_argument("file", help="Markdown file, or - for stdin")
    st.add_argument("--json", action="store_true", help="print the statistics as JSON")
    args = parser.parse_args(argv)

    try:
        table = parse(_read(args.file))
    except (OSError, ValueError) as e:
        print(f"mdtable: {e}", file=sys.stderr)
        return 1

    if args.command == "format":
        sys.stdout.write(_table_json(table) if args.json else render(table, max_width=args.max_width))
    elif args.json:
        sys.stdout.write(_stats_json(column_stats(table)))
    else:
        for col in column_stats(table):
            kind = "number" if col.numeric else "text"
            print(f"{col.name}: width={col.max_width} empty={col.empty} type={kind}")
    return 0
