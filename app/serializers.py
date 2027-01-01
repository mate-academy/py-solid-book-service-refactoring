import json
import xml.etree.ElementTree as eT
from abc import ABC, abstractmethod

from app.models import Book


class Serializer(ABC):
    @abstractmethod
    def serialize(self, book: Book) -> str:
        pass


class JSONSerializer(Serializer):
    def serialize(self, book: Book) -> str:
        return json.dumps({"title": book.title, "content": book.content})


class XMLSerializer(Serializer):
    def serialize(self, book: Book) -> str:
        root = eT.Element("book")
        title = eT.SubElement(root, "title")
        title.text = book.title
        content = eT.SubElement(root, "content")
        content.text = book.content
        return eT.tostring(root, encoding="unicode")
