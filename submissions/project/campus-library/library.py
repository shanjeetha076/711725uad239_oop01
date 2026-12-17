
from errors import LibraryError
from errors import NotAvailableError
from errors import LimitReachedError
from loan import Loan


class Library:
    def __init__(self, name):
        self.name = name
        self._items = []

    def add(self, item):
        self._items.append(item)

    def find(self, title):
        for item in self._items:
            if item.title == title:
                return item
        return None

    def lend(self, title, member):

        # Check whether the book exists
        item = self.find(title)

        if item is None:
            raise LibraryError(f"No book called {title}")

        # Check member borrowing limit
        if not member.can_borrow():
            raise LimitReachedError(
                f"{member.name} has reached the limit of {member.limit}"
            )

        # Check book availability
        if not item.borrow():
            raise NotAvailableError(
                f"{title} is not available"
            )

        # Record the borrowed book
        member.record(item)

        # Return loan details
        return Loan(title, member.name, item.loan_days())

    def report(self):
        for item in self._items:
            print(item.describe(), "-", item.loan_days(), "days")

    def __len__(self):
        return len(self._items)

    def __contains__(self, item):
        return item in self._items

    def __iter__(self):
        return iter(self._items)

