import csv

class Exporter:
    def get_summary(self,books):
        if len(books)==0:
            raise ValueError("There are no books to export")

        cheapest=min(books,key=lambda book:book.price)
        most_expensive=max(books,key=lambda book:book.price)
        average=sum(book.price for book in books)/len(books)

        return [
            ["Total books",len(books)],
            ["Cheapest book",cheapest.title,cheapest.price],
            ["Most expensive book",most_expensive.title,most_expensive.price],
            ["Average price",round(average,2)]
        ]

    def export(self,books):
        raise NotImplementedError("Choose a report format.")

class CsvExporter(Exporter):
    def export(self,books):
        summary=self.get_summary(books)

        with open("report.csv","w",newline="",encoding="utf-8") as file:
            writer=csv.writer(file)
            writer.writerows(summary)

class TextExporter(Exporter):
    def export(self,books):
        summary=self.get_summary(books)

        with open("report.txt","w",encoding="utf-8") as file:
            for row in summary:
                file.write("|".join(str(value) for value in row) + "\n")