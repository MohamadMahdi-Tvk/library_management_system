from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('books/', views.book_list, name='book_list'),
    path('books/<int:book_id>/', views.book_detail, name='book_detail'),
    path('books/<int:book_id>/edit/', views.edit_book, name='edit_book'),
    path('books/<int:book_id>/borrow/', views.request_borrow, name='request_borrow'),
    path('authors/', views.author_list, name='author_list'),
    path('authors/create/', views.create_author, name='create_author'),
    path('categories/', views.category_list, name='category_list'),
    path('categories/create/', views.create_category, name='create_category'),
    path('my-borrowings/', views.my_borrowings, name='my_borrowings'),
    path('borrowing-requests/', views.borrowing_requests, name='borrowing_requests'),
    path('borrowing-requests/<int:borrowing_id>/approve/', views.approve_borrowing, name='approve_borrowing'),
    path('borrowing-requests/<int:borrowing_id>/reject/', views.reject_borrowing, name='reject_borrowing'),

    path('borrowings/', views.borrowing_management, name='borrowing_management'),
    path('borrowings/<int:borrowing_id>/return/', views.return_book, name='return_book'),
    path('books/create/', views.create_book, name='create_book'),

    path('authors/create/', views.create_author, name='create_author'),
    path('authors/<int:author_id>/books/', views.author_books, name='author_books'),
    path('categories/<int:category_id>/books/', views.category_books, name='category_books'),
    path('authors/<int:author_id>/edit/', views.edit_author, name='edit_author'),
    path('categories/<int:category_id>/edit/', views.edit_category, name='edit_category')

]
