# Flet チュートリアル サンプルコード

`flet-tutorial.tex` 本文に登場する実行可能なサンプルを、1 ファイルずつ
取り出したものです。各ファイルは先頭に PEP 723 形式の依存関係宣言を備えている
ため、[uv](https://docs.astral.sh/uv/) があれば次の 1 行で実行できます
（仮想環境の手動作成も `pip install` も不要です）。

```sh
uv run samples/01-beginner/hello.py
```

各サンプルは既定でデスクトップアプリ（ネイティブウィンドウ）として起動します。
ブラウザで動かしたい場合は、次のように `flet run --web` を使ってください。

```sh
uv run flet run --web samples/01-beginner/hello.py
```

> **メモ**: `flet-charts` / `matplotlib` / `pandas` / `httpx` を使うサンプルは、
> 初回実行時に依存パッケージの取得が走るため、起動まで少し時間がかかります。

> **メモ**: `sqlite_memo.py` / `ex10_search_memo.py` / `todo.py` は、実行した
> ディレクトリに SQLite データベースファイル（`*.db`）を作成します。これらは
> リポジトリの `.gitignore` で除外済みです。

これらのサンプルをルーティングで 1 つのアプリにまとめた **統合 Web 版** も
用意しています。詳しくは [`../webapp/README.md`](../webapp/README.md) を参照して
ください。

## ディレクトリ構成

| ディレクトリ | 対応する範囲 |
| --- | --- |
| `01-beginner/` | 初級編（第 2〜6 章） |
| `02-intermediate/` | 中級編（第 7〜13 章） |
| `03-advanced/` | 上級編（第 14〜21 章） |
| `04-applications/` | 応用編：完成アプリ（応用 1〜5） |

## 一覧

### 01-beginner（初級編）

| ファイル | 内容 | 対応箇所 |
| --- | --- | --- |
| `hello_minimal.py` | PEP 723 形式の最小例 | 第 2 章 |
| `hello.py` | 最初の Flet アプリ | 第 3 章 |
| `buttons.py` | 各種ボタン | 第 4 章 |
| `textfield_echo.py` | 入力値を反映するエコー | 第 4 章 |
| `row_column.py` | Row と Column の組合せ | 第 5 章 |
| `ex01_name_age.py` | 練習問題 1：名前と年齢 | 第 6 章 |
| `ex02_random_color.py` | 練習問題 2：ランダム背景色 | 第 6 章 |
| `ex03_checkbox_validation.py` | 練習問題 3：チェックボックス検証 | 第 6 章 |
| `ex04_profile_cards.py` | 練習問題 4：レスポンシブカード | 第 6 章 |

### 02-intermediate（中級編）

| ファイル | 内容 | 対応箇所 |
| --- | --- | --- |
| `counter.py` | カウンタ | 第 7 章 |
| `counter_class.py` | クラスベースのカウンタ | 第 7 章 |
| `theme_toggle.py` | ライト／ダーク切替え | 第 8 章 |
| `routing.py` | ルーティング | 第 9 章 |
| `alert_dialog.py` | 確認ダイアログ | 第 10 章 |
| `form_validation.py` | フォームのバリデーション | 第 11 章 |
| `async_progress.py` | 非同期プログレスバー | 第 12 章 |
| `ex05_uppercase_toggle.py` | 練習問題 5：大文字トグル | 第 13 章 |
| `ex06_tabs.py` | 練習問題 6：タブ | 第 13 章 |
| `ex07_clock.py` | 練習問題 7：デジタル時計 | 第 13 章 |
| `ex08_mail_form.py` | 練習問題 8：メールフォーム | 第 13 章 |

### 03-advanced（上級編）

| ファイル | 内容 | 対応箇所 |
| --- | --- | --- |
| `persistent_counter.py` | SharedPreferences での永続化 | 第 14 章 |
| `file_picker.py` | FilePicker | 第 14 章 |
| `sqlite_memo.py` | SQLite メモ | 第 15 章 |
| `line_chart.py` | 折れ線チャート | 第 16 章 |
| `matplotlib_chart.py` | Matplotlib 統合 | 第 16 章 |
| `custom_card.py` | カスタムコントロール | 第 17 章 |
| `weather_http.py` | 天気 API（httpx） | 第 18 章 |
| `ex09_launch_counter.py` | 練習問題 9：起動回数カウンタ | 第 21 章 |
| `ex10_search_memo.py` | 練習問題 10：検索付きメモ | 第 21 章 |

### 04-applications（応用編：完成アプリ）

| ファイル | 内容 | 対応箇所 |
| --- | --- | --- |
| `todo.py` | ToDo アプリ（SQLite 永続化） | 応用 1 |
| `calculator.py` | 電卓 | 応用 2 |
| `markdown_memo.py` | Markdown プレビュー付メモ | 応用 3 |
| `dashboard.py` | データ可視化ダッシュボード | 応用 4 |
| `chat.py` | チャット風 UI | 応用 5 |
