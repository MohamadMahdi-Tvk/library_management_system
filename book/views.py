from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from . import models
from .forms import BookForm, AuthorForm, CategoryForm
from django.contrib import messages
from datetime import timedelta
from django.utils import timezone
from django.core.paginator import Paginator
from django.db.models import Count, Prefetch
from .models import Author, Category


@login_required
def dashboard(request):
    total_books = models.Book.objects.count()
    total_authors = models.Author.objects.count()
    total_categories = models.Category.objects.count()

    active_borrowings = models.Borrowing.objects.filter(
        status='borrowed'
    ).count()

    returned_borrowings = models.Borrowing.objects.filter(
        status='returned'
    ).count()

    latest_books = models.Book.objects.order_by(
        '-created_at'
    )[:5]

    latest_borrowings = models.Borrowing.objects.select_related(
        'user',
        'book'
    ).order_by('-request_date')[:5]

    context = {
        'total_books': total_books,
        'total_authors': total_authors,
        'total_categories': total_categories,
        'active_borrowings': active_borrowings,
        'returned_borrowings': returned_borrowings,
        'latest_books': latest_books,
        'latest_borrowings': latest_borrowings,
    }

    return render(
        request,
        'dashboard.html',
        context
    )


def book_list(request):
    q = request.GET.get('q', '').strip()

    books = models.Book.objects.select_related(
        'author'
    ).prefetch_related(
        'categories'
    )

    if q:
        books = books.filter(
            Q(title__icontains=q) |
            Q(author__full_name__icontains=q) |
            Q(isbn__icontains=q)
        ).distinct()

    paginator = Paginator(books, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'books': page_obj,
        'page_obj': page_obj,
    }

    return render(
        request,
        'book_list.html',
        context
    )


def author_list(request):
    q = request.GET.get('q', '').strip()

    authors = models.Author.objects.annotate(
        book_count=Count('books', distinct=True)
    ).prefetch_related(
        Prefetch(
            'books',
            queryset=models.Book.objects.only('id', 'title', 'isbn').order_by('title')[:3],
            to_attr='limited_books'
        )
    ).order_by('full_name')

    if q:
        authors = authors.filter(full_name__icontains=q)

    is_librarian = (
            request.user.is_authenticated
            and request.user.groups.filter(name='Librarian').exists()
    )

    paginator = Paginator(authors, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'authors': page_obj,
        'is_librarian': is_librarian,
        'page_obj': page_obj,
        'q': q,
    }

    return render(
        request,
        'author_list.html',
        context
    )


@login_required
def edit_author(request, author_id):
    if not request.user.groups.filter(name='Librarian').exists():
        messages.error(
            request, 'شما اجازه ویرایش نویسنده را ندارید'
        )
        return redirect('author_list')

    author = get_object_or_404(Author, id=author_id)

    if request.method == 'POST':
        form = AuthorForm(request.POST, request.FILES, instance=author)
        if form.is_valid():
            form.save()

            messages.success(
                request, 'اطلاعات نویسنده با موفقیت به روز رسانی شد'
            )
            return redirect('author_list')
    else:
        form = AuthorForm(instance=author)
        context = {
            'form': form,
            'author': author,
        }
        return render(
            request,
            'edit_author.html',
            context
        )


def category_list(request):
    q = request.GET.get('q', '').strip()

    categories = models.Category.objects.annotate(
        book_count=Count('books', distinct=True)
    ).prefetch_related(
        Prefetch(
            'books',
            queryset=models.Book.objects.only('id', 'title', 'isbn').order_by('title')[:4],
            to_attr='limited_books'
        )
    ).order_by('title')

    if q:
        categories = categories.filter(title__icontains=q)

    is_librarian = (
            request.user.is_authenticated
            and request.user.groups.filter(name='Librarian').exists()
    )

    paginator = Paginator(categories, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'categories': page_obj,
        'is_librarian': is_librarian,
        'page_obj': page_obj,
        'q': q,
    }

    return render(
        request,
        'category_list.html',
        context
    )


@login_required
def edit_category(request, category_id):
    if not request.user.groups.filter(name='Librarian').exists():
        messages.error(
            request,
            'شما اجازه ویرایش دسته بندی را ندارید'
        )
        return redirect('category_list')
    category = get_object_or_404(Category, id=category_id)

    if request.method == 'POST':
        form = CategoryForm(request.POST, request.FILES, instance=category)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'دسته بندی با موفقیت به روز رسانی شد'
            )
            return redirect('category_list')
    else:
        form = CategoryForm(instance=category)
        context = {
            'form': form,
            'category': category,
        }
        return render(request, 'edit_category.html', context)


@login_required
def my_borrowings(request):
    borrowings = models.Borrowing.objects.filter(
        user=request.user
    ).select_related(
        'book'
    ).order_by(
        '-borrow_date'
    )

    # Statistics
    total_borrowings = borrowings.count()

    pending_borrowings = borrowings.filter(
        status='pending'
    ).count()

    active_borrowings = borrowings.filter(
        status='borrowed'
    ).count()

    returned_borrowings = borrowings.filter(
        status='returned'
    ).count()

    rejected_borrowings = borrowings.filter(
        status='rejected'
    ).count()

    # Pagination
    paginator = Paginator(borrowings, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'borrowings': page_obj,
        'page_obj': page_obj,
        'total_borrowings': total_borrowings,
        'pending_borrowings': pending_borrowings,
        'active_borrowings': active_borrowings,
        'returned_borrowings': returned_borrowings,
        'rejected_borrowings': rejected_borrowings,
    }

    return render(
        request,
        'my_borrowings.html',
        context
    )


def book_detail(request, book_id):
    book = get_object_or_404(
        models.Book.objects.select_related(
            'author'
        ).prefetch_related(
            'categories'
        ),
        id=book_id
    )

    is_member = request.user.groups.filter(name='Member').exists()

    user_borrowing = models.Borrowing.objects.filter(
        user=request.user,
        book=book,
        status__in=['pending', 'borrowed']
    ).first()

    context = {
        'book': book,
        'user_borrowing': user_borrowing,
        'is_member': is_member,
    }

    return render(
        request,
        'book_detail.html',
        context
    )


@login_required
@permission_required('book.change_book', raise_exception=True)
def edit_book(request, book_id):
    book = get_object_or_404(
        models.Book,
        id=book_id
    )
    if request.method == 'POST':

        form = BookForm(
            request.POST,
            request.FILES,
            instance=book
        )
        if form.is_valid():
            form.save()

            return redirect(
                'book_detail',
                book_id=book.id
            )
    else:
        form = BookForm(
            instance=book
        )

    context = {
        'form': form,
        'book': book,
    }

    return render(
        request,
        'edit_book.html',
        context
    )


@login_required
def request_borrow(request, book_id):
    book = get_object_or_404(
        models.Book,
        id=book_id
    )

    if not request.user.groups.filter(name='Member').exists():
        messages.error(
            request,
            'فقط کاربران Member می‌توانند درخواست امانت ثبت کنند.'
        )
        return redirect(
            'book_detail',
            book_id=book.id
        )

    active_request_exists = models.Borrowing.objects.filter(
        user=request.user,
        book=book,
        status__in=['pending', 'borrowed']
    ).exists()

    if active_request_exists:
        messages.warning(
            request,
            'برای این کتاب قبلاً درخواست فعال دارید.'
        )
        return redirect(
            'book_detail',
            book_id=book.id
        )

    models.Borrowing.objects.create(
        user=request.user,
        book=book,
        status='pending'
    )

    messages.success(
        request,
        'درخواست امانت شما با موفقیت ثبت شد و در حال بررسی است.'
    )

    return redirect(
        'book_detail',
        book_id=book.id
    )


@login_required
def borrowing_requests(request):
    if not request.user.groups.filter(
            name='Librarian'
    ).exists():
        messages.error(
            request,
            'شما اجازه دسترسی به این بخش را ندارید.'
        )

        return redirect('dashboard')

    borrowings = models.Borrowing.objects.filter(
        status='pending'
    ).select_related(
        'user',
        'book'
    ).order_by(
        '-borrow_date'
    )

    paginator = Paginator(borrowings, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'borrowings': page_obj,
        'page_obj': page_obj,
    }

    return render(
        request,
        'borrowing_requests.html',
        context
    )


@login_required
def approve_borrowing(request, borrowing_id):
    if not request.user.groups.filter(
            name='Librarian'
    ).exists():
        messages.error(
            request,
            'شما اجازه انجام این عملیات را ندارید.'
        )
        return redirect('dashboard')

    borrowing = get_object_or_404(
        models.Borrowing,
        id=borrowing_id,
        status='pending'
    )

    active_borrowings = models.Borrowing.objects.filter(
        book=borrowing.book,
        status='borrowed'
    ).count()

    if active_borrowings >= borrowing.book.quantity:
        messages.error(
            request,
            'متأسفانه تمام نسخه‌های این کتاب در حال امانت هستند.'
        )
        return redirect('borrowing_requests')

    borrowing.status = 'borrowed'

    borrowing.borrow_date = timezone.now()

    borrowing.due_date = (
            timezone.now().date() + timedelta(days=14)
    )

    borrowing.save()

    borrowing.book.quantity -= 1
    borrowing.book.save(update_fields=['quantity'])

    messages.success(
        request,
        'درخواست امانت با موفقیت تأیید شد.'
    )

    return redirect('borrowing_requests')


@login_required
def reject_borrowing(request, borrowing_id):
    if not request.user.groups.filter(
            name='Librarian'
    ).exists():
        messages.error(
            request,
            'شما اجازه انجام این عملیات را ندارید.'
        )

        return redirect('dashboard')

    borrowing = get_object_or_404(
        models.Borrowing,
        id=borrowing_id,
        status='pending'
    )

    borrowing.status = 'rejected'

    borrowing.save()

    messages.success(
        request,
        'درخواست امانت رد شد.'
    )

    return redirect('borrowing_requests')


@login_required
def borrowing_management(request):
    if not request.user.groups.filter(name='Librarian').exists():
        messages.error(
            request,
            'شما اجازه دسترسی به این بخش را ندارید.'
        )
        return redirect('dashboard')

    borrowings = models.Borrowing.objects.select_related(
        'user',
        'book'
    ).order_by('-request_date')

    # Pagination
    paginator = Paginator(borrowings, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'borrowings': page_obj,
        'page_obj': page_obj,
    }

    return render(
        request,
        'borrowing_management.html',
        context
    )


@login_required
def return_book(request, borrowing_id):
    if not request.user.groups.filter(name='Librarian').exists():
        messages.error(
            request,
            'شما اجازه انجام این عملیات را ندارید.'
        )
        return redirect('dashboard')

    borrowing = get_object_or_404(
        models.Borrowing.objects.select_related('book', 'user'),
        id=borrowing_id,
        status='borrowed'
    )

    borrowing.status = 'returned'
    borrowing.return_date = timezone.now().date()
    borrowing.save()

    borrowing.book.quantity += 1
    borrowing.book.save(update_fields=['quantity'])

    messages.success(
        request,
        'بازگشت کتاب با موفقیت ثبت شد.'
    )

    return redirect('borrowing_management')


@login_required
def create_book(request):
    if not request.user.groups.filter(name='Librarian').exists():
        messages.error(
            request,
            'شما اجازه ثبت کتاب را ندارید.'
        )
        return redirect('book_list')

    if request.method == 'POST':

        form = BookForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'کتاب با موفقیت ثبت شد.'
            )

            return redirect('book_list')

    else:
        form = BookForm()

    context = {
        'form': form,
    }

    return render(
        request,
        'create_book.html',
        context
    )


@login_required
@permission_required('book.add_author')
def create_author(request):
    if request.method == 'POST':

        form = AuthorForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            form.save()

            return redirect('author_list')

    else:

        form = AuthorForm()

    context = {
        'form': form,
    }

    return render(
        request,
        'create_author.html',
        context
    )


@login_required
@permission_required('book.add_category', raise_exception=True)
def create_category(request):
    if request.method == 'POST':

        form = CategoryForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()

            return redirect('category_list')

    else:

        form = CategoryForm()

    context = {
        'form': form,
    }

    return render(
        request,
        'create_category.html',
        context
    )


def author_books(request, author_id):
    author = get_object_or_404(
        models.Author,
        id=author_id
    )

    books = author.books.all().order_by('title')

    paginator = Paginator(books, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'author': author,
        'books': page_obj,
        'page_obj': page_obj,
    }

    return render(
        request,
        'author_books.html',
        context
    )


def category_books(request, category_id):
    category = get_object_or_404(
        models.Category,
        id=category_id
    )
    books = category.books.all().order_by('title')

    paginator = Paginator(books, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'category': category,
        'books': page_obj,
        'page_obj': page_obj,
    }

    return render(
        request,
        'category_books.html',
        context
    )
