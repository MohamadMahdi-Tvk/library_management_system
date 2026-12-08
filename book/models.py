from django.db import models
from django.conf import settings
import os
from datetime import datetime


def category_image_upload_path(instance, filename):
    extension = os.path.splitext(filename)[1]
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_%f')
    new_filename = f'category_{timestamp}{extension}'
    return f'categories/{new_filename}'


class Category(models.Model):
    title = models.CharField(max_length=50, verbose_name='نام دسته بندی')
    description = models.TextField(blank=True, verbose_name='توضیحات')
    image = models.ImageField(upload_to=category_image_upload_path, blank=True, null=True,
                              verbose_name='تصویر دسته بندی')

    def __str__(self):
        return self.title

    class Meta:
        db_table = 'categories'
        verbose_name = 'دسته بندی'
        verbose_name_plural = 'دسته بندی ها'


def author_image_upload_path(instance, filename):
    extension = os.path.splitext(filename)[1]
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_%f')
    new_filename = f'author_{timestamp}{extension}'

    return f'authors/{new_filename}'


class Author(models.Model):
    full_name = models.CharField(max_length=100, verbose_name='نام و نام خانوادگی')
    bio = models.TextField(blank=True, verbose_name='زندگی نامه')
    image = models.ImageField(
        upload_to=author_image_upload_path,
        blank=True,
        null=True,
        verbose_name='تصویر نویسنده'
    )

    def __str__(self):
        return self.full_name

    class Meta:
        db_table = 'authors'
        verbose_name = 'نویسنده'
        verbose_name_plural = 'نویسندگان'


def book_image_upload_path(instance, filename):
    extension = os.path.splitext(filename)[1]
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_%f')
    new_filename = f'book_{timestamp}{extension}'
    return f'books/{new_filename}'


class Book(models.Model):
    title = models.CharField(max_length=400, verbose_name='عنوان کتاب')
    image = models.ImageField(upload_to=book_image_upload_path, verbose_name='تصویر کتاب', blank=True, null=True)
    categories = models.ManyToManyField(Category, related_name='books', verbose_name='دسته بندی')
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books', verbose_name='نویسنده')
    isbn = models.CharField(max_length=200, unique=True, null=True, blank=True, verbose_name='شابک')
    description = models.TextField(blank=True, verbose_name='توضیحات')
    publication_year = models.SmallIntegerField(blank=True, null=True, verbose_name='سال انتشار')
    pages = models.PositiveIntegerField(blank=True, null=True, verbose_name='تعداد صفحات')
    quantity = models.PositiveIntegerField(verbose_name='تعداد موجود', default=10)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ثبت کتاب')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='تاریخ آپدیت کتاب')

    def __str__(self):
        return self.title

    class Meta:
        db_table = 'books'
        verbose_name = 'کتاب'
        verbose_name_plural = 'کتاب ها'


class Borrowing(models.Model):
    BORROW_STATUS_CHOICES = [('pending', 'در حال بررسی'), ('borrowed', 'امانت گرفته شده'),
                             ('returned', 'بازگردانده شده'), ('rejected', 'رد شده'), ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='borrowings',
        verbose_name='کاربر'
    )

    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE,
        related_name='borrowings',
        verbose_name='کتاب'
    )

    request_date = models.DateTimeField(
        auto_now_add=True,
        verbose_name='تاریخ و زمان درخواست'
    )

    borrow_date = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name='تاریخ و زمان امانت'
    )

    due_date = models.DateField(
        null=True,
        blank=True,
        verbose_name='مهلت بازگرداندن'
    )

    return_date = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name='تاریخ و زمان بازگرداندن'
    )

    status = models.CharField(
        max_length=20,
        choices=BORROW_STATUS_CHOICES,
        default='pending',
        verbose_name='وضعیت'
    )

    def __str__(self):
        return f'{self.user.username} - {self.book.title}'

    class Meta:
        db_table = 'borrowings'
        verbose_name = 'امانت'
        verbose_name_plural = 'امانت ها'
