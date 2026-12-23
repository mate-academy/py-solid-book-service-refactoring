from app.display import ConsoleDisplay, DisplayStrategy, ReverseDisplay
from app.models import Book
from app.printers import ConsolePrinter, PrinterStrategy, ReversePrinter
from app.serializers import JsonSerializer, SerializerStrategy, XmlSerializer

DISPLAY_STRATEGIES: dict[str, DisplayStrategy] = {
    "console": ConsoleDisplay(),
    "reverse": ReverseDisplay(),
}

PRINTER_STRATEGIES: dict[str, PrinterStrategy] = {
    "console": ConsolePrinter(),
    "reverse": ReversePrinter(),
}

SERIALIZER_STRATEGIES: dict[str, SerializerStrategy] = {
    "json": JsonSerializer(),
    "xml": XmlSerializer(),
}


def main(book: Book, commands: list[tuple[str, str]]) -> str | None:
    for cmd, method_type in commands:
        if cmd == "display":
            strategy = DISPLAY_STRATEGIES.get(method_type)
            if strategy is None:
                raise ValueError(f"Unknown display type: {method_type}")
            strategy.display(book)
        elif cmd == "print":
            printer = PRINTER_STRATEGIES.get(method_type)
            if printer is None:
                raise ValueError(f"Unknown print type: {method_type}")
            printer.print_book(book)
        elif cmd == "serialize":
            serializer = SERIALIZER_STRATEGIES.get(method_type)
            if serializer is None:
                raise ValueError(f"Unknown serialize type: {method_type}")
            return serializer.serialize(book)
        else:
            raise ValueError(f"Unknown command: {cmd}")
    return None


if __name__ == "__main__":
    sample_book = Book("Sample Book", "This is some sample content.")
    print(main(sample_book, [("display", "reverse"), ("serialize", "xml")]))
