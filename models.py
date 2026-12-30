class Book:
    def __init__(self,title,price,availability):
        self.title=title
        self.price=price
        self.availability=availability

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value <0:
            raise ValueError("Price can't be negative")
        self._price=value

    def __str__(self):
        return f"{self.title} | £{self.price:.2f} | {self.availability} "

    def __eq__(self, other):
        if not isinstance(other,Book):
            return NotImplemented
        return self.title==other.title


class Inventory:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def view_books(self):
        return self.books

    def search_book(self, title):
        results = []

        for book in self.books:
            if title.lower() in book.title.lower():
                results.append(book)

        return results

    def update_price(self, title, new_price):
        for book in self.books:
            if book.title.lower() == title.lower():
                book.price = new_price
                return True

        return False

    def delete_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                self.books.remove(book)
                return True

        return False

    def __len__(self):
        return len(self.books)

class InvalidPriceError(ValueError):
    pass