from app.book import Book
from app.display import BookDisplay, ConsoleDisplay, ReverseDisplay
from app.printers import BookPrinter, ConsolePrinter, ReversePrinter
from app.serializers import BookSerializer, JsonSerializer, XmlSerializer

DISPLAYS: dict[str, BookDisplay] = {
    "console": ConsoleDisplay(),
    "reverse": ReverseDisplay(),
}
PRINTERS: dict[str, BookPrinter] = {
    "console": ConsolePrinter(),
    "reverse": ReversePrinter(),
}
SERIALIZERS: dict[str, BookSerializer] = {
    "json": JsonSerializer(),
    "xml": XmlSerializer(),
}


def display_book(book: Book, display_type: str) -> None:
    if display_type not in DISPLAYS:
        raise ValueError(f"Unknown display type: {display_type}")
    DISPLAYS[display_type].display(book)


def print_book(book: Book, print_type: str) -> None:
    if print_type not in PRINTERS:
        raise ValueError(f"Unknown print type: {print_type}")
    PRINTERS[print_type].print_book(book)


def serialize_book(book: Book, serialize_type: str) -> str:
    if serialize_type not in SERIALIZERS:
        raise ValueError(f"Unknown serialize type: {serialize_type}")
    return SERIALIZERS[serialize_type].serialize(book)


def main(book: Book, commands: list[tuple[str, str]]) -> None | str:
    for cmd, method_type in commands:
        if cmd == "display":
            display_book(book, method_type)
        elif cmd == "print":
            print_book(book, method_type)
        elif cmd == "serialize":
            return serialize_book(book, method_type)


if __name__ == "__main__":
    sample_book = Book("Sample Book", "This is some sample content.")
    print(main(sample_book, [("display", "reverse"), ("serialize", "xml")]))
