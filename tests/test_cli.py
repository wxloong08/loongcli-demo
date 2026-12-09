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


def test_missing_file_is_an_error(capsys):
    assert main(["format", "does-not-exist.md"]) == 1
    assert "mdtable:" in capsys.readouterr().err
