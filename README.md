# Book Price Tracker

A menu-driven Python command-line tool that collects book details from
Books to Scrape, converts prices from GBP to LKR using a live exchange
rate, and saves the inventory between runs.

## Student Details

- Name: Tharuka Dilshan DSMP-10
## Features

- Scrape book titles, prices, and availability from two web pages.
- Convert GBP prices to LKR using a live exchange rate.
- Add, view, search, update, and delete books.
- Save and load the inventory using JSON.
- Export CSV and TXT reports with the total number of books, the
  cheapest and most expensive books, and the average price.

## Project Files

- `main.py` — Runs the menu.
- `models.py` — Defines the Book and Inventory classes and validates prices.
- `scraper.py` — Collects book details from the website.
- `currency.py` — Retrieves the GBP-to-LKR exchange rate.
- `storage.py` — Saves and loads books using JSON.
- `exporter.py` — Creates CSV and TXT summary reports.
- `requirements.txt` — Lists the Python packages needed to run the tool.

## Setup on Windows

Install Python 3, then open PowerShell in the project folder.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Run the Program

```powershell
.\.venv\Scripts\python.exe main.py
```

An internet connection is required to fetch books and retrieve the
live exchange rate. You can manage saved books without an internet
connection.

## Menu

```text
--- Book Price Tracker ---
1. Fetch books from website
2. View books
3. Search books
4. Add a book
5. Update book price
6. Delete a book
7. Convert prices to LKR
8. Export CSV report
9. Export TXT report
0. Save and exit
```

Choose `0` before closing the program to save your inventory.

## Sample Output

Example after adding two books and choosing option `9`:

```text
report.txt created.
```

Contents of `report.txt`:

```text
Total books | 2
Cheapest book | The Hobbit | 12.5
Most expensive book | Harry Potter | 18.0
Average price (GBP) | 15.25
```

## Generated Files

- `books.json` — Saved inventory.
- `report.csv` — CSV summary report.
- `report.txt` — TXT summary report.

## Data Sources

- Book data: https://books.toscrape.com/
- Exchange rates: https://open.er-api.com/v6/latest/GBP