"""デモ2用サンプル: 意図的にテストが落ちる電卓モジュール。"""


def add(a, b):
    """2つの数値を加算する。

    Args:
        a: 加算される数値。
        b: 加算する数値。

    Returns:
        a と b の和。
    """
    return a + b


def divide(a, b):
    """2つの数値を除算する。

    Args:
        a: 割られる数値。
        b: 割る数値。

    Returns:
        a を b で割った商。

    Note:
        意図的なバグ: b == 0 のガードがない(テストが落ちる)。
    """
    # 意図的なバグ: b == 0 のガードがない(テストが落ちる)
    return a / b


def percentage(part, whole):
    """全体に対する部分の割合(パーセント)を計算する。

    Args:
        part: 部分の数値。
        whole: 全体の数値。

    Returns:
        part が whole に占める割合(パーセント)。

    Note:
        意図的なバグ: 100倍を忘れている(テストが落ちる)。
    """
    # 意図的なバグ: 100倍を忘れている(テストが落ちる)
    return part / whole
