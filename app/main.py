from app.book import Book
from app.displays import BookDisplay, ConsoleDisplay, ReverseDisplay
from app.printers import BookPrinter, ConsolePrinter, ReversePrinter
from app.serializers import BookSerializer, JsonSerializer, XmlSerializer


def main(book: Book, commands: list[tuple[str, str]]) -> None | str:
    display = BookDisplay({
        "console": ConsoleDisplay(),
        "reverse": ReverseDisplay(),
    })

    printer = BookPrinter({
        "console": ConsolePrinter(),
        "reverse": ReversePrinter(),
    })

    serializer = BookSerializer({
        "json": JsonSerializer(),
        "xml": XmlSerializer(),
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
    print(main(sample_book, [
        ("display", "reverse"),
        ("serialize", "xml"),
    ]))
