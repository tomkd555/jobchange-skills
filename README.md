# job-change skills

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3-3776AB.svg)](#インストール)

日本国内の中途採用における転職活動を支援する Claude Code プラグインです。求人検索、求人分析、企業研究、条件比較、応募書類最適化の 5 つの機能を搭載し、収集した情報には出典を明記します。

## インストール

```bash
/plugin marketplace add https://github.com/tomkd555/jobchange-skills.git
/plugin install job-change@job-change-skills
```

※求人情報の取得に Claude in Chrome、スクリプト実行に Python 3 を使用します。

詳細なインストール手順：
- 手動インストール: [docs/install-claude-code.md](docs/install-claude-code.md)
- Codex インストール: [docs/install-codex.md](docs/install-codex.md)

## 機能一覧

| 機能 | 処理内容 |
|---|---|
| **求人検索** | 希望条件に合わせて求人を検索 |
| **求人チェック** | 1件の求人情報と公表データを取得し、希望条件と比較 |
| **企業研究** | 会社概要、業務実態、残業・年収、業績リスク、面接確認点をまとめたレポートを作成 |
| **選考比較** | 2〜5 件の求人や内定条件を比較・記録 |
| **応募書類の最適化** | 応募先に合わせて履歴書・職務経歴書を調整（未記載情報の混入を自動検出） |

設定ファイルの仕様は [docs/configuration.md](docs/configuration.md) を参照してください。

## 個人情報・セキュリティ

- 現在の勤務先名や年収の入力要求はありません（入力された書類内の記述はそのまま保持されます）。
- Web検索時、応募書類の本文は送信されません（匿名化された条件や企業名・求人情報のみ使用）。
- 実際の応募・登録・返信手続きは実行されません。

## ライセンス

[MIT License](LICENSE)