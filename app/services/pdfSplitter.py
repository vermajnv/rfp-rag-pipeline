import pymupdf
from pathlib import Path
import time

class PdfSplitter() :
    @staticmethod
    def split_pdf(file_path : str, pages_per_batch = 50) :
        doc = pymupdf.open(file_path)
        output_files = []
        print (f"page count : {doc.page_count}")
        output_dir = Path("output") / Path(file_path).stem
        chunk_dir = output_dir / "chunks"
        chunk_dir.mkdir(parents=True, exist_ok=True)
        chunk = 1
        start = time.perf_counter()

        end = min(start + pages_per_batch, doc.page_count)
        for start in range (0, len(doc), pages_per_batch) :

            new_doc = pymupdf.open()

            new_doc.insert_pdf(
                doc,
                from_page=start,
                to_page=end - 1
            )
            
            chunk_file = chunk_dir / f"chunk_{chunk:04d}.pdf"
            new_doc.save(chunk_file)
            new_doc.close()
            output_files.append(chunk_file)
            chunk += 1

        doc.close()
        print(f"Split PDF: {time.perf_counter() - start:.2f}s")
        return output_files

