import scrapy
from iranketab_scraper.items import AuthorItem


class AuthorsSpider(scrapy.Spider):
    name = "authors"
    allowed_domains = ["iranketab.ir"]
    start_urls = [
        "https://www.iranketab.ir/book/206480-inside-out"
    ]

    def parse(self, response):
        item = AuthorItem()

        item["full_name"] = response.css(
            'a[itemprop="author"] span[itemprop="name"]::text'
        ).get().strip()

        item["url"] = response.urljoin(
            response.css(
                'a[itemprop="author"]::attr(href)'
            ).get()
        )

        yield item
