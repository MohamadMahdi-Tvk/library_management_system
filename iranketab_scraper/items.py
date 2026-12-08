import scrapy


class CategoryItem(scrapy.Item):
    title = scrapy.Field()


class BookItem(scrapy.Item):
    title = scrapy.Field()
    url = scrapy.Field()
    category = scrapy.Field()
    author = scrapy.Field()
    author_url = scrapy.Field()
    author_bio = scrapy.Field()
    author_image = scrapy.Field()
    image = scrapy.Field()
    book_code = scrapy.Field()
    isbn = scrapy.Field()
    description = scrapy.Field()
    publication_year = scrapy.Field()
    pages = scrapy.Field()


class AuthorItem(scrapy.Item):
    full_name = scrapy.Field()
    url = scrapy.Field()
