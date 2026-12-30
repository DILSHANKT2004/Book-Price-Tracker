import requests
from bs4 import BeautifulSoup
from models import Book

class scraper:
    def fetch_books(self):
        books=[]

        for page in range(1,3):
            url=f"https://books.toscrape.com/catalogue/page-{page}.html"

            try:
                response=requests.get(url,timeout=10)
                response.raise_for_status()

            except requests.exceptions.RequestException as error:
                print(f"Could not load page {page}: {error}")
                return []

            soup=BeautifulSoup(response.content,"html.parser")
            articles=soup.select("article.product_pod")

            for article in articles:
                title=article.h3.a["title"]
                price_text=article.select_one(".price_color").get_text()
                price=float(price_text.replace("£","").strip())
                availability=article.select_one(".availability").get_text(strip=True)

                book=Book(title,price,availability)
                books.append(book)

        return books