
from book import Book


class EBook(Book):
    def __init__(self, title, author, size_mb):
        super().__init__(title, author, copies=1)
        self.size_mb = size_mb

    def loan_days(self):
        return 7

    def describe(self):
        return f"{self.title} by {self.author} ({self.size_mb} MB)"
