import json
import xml.etree.ElementTree as ElementTree
from abc import ABC, abstractmethod


class Book:
    def __init__(self, title: str, content: str) -> None:
        self.title = title
        self.content = content


class DisplayClass(ABC):
    @abstractmethod
    def display(self, book: Book) -> None:
        pass


class Console(DisplayClass):
    def display(self, book: Book) -> None:
        print(book.content)


class Reverse(DisplayClass):
    def display(self, book: Book) -> None:
        print(book.content[::-1])


class PrintClass(ABC):
    @abstractmethod
    def print_type(self, book: Book) -> None:
        pass


class ConsolePrint(PrintClass):
    def print_type(self, book: Book) -> None:
        print(f"Printing the book: {book.title}...")
        print(book.content)


class ReversePrint(PrintClass):
    def print_type(self, book: Book) -> None:
        print(f"Printing the book in reverse: {book.title}...")
        print(book.content[::-1])


class SerializerClass(ABC):

    @abstractmethod
    def serialize(self, book: Book) -> str:
        pass


class XmlSerializer(SerializerClass):
    def serialize(self, book: Book) -> str:
        root = ElementTree.Element("book")
        title = ElementTree.SubElement(root, "title")
        title.text = book.title
        content = ElementTree.SubElement(root, "content")
        content.text = book.content
        return ElementTree.tostring(root, encoding="unicode")


class JsonSerializer(SerializerClass):
    def serialize(self, book: Book) -> str:
        return json.dumps({"title": book.title, "content": book.content})


Serializer: dict[str, type[SerializerClass]] = {
    "json": JsonSerializer,
    "xml": XmlSerializer,
}

Display: dict[str, type[DisplayClass]] = {
    "console": Console,
    "reverse": Reverse,
}

Print: dict[str, type[PrintClass]] = {
    "console": ConsolePrint,
    "reverse": ReversePrint,
}


def work_display(method_type: str, book: Book) -> None:
    display_class = Display[method_type]
    result = display_class()
    result.display(book)


def work_print(method_type: str, book: Book) -> None:
    print_class = Print[method_type]
    result = print_class()
    result.print_type(book)


def work_serialize(method_type: str, book: Book) -> str:
    serialization_class = Serializer[method_type]
    result_serialize = serialization_class()

    return result_serialize.serialize(book)


interfaces = {
    "display": work_display,
    "print": work_print,
    "serialize": work_serialize,
}


def main(book: Book, commands: list[tuple[str, str]]) -> None | str:
    for cmd, method_type in commands:
        try:
            result = interfaces[cmd](method_type, book)
        except KeyError:
            raise ValueError(f"Unknown {cmd} type: {method_type}")
    return result


if __name__ == "__main__":
    sample_book = Book("Sample Book", "This is some sample content.")
    print(main(sample_book, [("display", "reverse"), ("serialize", "xml")]))
