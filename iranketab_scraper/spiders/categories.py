import scrapy
from iranketab_scraper.items import CategoryItem


class CategoriesSpider(scrapy.Spider):
    name = "categories"

    allowed_domains = ["iranketab.ir"]

    start_urls = [
        "https://www.iranketab.ir/tag/284-browse-books-by-subject"
    ]

    def parse(self, response):
        categories = response.css(
            "a.btn.btn-sm.btn-outline-primary div::text"
        ).getall()

        for category in categories:
            item = CategoryItem()
            item["title"] = category.strip()
            yield item
