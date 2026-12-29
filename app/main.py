import json
import xml.etree.ElementTree as ET
from abc import ABC, abstractmethod


class Book:
    def __init__(self, title: str, content: str):
        self.title = title
        self.content = content

class Display(ABC):
    @abstractmethod
    def display(self, method_type: str):
        pass


class DisplayConsole(Display):
    def display(self, book: Book):
        print(book.content)


class DisplayReverse(Display):
    def display(self, book: Book):
        print(book.content[::-1])


class Printer(ABC):
    @abstractmethod
    def print_book(self, book: Book):
        pass


class PrinterConsole(Printer):
    def print_book(self, book: Book):
        print(f"Printing the book: {book.title}...")
        print(book.content)


class PrinterReverse(Printer):
    def print_book(self, book: Book):
        print(f"Printing the book in reverse: {book.title}...")
        print(book.content[::-1])


class Serializer(ABC):
    @abstractmethod
    def serialize(self, book: Book):
        pass


class JSONSerializer(Serializer):
    def serialize(self, book: Book):
        return json.dumps({"title": book.title, "content": book.content})


class XMLSerializer(Serializer):
    def serialize(self, book: Book):
        root = ET.Element("book")
        title = ET.SubElement(root, "title")
        title.text = book.title
        content = ET.SubElement(root, "content")
        content.text = book.content
        return ET.tostring(root, encoding="unicode")


DISPLAY = {"console": DisplayConsole, "reverse": DisplayReverse}
PRINT = {"console": PrinterConsole, "reverse": PrinterReverse}
SERIALIZER = {"json": JSONSerializer, "xml": XMLSerializer}

def main(book: Book, commands: list[tuple[str, str]]) -> None | str:
    for cmd, method_type in commands:
        if cmd == "display":
            DISPLAY[method_type]().display(book)
        elif cmd == "print":
            PRINT[method_type]().print_book(book)
        elif cmd == "serialize":
            return SERIALIZER[method_type]().serialize(book)


if __name__ == "__main__":
    sample_book = Book("Sample Book", "This is some sample content.")
    print(main(sample_book, [("display", "reverse"), ("serialize", "xml")]))
