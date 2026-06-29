from pathlib import Path
from app.parser.DocxParser import DocxParser
from app.parser.PptParser import PptParser
from app.parser.PDFParser import PDFParser

class ParserFactory : 
    _parsers = {
        ".pdf" : PDFParser,
        ".docx" : DocxParser,
        "pptx" : PptParser
    }

    @classmethod
    def get_parser(cls, filename : str) :
        extension = Path(filename).suffix.lower()

        paser_class = cls._parsers.get(extension)

        if not paser_class : 
            raise ValueError(f"No parser found for the extension `{extension}`")
        
        return paser_class()
