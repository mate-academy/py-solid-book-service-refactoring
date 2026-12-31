from abc import ABC, abstractmethod

from app.models import Book


class Display(ABC):
    @abstractmethod
    def display(self, book: Book) -> str:
        pass


class DisplayConsole(Display):
    def display(self, book: Book) -> str:
        print(book.content)


class DisplayReverse(Display):
    def display(self, book: Book) -> str:
        print(book.content[::-1])
