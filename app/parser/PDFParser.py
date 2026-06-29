from app.parser.base import BaseParser
from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions

from app.logger.logger import JsonExporter
from app.model.document import Document, Section
from pathlib import Path
from app.services.pdfSplitter import PdfSplitter
import time

class PDFParser(BaseParser) : 
    def __init__(self):
        self.piplineOptions = PdfPipelineOptions(
            do_ocr=False,
            do_table_structure=True
        )
        self.converter = DocumentConverter(
            format_options={
                InputFormat.PDF : PdfFormatOption(
                    pipeline_options=self.piplineOptions
                )
            }
        )
    def parse(self, file_path):
        markdown_doc = []
        for splited_pdf_path in PdfSplitter.split_pdf(file_path=file_path, pages_per_batch=20) :
           
            start = time.perf_counter()
            parsed_result = self.converter.convert(splited_pdf_path) # Parsing
            print(f"Docling Parsing: {time.perf_counter() - start:.2f}s")
            
            doc = parsed_result.document

            start = time.perf_counter()
            markdown_doc.append(doc.export_to_markdown())
            print(f"Convert markdown: {time.perf_counter() - start:.2f}s")

            JsonExporter.save(
                doc,
                Path("output")
                / Path(file_path).stem
                / "parser.json",
            )

        merged_markdown = "\n\n".join(markdown_doc)

        section = Section(
            heading = "Document",
            level = 1,
            content = [merged_markdown]
        )

        return Document(
            title = Path(file_path).name,
            sections = [section]
        )
    