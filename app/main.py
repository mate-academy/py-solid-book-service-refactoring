from app.dispatch import DISPLAY, PRINT, SERIALIZER
from app.models import Book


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
