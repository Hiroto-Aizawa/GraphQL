# Django GraphQL API プロジェクト構成設計書

## プロジェクト概要

PythonとDjangoを使用したGraphQL Web APIサーバーのディレクトリ構成と設計理由について説明します。

## 現在のディレクトリ構成

```
GraphQL/
├── manage.py              # Django管理コマンド
├── requirements.txt       # 依存関係定義
├── README.md             # プロジェクト説明
├── setup.md              # 環境構築手順
├── myproject/            # プロジェクト設定パッケージ
│   ├── __init__.py       # パッケージ化
│   ├── settings.py       # Django設定
│   ├── urls.py           # URLルーティング
│   ├── wsgi.py           # WSGI設定
│   └── asgi.py           # ASGI設定
└── api/                  # APIアプリケーション
    ├── __init__.py       # パッケージ化
    ├── apps.py           # アプリケーション設定
    ├── models.py         # データモデル
    ├── admin.py          # 管理画面設定
    └── schema.py         # GraphQLスキーマ定義
```

## 設計理由と根拠

### 1. ルートディレクトリ設計

#### **manage.py**
- **配置理由**: Djangoの標準的な配置パターン
- **根拠**: プロジェクトルートに配置することでコマンド実行が直感的

#### **requirements.txt**
- **配置理由**: Python標準の依存関係管理ファイル
- **根拠**: 環境構築時に発見しやすく、CI/CDとの親和性が高い

### 2. プロジェクト設定パッケージ（myproject/）

#### **命名方針**
- **選択**: `myproject`という汎用名
- **根拠**: サンプルプロジェクトとして理解しやすい（実開発では変更推奨）

#### **ファイル構成**
```python
# settings.py - 全設定を一元化
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'graphene_django',             # GraphQL対応
    'corsheaders',                 # CORS対応
    'api',                         # カスタムAPI
]
```

- **設計理由**: 小規模プロジェクトでは設定分割は不要
- **根拠**: 保守性と理解容易性のバランス

#### **URL設計**
```python
# urls.py - GraphQLエンドポイントを主要ルートに配置
urlpatterns = [
    path('admin/', admin.site.urls),
    path('graphql/', GraphQLView.as_view(graphiql=True, schema=schema)),
]
```

- **設計理由**: GraphQL中心のAPI設計
- **根拠**: GraphiQLインターフェースによる開発効率の向上

### 3. APIアプリケーション（api/）

#### **単一アプリ構成の採用**
- **選択理由**: GraphQL APIに特化した機能を一つのアプリにまとめる
- **根拠**: 管理の簡素化と機能の一元化

#### **models.py設計**
```python
# BookとAuthorモデルを同一ファイルに配置
class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    # ...

class Author(models.Model):
    name = models.CharField(max_length=100)
    # ...
```

- **設計理由**: 関連性が高く、規模が小さいため同一ファイルに配置
- **根拠**: 認知負荷の軽減と保守性の向上

#### **schema.py設計**
```python
# GraphQL特有のファイル - Query、Mutation、型定義を一元化
class Query(graphene.ObjectType):
    all_books = graphene.List(BookType)
    all_authors = graphene.List(AuthorType)
    # ...

class Mutation(graphene.ObjectType):
    create_book = CreateBook.Field()
    create_author = CreateAuthor.Field()

schema = graphene.Schema(query=Query, mutation=Mutation)
```

- **設計理由**: GraphQLロジックの独立性確保
- **根拠**: RESTとの併用可能性を考慮した分離設計

## 採用しなかった代替案

### 1. アプリ分割パターン
```
❌ 採用しなかった構成:
├── books/
├── authors/
├── graphql_api/
```
**不採用理由**: 小規模プロジェクトでは過度の分割は複雑性を増すため

### 2. モノリシック構成
```
❌ 採用しなかった構成:
├── models.py
├── schema.py  
├── views.py
```
**不採用理由**: Django Appパターンに反し、保守性が低下するため

## 拡張性への考慮

### 1. スケーラビリティ
- **現在**: 単一アプリ構成
- **拡張時**: 機能別アプリ分割が容易
- **根拠**: Djangoの標準パターンに準拠

### 2. 技術スタックの拡張
- **GraphQL**: 独立したschema.pyで管理
- **REST API**: 追加時も既存構造に影響なし
- **根拠**: 責務の明確な分離

## 設計の三本柱

1. **GraphQL APIサーバーとしての機能性**
   - GraphiQLインターフェース提供
   - 柔軟なクエリ・ミューテーション対応

2. **Django標準との親和性**
   - 標準的なプロジェクト構造採用
   - 管理画面との統合

3. **小規模から中規模への拡張性**
   - 単純な初期構成
   - 成長に応じた段階的拡張可能

## 結論

この構成は、開発効率、保守性、拡張性のバランスを重視して設計されています。GraphQL APIサーバーとしての要件を満たしつつ、Django標準パターンに準拠することで、開発者にとって理解しやすく、運用しやすい構成を実現しています。