import csv

from django.conf import settings
from django.core.management.base import BaseCommand

from book.models import Category


class Command(BaseCommand):
    help = "Import categories from CSV"

    def handle(self, *args, **options):

        csv_file = settings.BASE_DIR / "data" / "categories.csv"

        with open(
                csv_file,
                mode="r",
                encoding="utf-8-sig"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:

                title = row["title"].strip()

                category, created = Category.objects.get_or_create(
                    title=title
                )

                if created:
                    self.stdout.write(
                        f"Created category: {category.title}"
                    )
                else:
                    self.stdout.write(
                        f"Category already exists: {category.title}"
                    )

        self.stdout.write(
            self.style.SUCCESS(
                "Categories imported successfully."
            )
        )