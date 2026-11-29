# public-python-samples

このリポジトリは、ブログ連動の **公開Pythonサンプル集** です。  
各ディレクトリ（`samples/*`）は独立したミニプロジェクトとして構成し、`uv` または `pip + venv` で環境を構築できます。

サンプルには以下の特徴があります。
- ディレクトリ単位で環境を分離
- `pyproject.toml` と必要に応じて `uv.lock` をコミット（`.venv` 本体はコミットしない）
- Codex（各ミニプロジェクト直下の `AGENTS.md`, `PLANS.md`）による自動生成対応のものと、非対応のものが混在
- ブログ記事との相互リンクによって内容を補足

ブログ: （https://www.wanchiku.com/）  
ライセンス: MIT（詳細は [LICENSE](./LICENSE)）

---

## サンプル一覧

| サンプル | 概要 | 既存のブログ記事 |
| --- | --- | --- |
| [beginner-budget-cli](samples/beginner-budget-cli/) | 予算管理CLI | [Windows版Codex appの使い方レビュー｜Pythonコード生成からPushまで試す](https://www.wanchiku.com/codex-app-windows-review/) |
| [beginner-score-cli](samples/beginner-score-cli/) | Python初心者向けの基本サンプルです。入力・繰り返し・条件分岐・関数を使って点数集計CLIを作っています。 | — |
| [csv-excel-text-border](samples/csv-excel-text-border/) | CSVを文字列のままExcelへ変換 | [CSVの値を変えずにExcelで確認しやすくするツールをCodexで作成した](https://www.wanchiku.com/codex-csv-excel-text-border-tool/)／[CodexでCSVをExcelに変換するツールを作ったまとめ](https://www.wanchiku.com/codex-csv-to-excel-tool-summary/) |
| [csvfilter-cli](samples/csvfilter-cli/) | ChatGPTなし、CodexのみでAGENTS.md、PLANS.mdを使ってコーディングしないで作った「CSVフィルターCLIツール」です。 | [CodexだけでCSVフィルターCLIを完全生成してみた：Chatモードの限界と実践レポート](https://www.wanchiku.com/codex-csvfilter-cli-report/) |
| [file-renamer-cli](samples/file-renamer-cli/) | Codexを使ってコーディングしないで作った「ファイル名一括リネーマーツール」です。 | [ChatGPTとCodexで“書かずに作る”Python開発：サンプルツールを完成させた手順公開](https://www.wanchiku.com/codex-uv-python-cli-sample/) |
| [github_repogity_search](https://github.com/ojichiku/public-python-samples/tree/main/samples/github_repogity_search) | GitHubリポジトリ検索のサンプル | — |
| [logfilter-cli](samples/logfilter-cli/) | ChatGPT+CodexでAGENTS.md、PLANS.mdを使ってコーディングしないで作った「ログフィルターCLIツール」です。 | [AGENTS.mdとPLANS.mdでPythonツールを自動生成した実践レポート](https://www.wanchiku.com/agents-md-autogen-logfilter-cli/) |
| [password-generator-cli](samples/password-generator-cli/) | パスワード生成ツールと PyInstaller を使ったPythonコード → EXE化のサンプルです。 | [Pythonなしで動かす：PyInstallerで作るパスワード生成ツール](https://www.wanchiku.com/pyinstaller-chatgpt-password/)／[Nuitkaセットアップ完全ガイド：MSVC設定からEXE生成まで（Windows 11）](https://www.wanchiku.com/nuitka-windows-setup/)／[ChatGPTとCodexでGUIツールをノーコード開発した話](https://www.wanchiku.com/password-generator-gui-nocoding/) |
| [password-generator-gui](samples/password-generator-gui/) | パスワード生成GUI | [ChatGPTとCodexでGUIツールをノーコード開発した話](https://www.wanchiku.com/password-generator-gui-nocoding/) |
| [python-common-sample](samples/python-common-sample/) | ChatGPT+Codexで作ったPythonでよく使用する共通機能です。 | [ChatGPT＋Codexで進めたPython共通機能づくり](https://www.wanchiku.com/python-common-functions-chatgpt-codex/) |
| [python-intro-chatgpt-codex-basics](samples/python-intro-chatgpt-codex-basics/) | Python入門の8章向けに、ChatGPT の質問例と Codex の before/after を公開した最小サンプルです。 | [ChatGPTとCodexでできることを初心者向けにやさしく解説します](https://www.wanchiku.com/chatgpt-codex-what-you-can-do/) |
| [read-markdown-post](samples/read-markdown-post/) | 投稿用Markdownの読み取り | [PythonでMarkdown記事を読み込む｜WordPress投稿ツール作成](https://www.wanchiku.com/python-read-markdown-post/) |
| [subsidy_scraper](samples/subsidy_scraper/) | 中小企業向け補助金情報の収集例 | [中小企業庁の補助金公募情報を一覧化｜Excelへのコピペ作業を減らす](https://www.wanchiku.com/chusho-subsidy-information-list/) |
| [wordpress-draft-publisher-codex](samples/wordpress-draft-publisher-codex/) | WordPress下書き投稿のCodex活用例 | [PythonでMarkdown記事をWordPressへ投稿するシリーズまとめ](https://www.wanchiku.com/python-markdown-wordpress-post-tool-summary/)／[Codexに任せて1時間でWordPress下書き投稿ツールを作ってみた](https://www.wanchiku.com/codex-wordpress-draft-publisher/) |
| [wordpress-post-tool](samples/wordpress-post-tool/) | MarkdownをWordPress下書きにするツール | [PythonでMarkdown記事をWordPressへ下書き投稿する方法](https://www.wanchiku.com/python-markdown-wordpress-draft-post/)／[PythonでMarkdown記事をWordPressへ投稿するシリーズまとめ](https://www.wanchiku.com/python-markdown-wordpress-post-tool-summary/) |
| [wp-rest-api-connection-check](samples/wp-rest-api-connection-check/) | WordPress REST APIの接続確認 | [WordPressRESTAPIを使う準備｜Pythonから接続確認してみる](https://www.wanchiku.com/wordpress-rest-api-python-setup/) |

---

## 環境構築（uv または pip + venv のいずれかを使用）

### 方法A: uvを使用する場合

```bash
cd samples/xxxx
uv sync
```

* `.venv/` はリポジトリにコミットしません。
* `uv.lock` を生成してコミットすると、依存関係を再現できます。
* 追加の依存グループや実行コマンドは、各サンプルのREADMEと `pyproject.toml` を確認してください。

### 方法B: pip + venvを使用する場合

```bash
cd samples/xxxx
python -m venv .venv

# Linuxの場合
source .venv/bin/activate
# Windowsの場合
.venv\Scripts\activate

```

必要なライブラリと実行コマンドはサンプルごとに異なります。各サンプルのREADMEと `pyproject.toml` に従ってインストールしてください。`pip freeze > requirements.txt` で依存を固定する場合は、各サンプルディレクトリに出力して管理します。

---

## 開発規約（共通）

* ディレクトリ構成: `src/<package>/`, `tests/`, `pyproject.toml`
* 品質ツールは各サンプルで必要なものだけを採用し、各サンプルの設定とREADMEに従って実行
* CLI形式を推奨。`python -m <package>` で `src/<package>/__main__.py` を実行するか、`pyproject.toml` の `[project.scripts]` にエントリポイントを登録して `pip install -e .` 後にCLI名で呼び出します。
* 実行ファイル（PyInstallerなどで作るバイナリ）はリポジトリに含めません。

---

## Codex の扱いについて

本リポジトリには、Codex を利用して自動生成・拡張を行うサンプルと、手動で作成した通常のPythonサンプルの両方が含まれます。

Codex対応サンプルでは、プロジェクト直下に以下の2ファイルを置いて運用します。

* `AGENTS.md` : 実装ポリシー（命名規則、例外、関数長など）
* `PLANS.md` : 各サンプルの進行手順（テスト→実装→CLI→ドキュメント）

Codexを使用しないサンプルでは、これらのファイルは含まれません。

---

## 品質ツール

品質ツールはリポジトリ全体で一律に導入せず、各サンプルの `pyproject.toml` に定義されたものだけを使用します。

| サンプル | 使用する品質ツール |
| --- | --- |
| `beginner-budget-cli` | pytest |
| `beginner-score-cli` | pytest |
| `csvfilter-cli` | pytest |
| `file-renamer-cli` | pytest |
| `logfilter-cli` | pytest |
| `password-generator-gui` | pytest |
| `python-common-sample` | pytest |
| `subsidy_scraper` | Ruff、pytest |

上表にないサンプルでは、現時点でRuff、Black、pytestを採用していません。具体的な実行コマンドは各サンプルのREADMEまたは `AGENTS.md` を参照してください。

---

## ブログとの連携

* 対応を確認できた既存記事は、上のサンプル一覧から参照できます。
* 各サンプルのREADMEには単体で使うための説明を置き、公開されている対応記事があれば案内します。
* 更新内容はブログの記事末尾の更新履歴に反映します。

---

## ライセンス

MIT（[LICENSE](./LICENSE) を参照）
