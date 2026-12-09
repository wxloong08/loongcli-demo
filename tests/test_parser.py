import pytest

from mdtable.parser import parse, parse_align


def test_basic_table():
    t = parse("| a | b |\n|---|---|\n| 1 | 2 |\n")
    assert t.header == ["a", "b"]
    assert t.rows == [["1", "2"]]


@pytest.mark.parametrize("cell,expected", [("---", "none"), (":--", "left"), ("--:", "right"), (":-:", "center")])
def test_alignment(cell, expected):
    assert parse_align(cell) == expected


def test_short_rows_are_padded():
    t = parse("| a | b | c |\n|---|---|---|\n| 1 |\n")
    assert t.rows == [["1", "", ""]]


def test_escaped_pipe_stays_in_cell():
    # In GFM, \| inside a cell is a literal pipe, not a column separator.
    t = parse("| expr | note |\n|---|---|\n| a \\| b | either |\n")
    assert t.rows == [["a | b", "either"]]


def test_rejects_missing_delimiter_row():
    with pytest.raises(ValueError):
        parse("| a | b |\n| 1 | 2 |\n")
