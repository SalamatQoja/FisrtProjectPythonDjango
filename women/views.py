from django.contrib import redirects
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseRedirect, HttpResponsePermanentRedirect
from django.shortcuts import render, redirect
from django.template.defaultfilters import title
from django.urls import reverse
from django.template.loader import render_to_string



def index(request):
    # t = render_to_string("women/index.html")
    # return HttpResponse(t)

    return render(request, "women/index.html", {"title": "Главная"})


def author(request):
    return render(request, "women/author.html", {"title": "Автор"})


def book(request):
    return render(request, "women/book.html", {"title": "Книга"})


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
