from mdtable.parser import parse
from mdtable.stats import column_stats


def test_column_stats():
    t = parse("| city | pop |\n|---|--:|\n| 上海 | 2,487 |\n| Oslo | |\n")
    city, pop = column_stats(t)
    assert (city.max_width, city.numeric, city.empty) == (4, False, 0)
    assert (pop.max_width, pop.numeric, pop.empty) == (5, True, 1)
