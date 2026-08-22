from django.contrib import admin
from django.utils.html import format_html

from .models import Genre, Author, Book, Category


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'image_preview']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']
    readonly_fields = ['image_preview']
    fields = ['name', 'slug', 'description', 'image', 'image_preview']

    # def image_preview(self, obj):
    #     # obj.image — это ImageFieldFile; пустая строка/отсутствие файла = falsy
    #
    #     return format_html(
    #         '<span style="color: #999;">Нет изображения</span>'
    #     )
    #
    # image_preview.short_description = 'Превью'

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-height: 80px; border-radius: 6px;" />',
                obj.image.url
            )
        return format_html('<span style="color: #999;">{}</span>', 'Нет изображения')

    image_preview.short_description = 'Превью'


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
    list_display = ['title', 'display_authors', 'display_categories', 'publication_year', 'image_preview']
    list_filter = ['publication_year', 'categories']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['authors', 'categories']
    readonly_fields = ['image_preview']

    # def display_authors(self, obj):
    #     return ', '.join([a.name for a in obj.authors.all()])
    #
    # display_authors.short_description = 'Авторы'
    #
    # def image_preview(self, obj):
    #     if obj.image:
    #         return format_html(
    #             '<img src="{}" style="max-height: 80px; border-radius: 6px;" />',
    #             obj.image.url
    #         )
    #     return format_html('<span style="color: #999;">{}</span>', 'Нет обложки')
    #
    # image_preview.short_description = 'Обложка'

    def display_authors(self, obj):
        return ', '.join([str(a) for a in obj.authors.all()])

    display_authors.short_description = 'Авторы'

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-height: 80px; border-radius: 6px;" />',
                obj.image.url
            )
        return format_html('<span style="color: #999;">{}</span>', 'Нет обложки')

    image_preview.short_description = 'Обложка'
