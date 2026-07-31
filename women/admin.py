from django.contrib import admin
from .models import Genre, Author, Book, Category


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'get_books_count']
    list_filter = []
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = []

    def get_books_count(self, obj):
        return obj.books.count()

    get_books_count.short_description = 'Книг в категории'


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name']
    search_fields = ['first_name', 'last_name']
    list_filter = ['last_name']


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    # list_display = ['title', 'display_authors', 'publication_year', 'pages']
    list_display = ['title', 'display_authors', 'display_categories', 'publication_year']
    list_filter = ['publication_year', 'categories']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['authors', 'categories']

    def display_authors(self, obj):
        return ', '.join([a.name for a in obj.authors.all()])

    display_authors.short_description = 'Авторы'
