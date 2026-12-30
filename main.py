from models import Book, Inventory
from scraper import scraper
from currency import get_gbp_to_lkr_rate
from storage import save_books, load_books
from exporter import CsvExporter, TextExporter

inventory = Inventory()

# Load previously saved books
for book in load_books():
    inventory.add_book(book)

while True:
    print("\n--- Book Price Tracker ---")
    print("1. Fetch books from website")
    print("2. View books")
    print("3. Search books")
    print("4. Add a book")
    print("5. Update book price")
    print("6. Delete a book")
    print("7. Convert prices to LKR")
    print("8. Export CSV report")
    print("9. Export TXT report")
    print("0. Save and exit")

    choice = input("Enter your choice: ")

    try:
        if choice == "1":
            scraper = scraper()
            books = scraper.fetch_books()

            for book in books:
                if book not in inventory.books:
                    inventory.add_book(book)

            print("Total books in inventory:", len(inventory))

        elif choice == "2":
            if len(inventory) == 0:
                print("No books in the inventory.")

            for book in inventory.view_books():
                print(book)

        elif choice == "3":
            title = input("Enter book title: ")
            results = inventory.search_book(title)

            if not results:
                print("Book not found.")

            for book in results:
                print(book)

        elif choice == "4":
            title = input("Enter book title: ")
            price = float(input("Enter price in GBP: "))
            availability = input("Enter availability: ")

            book = Book(title, price, availability)
            inventory.add_book(book)
            print("Book added.")

        elif choice == "5":
            title = input("Enter the exact book title: ")
            price = float(input("Enter new price in GBP: "))

            if inventory.update_price(title, price):
                print("Price updated.")
            else:
                print("Book not found.")

        elif choice == "6":
            title = input("Enter the exact book title: ")

            if inventory.delete_book(title):
                print("Book deleted.")
            else:
                print("Book not found.")

        elif choice == "7":
            rate = get_gbp_to_lkr_rate()

            if rate is None:
                print("Conversion unavailable. Try again later.")
            else:
                print(f"1 GBP = {rate:.2f} LKR")

                for book in inventory.view_books():
                    price_lkr = book.price * rate
                    print(f"{book.title} | LKR {price_lkr:.2f}")

        elif choice == "8":
            exporter = CsvExporter()
            exporter.export(inventory.view_books())
            print("report.csv created.")

        elif choice == "9":
            exporter = TextExporter()
            exporter.export(inventory.view_books())
            print("report.txt created.")

        elif choice == "0":
            save_books(inventory.view_books())
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Enter a number from 0 to 9.")

    except ValueError as error:
        print("Error:", error)