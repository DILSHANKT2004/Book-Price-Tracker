import json
from models import Book

def save_books(books):
    data=[]

    for book in books:
        book_data={
            "title":book.title,
            "price":book.price,
            "availability":book.availability
        }

        data.append(book_data)

    with open("books.json","w") as file:
        json.dump(data,file,indent=4)

    print("Books saved successfully")

def load_books():
    books=[]

    try:
        with open("books.json","r") as file:
            data=json.load(file)
            
            for item in data:
                book=Book(
                    item["title"],
                    item["price"],
                    item["availability"]
                )

                books.append(book)

    except FileNotFoundError:
        print("No saved books found")

    return books