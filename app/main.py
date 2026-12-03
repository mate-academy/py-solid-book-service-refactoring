from app.book import Book
from app.displayers import (
    BookDisplayer,
    ConsoleBookDisplayer,
    ReverseBookDisplayer,
)
from app.printers import (
    BookPrinter,
    ConsoleBookPrinter,
    ReverseBookPrinter,
)
from app.serializers import (
    BookSerializer,
    JsonBookSerializer,
    XmlBookSerializer,
)

DISPLAYERS: dict[str, BookDisplayer] = {
    "console": ConsoleBookDisplayer(),
    "reverse": ReverseBookDisplayer(),
}

PRINTERS: dict[str, BookPrinter] = {
    "console": ConsoleBookPrinter(),
    "reverse": ReverseBookPrinter(),
}

SERIALIZERS: dict[str, BookSerializer] = {
    "json": JsonBookSerializer(),
    "xml": XmlBookSerializer(),
}


def main(book: Book, commands: list[tuple[str, str]]) -> None | str:
    for cmd, method_type in commands:
        if cmd == "display":
            if method_type not in DISPLAYERS:
                raise ValueError(f"Unknown display type: {method_type}")
            DISPLAYERS[method_type].display(book)
        elif cmd == "print":
            if method_type not in PRINTERS:
                raise ValueError(f"Unknown print type: {method_type}")
            PRINTERS[method_type].print_book(book)
        elif cmd == "serialize":
            if method_type not in SERIALIZERS:
                raise ValueError(f"Unknown serialize type: {method_type}")
            return SERIALIZERS[method_type].serialize(book)
    return None


if __name__ == "__main__":
    sample_book = Book("Sample Book", "This is some sample content.")
    print(main(sample_book, [("display", "reverse"), ("serialize", "xml")]))
