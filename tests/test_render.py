from mdtable.parser import parse
from mdtable.render import render


def test_render_aligns_columns():
    t = parse("| name | qty |\n|:--|--:|\n| apple | 3 |\n| 梨 | 12 |\n")
    assert render(t) == (
        "| name  | qty |\n"
        "| :---- | --: |\n"
        "| apple |   3 |\n"
        "| 梨    |  12 |\n"
    )


def test_render_escapes_pipes():
    t = parse("| x |\n|---|\n| plain |\n")
    t.rows[0][0] = "a|b"
    assert "a\\|b" in render(t)


def test_render_truncates_cells_to_max_width():
    t = parse("| name | note |\n|---|---|\n| 张三 | 这是一个很长的说明 |\n")
    assert render(t, max_width=6) == (
        "| name | note  |\n"
        "| ---- | ----- |\n"
        "| 张三 | 这是… |\n"
    )


def test_render_max_width_leaves_fitting_cells_alone():
    t = parse("| a |\n|---|\n| abc |\n")
    assert render(t, max_width=3) == render(t)


def test_render_max_width_does_not_leave_dangling_escape():
    t = parse("| x |\n|---|\n| a\\|bc |\n")
    assert render(t, max_width=3).splitlines()[2] == "| a…  |"
