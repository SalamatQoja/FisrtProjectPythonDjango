from django.urls import path, register_converter
from . import views
from . import converters

register_converter(converters.FourDigitYearConverter, 'year4')

urlpatterns = [
    path('', views.index, name='home'),
    path('author/', views.author, name='author'),
    path('book/', views.book, name='book'),
    path('photo/', views.photo, name='photo'),
    path('daily/', views.daily, name='daily'),
    path('genres/', views.genre_list, name='genre_list'),
    path('genre/<slug:slug>/', views.genre_detail, name='genre_detail'),
    path('book/<slug:slug>/', views.book_detail, name='book_detail'),
    path('authors/', views.author_list, name='author_list'),
    path('author/<int:pk>/', views.author_detail, name='author_detail'),
    path('category/<slug:slug>/', views.category_detail, name='category_detail')
    # path('cats/<int:cat_id>/',views.categories, name='cats_id'),
    # path('cats/<slug:cat_slug>/', views.categories_by_slug, name='cats'),
    # path('archive/<year4:year>/', views.archive, name='archive'),
]
