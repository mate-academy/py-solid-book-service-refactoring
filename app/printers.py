from app.book import Book
from app.protocols import PrinterProtocol


class ConsolePrinter:
    def print_book(self, book: Book) -> None:
        print(f"Printing the book: {book.title}...")
        print(book.content)


class ReversePrinter:
    def print_book(self, book: Book) -> None:
        print(f"Printing the book in reverse: {book.title}...")
        print(book.content[::-1])


class BookPrinter:
    def __init__(self, print_types: dict[str, PrinterProtocol]) -> None:
        self.print_types = print_types

    def print_book(self, book: Book, print_type: str) -> None:
        if print_type in self.print_types:
            self.print_types[print_type].print_book(book)
        else:
            raise ValueError(f"Unknown print type: {print_type}")
