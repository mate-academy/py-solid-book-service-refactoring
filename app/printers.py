from typing import Protocol

from app.models import Book


class PrinterStrategy(Protocol):
    def print_book(self, book: Book) -> None:
        ...


class ConsolePrinter:
    def print_book(self, book: Book) -> None:
        print(f"Printing the book: {book.title}...")
        print(book.content)


class ReversePrinter:
    def print_book(self, book: Book) -> None:
        print(f"Printing the book in reverse: {book.title}...")
        print(book.content[::-1])
