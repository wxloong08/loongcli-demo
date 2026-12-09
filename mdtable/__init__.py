"""mdtable: parse, format and inspect GitHub-flavored Markdown tables."""
from .parser import Table, parse
from .render import render
from .stats import column_stats

__all__ = ["Table", "parse", "render", "column_stats"]
