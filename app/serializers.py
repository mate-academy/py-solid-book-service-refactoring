import json
import xml.etree.ElementTree as ElementTree

from app.book import Book
from app.protocols import SerializerProtocol


class JsonSerialize:
    def serializer(self, book: Book) -> str:
        return json.dumps({
            "title": book.title,
            "content": book.content
        })


class XmlSerialize:
    def serializer(self, book: Book) -> str:
        root = ElementTree.Element("book")
        title = ElementTree.SubElement(root, "title")
        title.text = book.title
        content = ElementTree.SubElement(root, "content")
        content.text = book.content
        return ElementTree.tostring(root, encoding="unicode")


class BookSerialize:
    def __init__(
        self, serializers: dict[str, SerializerProtocol]
    ) -> None:
        self.serializers = serializers

    def serialize(self, book: Book, serialize_type: str) -> str:
        if serialize_type in self.serializers:
            return self.serializers[serialize_type].serializer(book)
        raise ValueError(f"Unknown serialize type: {serialize_type}")
