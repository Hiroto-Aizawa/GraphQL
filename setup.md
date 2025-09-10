# Django GraphQL API サーバー環境構築手順

このドキュメントは、Django + GraphQL Web APIサーバーの環境構築で実行したコマンドを実行順に記載しています。

## 1. 環境確認

```bash
# Pythonバージョンの確認
python3 --version

# pipの確認（利用不可だった場合）
pip3 --version
python3 -m pip --version
```

## 2. 仮想環境の作成（推奨）

```bash
# 仮想環境の作成（環境によっては要sudo apt install python3-venv）
python3 -m venv django_api_env

# 仮想環境の有効化
source django_api_env/bin/activate  # Linux/Mac
# django_api_env\Scripts\activate  # Windows
```

## 3. 依存関係のインストール

```bash
# 必要なパッケージのインストール
pip install -r requirements.txt
```

## 4. Djangoプロジェクトの初期化

```bash
# データベースマイグレーションファイルの作成
python manage.py makemigrations

# データベースマイグレーションの実行
python manage.py migrate
```

## 5. 管理者ユーザーの作成（オプション）

```bash
# スーパーユーザーの作成
python manage.py createsuperuser
```

## 6. サーバーの起動

```bash
# 開発サーバーの起動
python manage.py runserver
```

## 7. 動作確認

ブラウザで以下のURLにアクセス:
- GraphiQL インターフェース: http://127.0.0.1:8000/graphql/
- Django管理画面: http://127.0.0.1:8000/admin/ （スーパーユーザー作成済みの場合）

## 追加的なコマンド

### データベースのリセット

```bash
# データベースファイルの削除
rm db.sqlite3

# マイグレーションファイルの削除（api/migrations内の__pycache__と数字で始まるファイル）
rm -rf api/migrations/__pycache__
rm api/migrations/0*.py

# 再度マイグレーション
python manage.py makemigrations
python manage.py migrate
```

### 依存関係の更新

```bash
# 新しいパッケージを追加した場合
pip freeze > requirements.txt
```

## トラブルシューティング

### pip/仮想環境が使用できない場合:
```bash
# Ubuntu/Debian系
sudo apt update
sudo apt install python3-pip python3-venv

# CentOS/RHEL系
sudo yum install python3-pip
```

### ポートが使用中の場合:
```bash
# 別のポートでサーバーを起動
python manage.py runserver 8001
```