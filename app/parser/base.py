from abc import ABC, abstractmethod
from app.model.document import Document

class BaseParser(ABC) :

    @abstractmethod
    def parse(self, file_path : str) -> Document : 
        pass
    