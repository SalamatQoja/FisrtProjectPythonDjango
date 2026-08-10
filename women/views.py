from django.contrib import redirects
from django.db.models import Count, Q
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseRedirect, HttpResponsePermanentRedirect
from django.shortcuts import render, redirect
from django.template.defaultfilters import title
from django.urls import reverse
from django.template.loader import render_to_string
from django.views import generic
from django.shortcuts import render, get_object_or_404
from .models import Genre, Author, Book, Category


def index(request):
    # t = render_to_string("women/index.html")
    # return HttpResponse(t)

    return render(request, "women/index.html", {"title": "Главная"})


def author(request):
    return render(request, "women/author.html", {"title": "Автор"})


def book(request):
    return render(request, "women/book.html", {"title": "Книга"})


def index(request):
    books = Book.objects.all().order_by('-created_at')[:6]
    genres = Genre.objects.all()
    return render(request, 'women/index.html', {
        'books': books,
        'genres': genres,
        'title': 'Главная'
    })


def genre_list(request):
    genres = Genre.objects.all()
    return render(request, 'women/genre_list.html', {
        'genres': genres,
        'title': 'Жанры'
    })


def genre_detail(request, slug):
    genre = get_object_or_404(Genre, slug=slug)
    books = Book.objects.filter(genre=genre)
    return render(request, 'women/genre_detail.html', {
        'genre': genre,
        'books': books,
        'title': genre.name
    })


# def book_detail(request, slug):
#     book = get_object_or_404(Book, slug=slug)
#     return render(request, 'women/book_detail.html', {
#         'book': book,
#         'title': book.title
#     })


def author_list(request):
    authors = Author.objects.all()
    return render(request, 'women/author_list.html', {
        'authors': authors,
        'title': 'Авторы'
    })


def author_detail(request, pk):
    author = get_object_or_404(Author, pk=pk)
    books = author.books.all()
    return render(request, 'women/author_detail.html', {
        'author': author,
        'books': books,
        'title': f"{author.first_name} {author.last_name}"
    })


def category_list(request):
    categories = Category.objects.all().annotate(books_count=Count('books')).order_by('name')

    return render(request, 'women/category_list.html', {
        'categories': categories,
        'title': 'Категории книг',
    })


def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    books = category.books.all().order_by('title')
    books_count = books.count()

    return render(request, 'women/category_detail.html', {
        'category': category,
        'books': books,
        'books_count': books_count,
        'title': f'Категория: {category.name}'
    })


def book_detail(request, slug):
    book = get_object_or_404(Book, slug=slug)
    similar_books = Book.objects.filter(categories__in=book.categories.all()).exclude(id=book.id).distinct()[:5]

    return render(request, 'women/book_detail.html', {
        'book': book,
        'similar_books': similar_books,
        'title': book.title
    })


def book_search(request):
    query = request.GET.get("q", "").strip()
    books = Book.objects.none()

    if query:
        books = Book.objects.filter(
            Q(title__icontains=query) |
            Q(authors__first_name__icontains=query) |
            Q(authors__last_name__icontains=query) |
            Q(genre__name__icontains=query) |
            Q(categories__name__icontains=query)
        ).distinct()

    return render(request, 'women/search_results.html', {
        'query': query,
        'books': books,
        'title': f'Результаты поиска: {query}' if query else 'Поиск',
    })


def photo(request):
    return render(request, "women/photo.html", {"title": "Фотодокументы"})


def daily(request):
    return render(request, "women/daily.html", {"title": "Дневники"})


def page_not_found(request, exception):
    return HttpResponseNotFound("<h1>Страница не найдено</h1>")
