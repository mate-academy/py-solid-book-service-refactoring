import json
from xml.etree import ElementTree
from abc import ABC, abstractmethod
from typing import Callable


class Book:
    def __init__(self, title: str, content: str) -> None:
        self.title = title
        self.content = content


class Displayer(ABC):
    @abstractmethod
    def display(self, book: Book) -> None:
        pass


class ConsoleDisplayer(Displayer):
    def display(self, book: Book) -> None:
        print(book.content)


class ReverseDisplayer(Displayer):
    def display(self, book: Book) -> None:
        print(book.content[::-1])


class Printer(ABC):
    @abstractmethod
    def print_book(self, book: Book) -> None:
        pass


class ConsolePrinter(Printer):
    def print_book(self, book: Book) -> None:
        print(f"Printing the book: {book.title}...")
        print(book.content)


class ReversePrinter(Printer):
    def print_book(self, book: Book) -> None:
        print(f"Printing the book in reverse: {book.title}...")
        print(book.content[::-1])


class Serializer(ABC):
    @abstractmethod
    def serialize(self, book: Book) -> str:
        pass


class JsonSerializer(Serializer):
    def serialize(self, book: Book) -> str:
        return json.dumps({"title": book.title, "content": book.content})


class XmlSerializer(Serializer):
    def serialize(self, book: Book) -> str:
        root = ElementTree.Element("book")
        ElementTree.SubElement(root, "title").text = book.title
        ElementTree.SubElement(root, "content").text = book.content
        return ElementTree.tostring(root, encoding="unicode")


DISPLAYERS: dict[str, Displayer] = {
    "console": ConsoleDisplayer(),
    "reverse": ReverseDisplayer(),
}
PRINTERS: dict[str, Printer] = {
    "console": ConsolePrinter(),
    "reverse": ReversePrinter(),
}
SERIALIZERS: dict[str, Serializer] = {
    "json": JsonSerializer(),
    "xml": XmlSerializer(),
}


def get_strategy(registry: dict, kind: str, method_type: str) -> object:
    try:
        return registry[method_type]
    except KeyError:
        raise ValueError(f"Unknown {kind} type: {method_type}") from None


def display(book: Book, method_type: str) -> None:
    get_strategy(DISPLAYERS, "display", method_type).display(book)


def print_book(book: Book, method_type: str) -> None:
    get_strategy(PRINTERS, "print", method_type).print_book(book)


def serialize(book: Book, method_type: str) -> str:
    return get_strategy(SERIALIZERS, "serialize", method_type).serialize(book)


COMMANDS: dict[str, Callable[[Book, str], None | str]] = {
    "display": display,
    "print": print_book,
    "serialize": serialize,
}


def main(book: Book, commands: list[tuple[str, str]]) -> None | str:
    for cmd, method_type in commands:
        handler = COMMANDS.get(cmd)
        if handler is None:
            continue
        result = handler(book, method_type)
        if result is not None:
            return result
    return None


if __name__ == "__main__":
    sample_book = Book("Sample Book", "This is some sample content.")
    print(main(sample_book, [("display", "reverse"), ("serialize", "xml")]))
