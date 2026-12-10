from app.book import Book
from app.protocols import DisplayProtocol


class ConsoleDisplay:
    def display(self, book: Book) -> None:
        print(book.content)


class ReverseDisplay:
    def display(self, book: Book) -> None:
        print(book.content[::-1])


class BookDisplay:
    def __init__(self, displays: dict[str, DisplayProtocol]) -> None:
        self.displays = displays

    def display(self, book: Book, display_type: str) -> None:
        if display_type in self.displays:
            self.displays[display_type].display(book)
        else:
            raise ValueError(f"Unknown display type: {display_type}")
