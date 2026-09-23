---
name: review
description: チーム標準のコードレビュー(バグ・セキュリティ・可読性の順、日本語)
metadata:
  user-invocable: true
  disable-model-invocation: true
  argument-hint: <対象ファイルまたはdiff>
---

$1 をレビューしてください。観点はバグ → セキュリティ → 可読性の順。指摘は重要度順に番号付きで、各指摘に修正案を1行添えてください。問題がなければ「指摘なし」と簡潔に。
