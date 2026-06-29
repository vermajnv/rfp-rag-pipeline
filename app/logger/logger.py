from pathlib import Path
import json

class JsonExporter:

    @staticmethod
    def save(docling_document, output_file: Path):

        output_file.parent.mkdir(parents=True, exist_ok=True)

        with output_file.open(
            "w",
            encoding="utf-8",
        ) as file:

            json.dump(
                docling_document.export_to_dict(),
                file,
                indent=2,
                ensure_ascii=False,
            )