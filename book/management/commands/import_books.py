import csv
import os

import requests
from django.conf import settings
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand

from book.models import Category, Author, Book


class Command(BaseCommand):
    help = "Import books from CSV"

    def download_image(self, url):
        """
        Download image from URL and return ContentFile.
        """

        if not url:
            return None

        try:
            response = requests.get(
                url,
                timeout=15,
                headers={
                    "User-Agent": "Mozilla/5.0"
                }
            )

            response.raise_for_status()

            return ContentFile(
                response.content
            )

        except requests.RequestException as e:

            self.stdout.write(
                self.style.WARNING(
                    f"Could not download image: {url}"
                )
            )

            self.stdout.write(
                self.style.WARNING(
                    f"Error: {e}"
                )
            )

            return None

    def handle(self, *args, **options):

        csv_file = settings.BASE_DIR / "data" / "books.csv"

        with open(
                csv_file,
                mode="r",
                encoding="utf-8-sig"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:

                title = row["title"].strip()
                category_title = row["category"].strip()
                author_name = row["author"].strip()

                description = row["description"].strip()
                isbn = row["isbn"].strip()
                pages = row["pages"].strip()
                publication_year = row["publication_year"].strip()
                author_bio = row["author_bio"].strip()

                book_image_url = row["image"].strip()
                author_image_url = row["author_image"].strip()

                # -------------------------------------------------
                # Category
                # -------------------------------------------------

                category = Category.objects.get(
                    title=category_title
                )

                # -------------------------------------------------
                # Author
                # -------------------------------------------------

                author, author_created = Author.objects.get_or_create(
                    full_name=author_name,
                    defaults={
                        "bio": author_bio,
                    }
                )

                if not author.bio and author_bio:
                    author.bio = author_bio
                    author.save()

                # -------------------------------------------------
                # Author Image
                # -------------------------------------------------

                if not author.image and author_image_url:

                    author_image = self.download_image(
                        author_image_url
                    )

                    if author_image:

                        extension = os.path.splitext(
                            author_image_url.split("?")[0]
                        )[1]

                        if not extension:
                            extension = ".jpg"

                        author.image.save(
                            f"author{extension}",
                            author_image,
                            save=True
                        )

                        self.stdout.write(
                            f"Author image saved: {author.full_name}"
                        )

                # -------------------------------------------------
                # Pages
                # -------------------------------------------------

                pages_value = (
                    int(pages)
                    if pages.isdigit()
                    else None
                )

                # -------------------------------------------------
                # Publication Year
                # -------------------------------------------------

                publication_year_value = (
                    int(publication_year)
                    if publication_year.isdigit()
                    else None
                )

                # -------------------------------------------------
                # Create / Get Book
                # -------------------------------------------------

                if isbn:

                    book, book_created = Book.objects.get_or_create(
                        isbn=isbn,
                        defaults={
                            "title": title,
                            "author": author,
                            "description": description,
                            "pages": pages_value,
                            "publication_year": publication_year_value,
                        }
                    )

                else:

                    book, book_created = Book.objects.get_or_create(
                        title=title,
                        defaults={
                            "author": author,
                            "description": description,
                            "pages": pages_value,
                            "publication_year": publication_year_value,
                        }
                    )

                # -------------------------------------------------
                # Update Existing Book
                # -------------------------------------------------

                if not book_created:

                    book.title = title
                    book.author = author
                    book.description = description
                    book.pages = pages_value
                    book.publication_year = publication_year_value

                    if isbn and book.isbn != isbn:
                        book.isbn = isbn

                    book.save()

                # -------------------------------------------------
                # Book Image
                # -------------------------------------------------

                if not book.image and book_image_url:

                    book_image = self.download_image(
                        book_image_url
                    )

                    if book_image:

                        extension = os.path.splitext(
                            book_image_url.split("?")[0]
                        )[1]

                        if not extension:
                            extension = ".jpg"

                        book.image.save(
                            f"book{extension}",
                            book_image,
                            save=True
                        )

                        self.stdout.write(
                            f"Book image saved: {book.title}"
                        )

                # -------------------------------------------------
                # Categories
                # -------------------------------------------------

                book.categories.add(category)

                # -------------------------------------------------
                # Output
                # -------------------------------------------------

                if author_created:
                    self.stdout.write(
                        f"Created author: {author.full_name}"
                    )
                else:
                    self.stdout.write(
                        f"Author already exists: {author.full_name}"
                    )

                if book_created:
                    self.stdout.write(
                        f"Created book: {book.title}"
                    )
                else:
                    self.stdout.write(
                        f"Book already exists: {book.title}"
                    )

        self.stdout.write(
            self.style.SUCCESS(
                "Books imported successfully."
            )
        )