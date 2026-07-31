# from django.db import models

from django.db import models
from django.db.models.fields import CharField, TextField
from django.urls import reverse


class Genre(models.Model):
    name = models.CharField('Название жанра', max_length=100)
    slug = models.SlugField('URL', max_length=100, unique=True, db_index=True)
    description = models.TextField('Описание', blank=True)
    image = models.ImageField('Изображение жанра', upload_to='genres/', blank=True, null=True)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('genre_detail', kwargs={'slug': self.slug})

    class Meta:
        verbose_name = 'Жанр'
        verbose_name_plural = 'Жанры'
        ordering = ['name']


class Category(models.Model):
    name = models.CharField('Название категории', max_length=100)
    slug = models.SlugField('URL', max_length=100, unique=True, db_index=True)
    description = models.TextField('Описание категории', blank=True)
    image = models.ImageField('Изображение категории', upload_to='categories/', blank=True, null=True)
    created_at = models.DateTimeField('Создана', auto_now_add=True)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('category_detail', kwargs={'slug': self.slug})

    def get_books_count(self):
        """Количество книг в категории"""
        return self.books.count()

    class Meta:
        ordering = ['name']


class Author(models.Model):
    first_name = models.CharField('Имя', max_length=100)
    last_name = models.CharField('Фамилия', max_length=100)
    slug = models.SlugField('URL', max_length=200, unique=True, db_index=True)
    biography = models.TextField('Биография', blank=True)
    birth_date = models.DateField('Дата рождения', null=True, blank=True)
    photo = models.ImageField('Фото', upload_to='authors/', blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def get_absolute_url(self):
        return reverse('author_detail', kwargs={'pk': self.pk})

    class Meta:
        verbose_name = 'Автор'
        verbose_name_plural = 'Авторы'
        ordering = ['last_name', 'first_name']


class Book(models.Model):
    title = models.CharField('Название книги', max_length=255)
    slug = models.SlugField('URL', max_length=255, unique=True, db_index=True)
    description = models.TextField('Описание')
    pages = models.PositiveIntegerField('Количество страниц')
    publication_year = models.PositiveIntegerField('Год издания')
    publisher = models.CharField('Издательство', max_length=200, blank=True)
    image = models.ImageField('Обложка', upload_to='books/', blank=True, null=True)
    # file_pdf = models.FileField('PDF файл', upload_to='books/pdfs/', blank=True, null=True)

    genre = models.ForeignKey(
        Genre,
        on_delete=models.PROTECT,
        verbose_name='Жанр',
        related_name='books'
    )
    categories = models.ManyToManyField(Category, verbose_name='Категории', related_name='books', blank=True)
    authors = models.ManyToManyField(Author, verbose_name='Авторы', related_name='books')

    created_at = models.DateTimeField('Добавлено', auto_now_add=True)
    updated_at = models.DateTimeField('Обновлено', auto_now=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('book_detail', kwargs={'slug': self.slug})

    def display_categories(self):
        return ', '.join([cat.name for cat in self.categories.all()])

    display_categories.short_description = 'Категории'

    def display_authors(self):
        return ', '.join([author.__str__() for author in self.authors.all()])

    display_authors.short_description = 'Авторы'

    class Meta:
        verbose_name = 'Книга'
        verbose_name_plural = 'Книги'
        ordering = ['title']
