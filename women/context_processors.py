from .models import Author, Category


def sidebar_context(request):

    return {
        'sidebar_categories': Category.objects.all().order_by('name'),
        'sidebar_authors': Author.objects.all().order_by('last_name', 'first_name'),
    }
