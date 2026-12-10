from typing import Protocol

from app.book import Book


class DisplayProtocol(Protocol):
    def display(self, book: Book) -> None:
        ...


class PrinterProtocol(Protocol):
    def print_book(self, book: Book) -> None:
        ...


class SerializerProtocol(Protocol):
    def serializer(self, book: Book) -> str:
        ...
