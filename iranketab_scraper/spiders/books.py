import scrapy
from iranketab_scraper.items import BookItem


class BooksSpider(scrapy.Spider):
    name = "books"
    allowed_domains = ["iranketab.ir"]
    start_urls = [
        "https://www.iranketab.ir/tag/284-browse-books-by-subject"
    ]

    def parse(self, response):
        categories = response.css(
            "a.btn.btn-sm.btn-outline-primary"
        )

        for category in categories:
            title = category.css("div::text").get()
            url = category.attrib["href"]

            yield scrapy.Request(
                url=response.urljoin(url),
                callback=self.parse_category,
                meta={
                    "category_title": title
                }
            )

    def parse_category(self, response):
        category_title = response.meta["category_title"]

        books = response.css(
            "a.card.product-card-simple"
        )[:10]

        for book in books:
            title = book.css("h5::text").get().strip()
            url = response.urljoin(book.attrib["href"])

            yield scrapy.Request(
                url=url,
                callback=self.parse_book,
                meta={
                    "title": title,
                    "url": url,
                    "category": category_title.strip()
                }
            )

    def parse_book(self, response):
        item = BookItem()

        item["title"] = response.meta["title"]
        item["url"] = response.meta["url"]
        item["category"] = response.meta["category"]

        item["author"] = response.css(
            'a[itemprop="author"] span[itemprop="name"]::text'
        ).get().strip()

        author_url = response.css(
            'a[itemprop="author"]::attr(href)'
        ).get()

        item["author_url"] = response.urljoin(author_url) if author_url else None

        item["image"] = response.css(
            'div[lightbox] a::attr(href)'
        ).get()

        item["book_code"] = response.xpath(
            '//span[contains(text(), "کد کتاب:")]/following-sibling::span/text()'
        ).get()

        item["isbn"] = response.xpath(
            '//span[contains(text(), "شابک:")]/following-sibling::span/text()'
        ).get()

        item["pages"] = response.xpath(
            '//span[contains(text(), "تعداد صفحه:")]/following-sibling::span/text()'
        ).get()

        description = response.xpath(
            '//h6[contains(text(), "معرفی کتاب")]/following::div[contains(@class, "text-justify")][1]//p/text()'
        ).getall()

        item["description"] = " ".join(
            text.strip() for text in description
        )

        item["publication_year"] = response.xpath(
            '//span[contains(normalize-space(), "سال انتشار میلادی")]/following-sibling::span[1]/text()'
        ).get()

        yield scrapy.Request(
            url=item["author_url"],
            callback=self.parse_author,
            meta={
                "item": item
            }
        )

    def parse_author(self, response):
        item = response.meta["item"]

        bio = response.css(
            "div.font-bold.text-default.text-justify::text"
        ).get()

        item["author_bio"] = bio.strip() if bio else ""

        author_image = response.css(
            'img[alt="{}"]::attr(src)'.format(item["author"])
        ).get()

        item["author_image"] = (
            response.urljoin(author_image)
            if author_image
            else None
        )

        yield item
