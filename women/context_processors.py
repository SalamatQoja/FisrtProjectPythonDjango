from django.db.models.aggregates import Count

from .models import Author, Category, Book, Genre


def sidebar_context(request):
    """
    Доступно во ВСЕХ шаблонах автоматически (после регистрации в settings.py),
    без необходимости передавать categories/authors из каждого view вручную.
    """
    return {
        'sidebar_categories': Category.objects.all().annotate(books_count=Count('books')).order_by('name'),
        'sidebar_authors': Author.objects.all().annotate(books_count=Count('books')).order_by('last_name', 'first_name'),
        'sidebar_genres': Genre.objects.all().annotate(books_count=Count('books')).order_by('name'),
        'sidebar_books': Book.objects.all().order_by('title'),
    }
