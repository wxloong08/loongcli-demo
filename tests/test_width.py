import pytest

from mdtable.width import display_width, truncate


def test_empty_and_ascii():
    assert display_width("") == 0
    assert display_width("abc") == 3


def test_cjk_counts_as_two():
    assert display_width("表格") == 4
    assert display_width("a表b") == 4


def test_fullwidth_punctuation_counts_as_two():
    assert display_width("，") == 2
    assert display_width("你好，世界！") == 12
    assert display_width("（）；：？") == 10


def test_combining_marks_add_no_width():
    assert display_width("e\u0301") == 1
    assert display_width("a\u0300\u0301b") == 2
    assert display_width("表\u0301") == 2


def test_emoji_counts_as_two():
    assert display_width("😀") == 2
    assert display_width("ok😀") == 4
    assert display_width("❤️") == 2
    assert display_width("🇨🇳") == 2


def test_truncate_keeps_text_that_fits():
    assert truncate("abc", 3) == "abc"
    assert truncate("中文", 4) == "中文"


def test_truncate_ascii_ends_with_ellipsis():
    assert truncate("abcdef", 4) == "abc…"


def test_truncate_counts_cjk_as_two_columns():
    assert truncate("中文中文", 5) == "中文…"


def test_truncate_limit_one_is_just_the_ellipsis():
    assert truncate("abc", 1) == "…"


def test_truncate_keeps_combining_marks_with_their_base():
    assert truncate("e\u0301xy", 2) == "e\u0301…"


def test_truncate_emoji():
    assert truncate("😀😀😀", 3) == "😀…"


def test_truncate_rejects_limit_below_one():
    with pytest.raises(ValueError):
        truncate("abc", 0)
