from django.shortcuts import render
from book.models import Book, Author, Borrowing
from django.contrib.auth import get_user_model

User = get_user_model()


def home_page(request):
    return render(request, 'home/home_page.html')


def navbar_component(request):
    return render(request, 'shared/navbar_component.html', {})


def hero_component(request):
    return render(request, 'shared/hero_component.html', {})


def statistics_component(request):
    total_books = Book.objects.count()
    total_authors = Author.objects.count()
    active_borrowings = Borrowing.objects.filter(status='borrowed').count()
    total_users = User.objects.count()

    return render(request, 'shared/statistics_component.html', {
        'total_books': total_books,
        'total_authors': total_authors,
        'total_users': total_users,
        'active_borrowings': active_borrowings
    })


def quick_access_component(request):
    return render(request, 'shared/quick_access_component.html', {})


def footer_component(request):
    return render(request, 'shared/footer_component.html', {})
