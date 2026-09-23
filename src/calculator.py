"""デモ2用サンプル: 意図的にテストが落ちる電卓モジュール。"""


def add(a, b):
    return a + b


def divide(a, b):
    """2つの数を除算する。

    Args:
        a: 被除数。
        b: 除数。

    Returns:
        除算結果。b が 0 の場合は None。
    """
    if b == 0:
        return None
    return a / b


def percentage(part, whole):
    """part が whole に占める割合をパーセントで返す。

    Args:
        part: 部分の値。
        whole: 全体の値。

    Returns:
        パーセント値（例: 25/200 → 12.5）。
    """
    return part / whole * 100
