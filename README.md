# Docling Document Processor

DoclingをDocker環境で動作させる文書処理ツールです。PDF、Word、PowerPoint、Excel等の様々な形式の文書をMarkdownやJSON形式に変換できます。OCR機能により画像内のテキストも抽出可能です。

## 概要

[Docling](https://github.com/docling-project/docling)は、IBMが開発した文書処理ツールで、多様なフォーマットの文書を解析し、統一された形式に変換することができます。このプロジェクトでは、Dockerを使用してDoclingの実行環境を構築し、簡単に文書変換を行えるようにしています。

## 必要な環境

- Docker Desktop (Docker Engine 20.10以上)
- Docker Compose (v2.0以上)
- Git

## 環境構築

### 1. リポジトリのクローン

```bash
git clone https://github.com/yoshiyasugimoto/docling-sample.git
cd docling-sample
```

### 2. Dockerイメージのビルド

```bash
docker compose build
```

このコマンドにより、Python 3.11環境にDoclingと必要な依存関係がインストールされます。

### 3. ディレクトリ構造の確認

```
docling-sample/
├── Dockerfile          # Dockerイメージ定義
├── compose.yml  # Docker Compose設定
├── main.py            # メインアプリケーション
├── requirements.txt   # Python依存関係
├── documents/         # 入力文書を配置するディレクトリ
├── output/           # 変換結果が出力されるディレクトリ
└── README.md         # このファイル
```

## 実行方法

### 方法1: Docker Composeで実行

#### 基本的な実行

```bash
# コンテナを起動して実行
docker compose up

# バックグラウンドで実行
docker compose up -d

# ログを確認
docker compose logs -f
```

#### 文書を処理する場合

1. 処理したい文書を`documents/`フォルダに配置
```bash
cp ~/Downloads/sample.pdf documents/
cp ~/Downloads/report.docx documents/
```

2. コンテナを実行
```bash
docker compose run --rm docling
```

### 方法2: Dockerコンテナに入って実行

```bash
# コンテナにシェルで入る
docker compose run --rm docling bash

# コンテナ内でPythonスクリプトを実行
python main.py
```

### 方法3: ローカルPython環境で実行（Dockerを使わない場合）

```bash
# Python仮想環境の作成
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 依存関係のインストール
pip install -r requirements.txt

# 実行
python main.py
```

## main.pyの機能

### 主な機能

1. **自動文書検出**: `documents/`フォルダ内の対応形式のファイルを自動検出
2. **複数形式対応**: PDF、DOCX、PPTX、XLSX、HTML、TXT、MDファイルに対応
3. **複数出力形式**: MarkdownとJSON形式で出力
4. **URL対応**: Web上の文書も処理可能（ArXiv論文等）
5. **バッチ処理**: 複数ファイルを一度に処理
6. **OCRサポート**: 画像やスキャンされた文書からのテキスト抽出

### コマンドラインオプション

```bash
# OCRを有効にして実行
python main.py --ocr

# カスタムディレクトリを指定
python main.py --documents-dir ./my-docs --output-dir ./results

# Docker環境でOCRを有効にして実行
docker compose run --rm docling python main.py --ocr
```

## サポートファイル形式

- **PDF** (.pdf) - 最も高度な解析機能
- **Microsoft Word** (.docx)
- **Microsoft PowerPoint** (.pptx)
- **Microsoft Excel** (.xlsx)
- **HTML** (.html)
- **テキストファイル** (.txt)
- **Markdown** (.md)
- **画像** (OCR有効時)
- **音声・動画** (トランスクリプト抽出)

## 出力形式

処理された文書は`output/`フォルダに以下の形式で保存されます：

- **Markdown形式** (`{ファイル名}.md`) - 読みやすいテキスト形式
- **JSON形式** (`{ファイル名}.json`) - 構造化データ形式

## 使用例

### 例1: PDFファイルの変換

```bash
# PDFファイルを配置
cp ~/important-document.pdf documents/

# 変換実行
docker compose run --rm docling

# 結果確認
ls output/
# important-document.md
# important-document.json
```

### 例2: 複数ファイルの一括処理

```bash
# 複数ファイルを配置
cp ~/Documents/*.pdf documents/
cp ~/Documents/*.docx documents/

# 一括変換
docker compose run --rm docling
```

### 例3: URLから直接変換

main.pyはURLからの文書取得もサポートしています。documentsフォルダが空の場合、自動的にArXivからサンプル論文を取得して処理します。

### 例4: OCRを使用した画像付き文書の処理

```bash
# OCR機能を有効にして実行
docker compose run --rm docling python main.py --ocr

# ローカル環境の場合
python main.py --ocr
```

## トラブルシューティング

### Dockerイメージのビルドが失敗する場合

```bash
# キャッシュをクリアして再ビルド
docker compose build --no-cache
```

### メモリ不足エラーが発生する場合

Docker Desktopの設定でメモリ割り当てを増やしてください：
- Docker Desktop → Settings → Resources → Memory を 4GB以上に設定

### 文書の処理が遅い場合

- 大きなPDFファイルは処理に時間がかかります
- OCRを無効にすることで処理速度が向上します
- `TableFormerMode.FAST`を使用すると、テーブル認識の速度が向上します

## 高度な設定

### 環境変数の設定

compose.ymlで環境変数を設定できます：

```yaml
environment:
  - PYTHONUNBUFFERED=1
  - DOCLING_USE_OCR=true  # OCRを常に有効化
```

### ボリュームマウント

追加のディレクトリをマウントする場合：

```yaml
volumes:
  - ./documents:/app/documents
  - ./output:/app/output
  - ./custom-config:/app/config  # カスタム設定用
```

## 開発者向け情報

### デバッグモード

```bash
# インタラクティブモードで実行
docker compose run --rm docling python -i main.py

# デバッガーを使用
docker compose run --rm -e PYTHONDEBUG=1 docling python -m pdb main.py
```

### テスト実行

```bash
# テストスクリプトがある場合
docker compose run --rm docling python -m pytest tests/
```

## ライセンス

このサンプルプロジェクトはMITライセンスです。
Docling自体はMITライセンスで公開されています。

## 参考リンク

- [Docling公式リポジトリ](https://github.com/docling-project/docling)
- [Doclingドキュメント](https://docling.io/docs/)
- [Docker公式ドキュメント](https://docs.docker.com/)

## 貢献

プルリクエストや問題報告を歓迎します。

## お問い合わせ

問題や質問がある場合は、GitHubのIssueを作成してください。
