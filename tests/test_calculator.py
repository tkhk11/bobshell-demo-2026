from src.calculator import add, divide, percentage


def test_add():
    assert add(2, 3) == 5


def test_divide_by_zero_returns_none():
    # 仕様: ゼロ除算は None を返す(現実装は ZeroDivisionError → 失敗)
    assert divide(10, 0) is None


def test_percentage():
    # 仕様: percentage(25, 200) == 12.5(現実装は 0.125 → 失敗)
    assert percentage(25, 200) == 12.5
