import json
from xml.etree import ElementTree
from abc import ABC, abstractmethod
from collections.abc import Callable, Mapping


class Book:
    def __init__(self, title: str, content: str) -> None:
        self.title = title
        self.content = content


class BookDisplay(ABC):

    @abstractmethod
    def display(self, book: Book) -> None:
        pass


class ConsoleDisplay(BookDisplay):

    def display(self, book: Book) -> None:
        print(book.content)


class ReverseDisplay(BookDisplay):

    def display(self, book: Book) -> None:
        print(book.content[::-1])


class BookPrinter(ABC):

    @abstractmethod
    def print_book(self, book: Book) -> None:
        pass


class ConsolePrinter(BookPrinter):

    def print_book(self, book: Book) -> None:
        print(f"Printing the book: {book.title}...")
        print(book.content)


class ReversePrinter(BookPrinter):

    def print_book(self, book: Book) -> None:
        print(f"Printing the book in reverse: {book.title}...")
        print(book.content[::-1])


class BookSerializer(ABC):

    @abstractmethod
    def serialize(self, book: Book) -> str:
        pass


class JSONSerializer(BookSerializer):

    def serialize(self, book: Book) -> str:
        return json.dumps({
            "title": book.title,
            "content": book.content,
        })


class XMLSerializer(BookSerializer):

    def serialize(self, book: Book) -> str:
        root = ElementTree.Element("book")

        title = ElementTree.SubElement(root, "title")
        title.text = book.title

        content = ElementTree.SubElement(root, "content")
        content.text = book.content

        return ElementTree.tostring(root, encoding="unicode")


BookAction = Callable[[Book], None | str]
CommandRegistry = Mapping[str, Mapping[str, BookAction]]


def build_handlers() -> CommandRegistry:
    return {
        "display": {
            "console": ConsoleDisplay().display,
            "reverse": ReverseDisplay().display,
        },
        "print": {
            "console": ConsolePrinter().print_book,
            "reverse": ReversePrinter().print_book,
        },
        "serialize": {
            "json": JSONSerializer().serialize,
            "xml": XMLSerializer().serialize,
        },
    }


def main(
    book: Book,
    commands: list[tuple[str, str]],
    handlers: CommandRegistry | None = None,
) -> None | str:

    if handlers is None:
        handlers = build_handlers()

    for cmd, method_type in commands:
        methods = handlers.get(cmd)

        if methods is None:
            continue

        handler = methods.get(method_type)

        if handler is None:
            raise ValueError(f"Unknown {cmd} type: {method_type}")

        result = handler(book)

        if result is not None:
            return result

    return None


if __name__ == "__main__":
    sample_book = Book(
        "Sample Book",
        "This is some sample content.",
    )

    print(main(
        sample_book,
        [("display", "reverse"), ("serialize", "xml")],
    ))
