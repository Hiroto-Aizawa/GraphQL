import graphene
from graphene_django import DjangoObjectType
from .models import Book, Author


class BookType(DjangoObjectType):
    class Meta:
        model = Book
        fields = "__all__"


class AuthorType(DjangoObjectType):
    class Meta:
        model = Author
        fields = "__all__"


class Query(graphene.ObjectType):
    all_books = graphene.List(BookType)
    all_authors = graphene.List(AuthorType)
    book_by_id = graphene.Field(BookType, id=graphene.Int(required=True))
    author_by_id = graphene.Field(AuthorType, id=graphene.Int(required=True))
    books_by_author = graphene.List(BookType, author=graphene.String(required=True))

    def resolve_all_books(self, info):
        return Book.objects.all()

    def resolve_all_authors(self, info):
        return Author.objects.all()

    def resolve_book_by_id(self, info, id):
        try:
            return Book.objects.get(pk=id)
        except Book.DoesNotExist:
            return None

    def resolve_author_by_id(self, info, id):
        try:
            return Author.objects.get(pk=id)
        except Author.DoesNotExist:
            return None

    def resolve_books_by_author(self, info, author):
        return Book.objects.filter(author__icontains=author)


class CreateBook(graphene.Mutation):
    class Arguments:
        title = graphene.String(required=True)
        author = graphene.String(required=True)
        published_date = graphene.Date(required=True)
        isbn = graphene.String(required=True)
        pages = graphene.Int(required=True)

    book = graphene.Field(BookType)

    def mutate(self, info, title, author, published_date, isbn, pages):
        book = Book(
            title=title,
            author=author,
            published_date=published_date,
            isbn=isbn,
            pages=pages
        )
        book.save()
        return CreateBook(book=book)


class CreateAuthor(graphene.Mutation):
    class Arguments:
        name = graphene.String(required=True)
        birth_date = graphene.Date()
        nationality = graphene.String()

    author = graphene.Field(AuthorType)

    def mutate(self, info, name, birth_date=None, nationality=None):
        author = Author(
            name=name,
            birth_date=birth_date,
            nationality=nationality
        )
        author.save()
        return CreateAuthor(author=author)


class Mutation(graphene.ObjectType):
    create_book = CreateBook.Field()
    create_author = CreateAuthor.Field()


schema = graphene.Schema(query=Query, mutation=Mutation)