from mdtable.parser import parse
from mdtable.render import display_width, render


def test_display_width_counts_cjk_as_two():
    assert display_width("abc") == 3
    assert display_width("表格") == 4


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
