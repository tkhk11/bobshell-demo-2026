"""デモ2用サンプル: 意図的にテストが落ちる電卓モジュール。"""


def add(a, b):
    return a + b


def divide(a, b):
    # 意図的なバグ: b == 0 のガードがない(テストが落ちる)
    return a / b


def percentage(part, whole):
    # 意図的なバグ: 100倍を忘れている(テストが落ちる)
    return part / whole
