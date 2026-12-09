"""Command line: ``python -m mdtable format FILE`` / ``python -m mdtable stats FILE``."""
from __future__ import annotations

import argparse
import sys

from .parser import parse
from .render import render
from .stats import column_stats


def _read(path: str) -> str:
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="mdtable", description="Format and inspect Markdown tables.")
    sub = parser.add_subparsers(dest="command", required=True)
    fmt = sub.add_parser("format", help="print the table with aligned columns")
    fmt.add_argument("file", help="Markdown file, or - for stdin")
    st = sub.add_parser("stats", help="print per-column statistics")
    st.add_argument("file", help="Markdown file, or - for stdin")
    args = parser.parse_args(argv)

    try:
        table = parse(_read(args.file))
    except (OSError, ValueError) as e:
        print(f"mdtable: {e}", file=sys.stderr)
        return 1

    if args.command == "format":
        sys.stdout.write(render(table))
    else:
        for col in column_stats(table):
            kind = "number" if col.numeric else "text"
            print(f"{col.name}: width={col.max_width} empty={col.empty} type={kind}")
    return 0
