# Django GraphQL API Server

PythonとDjangoを使用したGraphQL Web APIサーバーです。

## セットアップ

1. 依存関係をインストール:
```bash
pip install -r requirements.txt
```

2. データベースのマイグレーション:
```bash
python manage.py makemigrations
python manage.py migrate
```

3. 管理者ユーザーの作成 (オプション):
```bash
python manage.py createsuperuser
```

4. サーバーの起動:
```bash
python manage.py runserver
```

## GraphQL エンドポイント

サーバー起動後、以下のURLでGraphQLインターフェースにアクセスできます:
- GraphiQL: http://127.0.0.1:8000/graphql/

## 使用可能なクエリ例

### 全ての本を取得:
```graphql
query {
  allBooks {
    id
    title
    author
    publishedDate
    isbn
    pages
  }
}
```

### 特定の本を取得:
```graphql
query {
  bookById(id: 1) {
    title
    author
    publishedDate
  }
}
```

### 作者名で検索:
```graphql
query {
  booksByAuthor(author: "村上春樹") {
    title
    publishedDate
  }
}
```

## ミューテーション例

### 新しい本を作成:
```graphql
mutation {
  createBook(
    title: "1Q84"
    author: "村上春樹"
    publishedDate: "2009-05-29"
    isbn: "9784103534239"
    pages: 554
  ) {
    book {
      id
      title
      author
    }
  }
}
```

### 新しい作者を作成:
```graphql
mutation {
  createAuthor(
    name: "村上春樹"
    birthDate: "1949-01-12"
    nationality: "日本"
  ) {
    author {
      id
      name
      nationality
    }
  }
}
```

## 管理画面

管理画面にアクセス: http://127.0.0.1:8000/admin/