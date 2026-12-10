import json
import xml.etree.ElementTree as ElementTree
from typing import Protocol


class Book:
    def __init__(self, title: str, content: str) -> None:
        self.title = title
        self.content = content


class DisplayProtocol(Protocol):
    def display(self, book: Book) -> None:
        ...


class PrinterProtocol(Protocol):
    def print_book(self, book: Book) -> None:
        ...


class SerializerProtocol(Protocol):
    def serializer(self, book: Book) -> str:
        ...


class DisplayConsole:
    def display(self, book: Book) -> None:
        print(book.content)


class DisplayReverse:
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


class BookConsole:
    def print_book(self, book: Book) -> None:
        print(f"Printing the book: {book.title}...")
        print(book.content)


class BookReverse:
    def print_book(self, book: Book) -> None:
        print(f"Printing the book in reverse: {book.title}...")
        print(book.content[::-1])


class BookPrintBook:
    def __init__(self, print_types: dict[str, PrinterProtocol]) -> None:
        self.print_types = print_types

    def print_book(self, book: Book, print_type: str) -> None:
        if print_type in self.print_types:
            self.print_types[print_type].print_book(book)
        else:
            raise ValueError(f"Unknown print type: {print_type}")


class JsonSerialize:
    def serializer(self, book: Book) -> str:
        return json.dumps({"title": book.title, "content": book.content})


class XmlSerialize:
    def serializer(self, book: Book) -> str:
        root = ElementTree.Element("book")
        title = ElementTree.SubElement(root, "title")
        title.text = book.title
        content = ElementTree.SubElement(root, "content")
        content.text = book.content
        return ElementTree.tostring(root, encoding="unicode")


class BookSerialize:
    def __init__(self, serializers: dict[str, SerializerProtocol]) -> None:
        self.serializers = serializers

    def serialize(self, book: Book, serialize_type: str) -> str:
        if serialize_type in self.serializers:
            return self.serializers[serialize_type].serializer(book)
        raise ValueError(f"Unknown serialize type: {serialize_type}")


def main(book: Book, commands: list[tuple[str, str]]) -> None | str:
    display = BookDisplay({
        "console": DisplayConsole(),
        "reverse": DisplayReverse(),
    })

    printer = BookPrintBook({
        "console": BookConsole(),
        "reverse": BookReverse(),
    })

    serializer = BookSerialize({
        "json": JsonSerialize(),
        "xml": XmlSerialize(),
    })

    for cmd, method_type in commands:
        if cmd == "display":
            display.display(book, method_type)
        elif cmd == "print":
            printer.print_book(book, method_type)
        elif cmd == "serialize":
            return serializer.serialize(book, method_type)


if __name__ == "__main__":
    sample_book = Book("Sample Book", "This is some sample content.")
    print(main(sample_book, [("display", "reverse"), ("serialize", "xml")]))
