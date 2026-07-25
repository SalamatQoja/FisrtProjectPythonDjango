from django.contrib import redirects
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseRedirect, HttpResponsePermanentRedirect
from django.shortcuts import render, redirect
from django.template.defaultfilters import title
from django.urls import reverse
from django.template.loader import render_to_string
from django.shortcuts import render, get_object_or_404
from .models import Genre, Author, Book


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


def book_detail(request, slug):
    book = get_object_or_404(Book, slug=slug)
    return render(request, 'women/book_detail.html', {
        'book': book,
        'title': book.title
    })


def author_list(request):
    authors = Author.objects.all()
    return render(request, 'women/author_list.html', {
        'authors': authors,
        'title': 'Авторы'
    })


def author_detail(request, pk):
    author = get_object_or_404(Author, pk=pk)
    books = Author.books.all()
    return render(request, 'women/author_detail.html', {
        'author': author,
        'books': books,
        'title': f"{author.first_name} {author.last_name}"
    })


def photo(request):
    return render(request, "women/photo.html", {"title": "Фотодокументы"})


def daily(request):
    return render(request, "women/daily.html", {"title": "Дневники"})


#
# def archive(request, year):
#     if year > 2023:
#         uri = reverse("cats", args=("famous",))
#         return HttpResponsePermanentRedirect(uri)
#
#     return HttpResponse(f"<h1>Архив по годам</h1><p>{year}</p> ")


def page_not_found(request, exception):
    return HttpResponseNotFound("<h1>Страница не найдено</h1>")
