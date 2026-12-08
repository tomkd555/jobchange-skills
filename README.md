# job-change skills

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3-3776AB.svg)](#インストール)

日本国内の中途採用における転職活動を支援する Claude Code プラグインです。下の「機能一覧」にある 6 つの機能を搭載し、収集した情報には出典を明記します。

## インストール

```bash
/plugin marketplace add https://github.com/tomkd555/jobchange-skills.git
/plugin install job-change@job-change-skills
```

※求人情報の取得に Claude in Chrome、スクリプト実行に Python 3 を使用します。

### Claude Code と Codex への詳しいインストール手順

- [Claude Code への手動インストール](docs/install-claude-code.md)
- [Codex へのインストール](docs/install-codex.md)

## 機能一覧

| 機能 | 処理内容 |
|---|---|
| 求人検索 | 希望条件に合わせて求人を検索 |
| 求人チェック | 1件の求人情報と、その企業の公表データを取得し、希望条件と比較 |
| 企業研究 | 会社概要、業務実態、残業・年収、業績リスク、面接で確認する点をまとめたレポートを作成 |
| 選考比較 | 2〜5 件の求人や内定条件を比較・記録 |
| 応募書類の最適化 | 応募先に合わせて履歴書・職務経歴書を調整（入力した書類にない情報の混入を自動検出） |
| エピソードの整理 | 聞き取りで仕事のエピソードを STAR 形式（状況、タスク、アクション、結果）に整理し、応募先の評価基準に合わせた面接用のメモを作成（回答にない情報の混入を自動検出） |

## 設定

設定ファイルの仕様は [docs/configuration.md](docs/configuration.md) を参照してください。

## 個人情報の扱いと、利用者が行う操作

- 現在の勤務先名や年収の入力は求めませんが、入力した書類と聞き取りの回答に書かれた内容は、設定したデータの保存先にそのまま保存します。
- Web検索には企業名、求人情報、匿名化した希望条件を使い、入力した書類の本文と聞き取りの回答は送信しません。
- 求人への応募、転職エージェントへの登録、スカウトへの返信は利用者自身が行います。

## ライセンス

[MIT License](LICENSE)