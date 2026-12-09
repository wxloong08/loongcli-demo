import json

import pytest

from mdtable.cli import main


def test_format_from_file(tmp_path, capsys):
    f = tmp_path / "t.md"
    f.write_text("| a | b |\n|---|---|\n| 1 | 22 |\n", encoding="utf-8")
    assert main(["format", str(f)]) == 0
    assert capsys.readouterr().out.splitlines()[2] == "| 1   | 22  |"


def test_stats_from_file(tmp_path, capsys):
    f = tmp_path / "t.md"
    f.write_text("| a | b |\n|---|---|\n| 1 | x |\n", encoding="utf-8")
    assert main(["stats", str(f)]) == 0
    assert "a: width=1 empty=0 type=number" in capsys.readouterr().out


def test_format_json_prints_parsed_table(tmp_path, capsys):
    f = tmp_path / "t.md"
    f.write_text("| a | b |\n|:--|--:|\n| 1 | 中文 |\n", encoding="utf-8")
    assert main(["format", "--json", str(f)]) == 0
    assert json.loads(capsys.readouterr().out) == {
        "header": ["a", "b"],
        "align": ["left", "right"],
        "rows": [["1", "中文"]],
    }


def test_format_json_unescapes_escaped_pipe(tmp_path, capsys):
    f = tmp_path / "t.md"
    f.write_text("| a |\n|---|\n| x\\|y |\n", encoding="utf-8")
    assert main(["format", "--json", str(f)]) == 0
    assert json.loads(capsys.readouterr().out)["rows"] == [["x|y"]]


def test_stats_json_prints_column_stats(tmp_path, capsys):
    f = tmp_path / "t.md"
    f.write_text("| a | b |\n|---|---|\n| 1 | x |\n| 22 | |\n", encoding="utf-8")
    assert main(["stats", "--json", str(f)]) == 0
    assert json.loads(capsys.readouterr().out) == [
        {"name": "a", "max_width": 2, "empty": 0, "numeric": True},
        {"name": "b", "max_width": 1, "empty": 1, "numeric": False},
    ]


def test_missing_file_is_an_error(capsys):
    assert main(["format", "does-not-exist.md"]) == 1
    assert "mdtable:" in capsys.readouterr().err


def test_format_max_width_truncates_cells(tmp_path, capsys):
    f = tmp_path / "t.md"
    f.write_text("| a | b |\n|---|---|\n| abcdefgh | 中文中文 |\n", encoding="utf-8")
    assert main(["format", "--max-width", "5", str(f)]) == 0
    assert capsys.readouterr().out.splitlines()[2] == "| abcd… | 中文… |"


def test_format_json_ignores_max_width(tmp_path, capsys):
    f = tmp_path / "t.md"
    f.write_text("| a |\n|---|\n| abcdefgh |\n", encoding="utf-8")
    assert main(["format", "--json", "--max-width", "3", str(f)]) == 0
    assert json.loads(capsys.readouterr().out)["rows"] == [["abcdefgh"]]


def test_format_max_width_must_be_positive(tmp_path):
    f = tmp_path / "t.md"
    f.write_text("| a |\n|---|\n| b |\n", encoding="utf-8")
    with pytest.raises(SystemExit) as excinfo:
        main(["format", "--max-width", "0", str(f)])
    assert excinfo.value.code == 2
