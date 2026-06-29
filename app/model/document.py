from pydantic import BaseModel
from typing import List


class Section(BaseModel) :
    heading : str
    level : int
    content : List[str]

class Document(BaseModel) :
    title : str
    sections : List[Section]