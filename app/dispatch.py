from app.display import DisplayConsole, DisplayReverse
from app.printers import PrinterConsole, PrinterReverse
from app.serializers import JSONSerializer, XMLSerializer

DISPLAY = {"console": DisplayConsole, "reverse": DisplayReverse}
PRINT = {"console": PrinterConsole, "reverse": PrinterReverse}
SERIALIZER = {"json": JSONSerializer, "xml": XMLSerializer}
