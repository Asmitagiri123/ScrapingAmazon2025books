import scrapy
from ..items import AmazonprojectItem


class AmazonSpiderSpider(scrapy.Spider):
    name = "amazon"
    page_number=2
    start_urls = [
        "https://www.amazon.com/s?k=new+release+books+2025&i=stripbooks-intl-ship&rh=n%3A283155%2Cp_n_publication_date%3A1250227011&dc&crid=2TNQL5NFG6DPA&qid=1769009071&rnid=1250225011&sprefix=books+re%2Cstripbooks-intl-ship%2C955&ref=sr_nr_p_n_publication_date_2&ds=v1%3AMIph6TN5E8KIxUCvQbcT5t3kv717jTj3IQqC9K1osRg"
    ]

    def parse(self, response):
        items=AmazonprojectItem()
        product_name=response.css('.a-size-medium span::text').extract()
        product_author=response.css('.puis-padding-right-small.s-title-instructions-style .a-size-base+ .a-size-base , .puis-padding-right-small.s-title-instructions-style .a-size-base.s-link-style').css('::text').extract()
        product_price = response.css(
            r'.puis-price-instructions-style .a-price-fraction, '
            r'.puis-price-instructions-style .a-price-whole, '
            r'.widgetId\=search-results_1 .a-spacing-mini + .a-spacing-mini .a-price-fraction, '
            r'.widgetId\=search-results_1 .a-spacing-mini + .a-spacing-mini .a-price-whole'
        ).css('::text').extract()
        product_imagelink=response.css('.s-image-fixed-height .s-image::attr(src)').extract()
        items['product_name']=product_name
        items['product_author']=product_author
        items['product_price']=product_price
        items['product_imagelink']=product_imagelink
        yield items
        next_page='https://www.amazon.com/s?k=new+release+books+2025&i=stripbooks-intl-ship&rh=n%3A283155%2Cp_n_publication_date%3A1250227011&dc&page='+str(AmazonSpiderSpider.page_number)+'&xpid=EGoZkzJBIiKnu&crid=2TNQL5NFG6DPA&qid=1769054585&rnid=1250225011&sprefix=books+re%2Cstripbooks-intl-ship%2C955&ref=sr_pg_1'
        if AmazonSpiderSpider.page_number<= 13:
            AmazonSpiderSpider.page_number+=1
            yield response.follow(next_page, callback=self.parse)
