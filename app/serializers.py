import json
import xml.etree.ElementTree as ElementTree
from typing import Protocol

from app.models import Book


class SerializerStrategy(Protocol):
    def serialize(self, book: Book) -> str:
        ...


class JsonSerializer:
    def serialize(self, book: Book) -> str:
        return json.dumps({"title": book.title, "content": book.content})


class XmlSerializer:
    def serialize(self, book: Book) -> str:
        root = ElementTree.Element("book")
        title = ElementTree.SubElement(root, "title")
        title.text = book.title
        content = ElementTree.SubElement(root, "content")
        content.text = book.content
        return ElementTree.tostring(root, encoding="unicode")
