"""Document parsing and professional extraction tools for AYAT."""

from pathlib import Path
import pypdf

class DocumentParser:
    @staticmethod
    def extract_text_from_pdf(pdf_path: Path | str) -> str:
        path = Path(pdf_path)
        if not path.exists():
            raise FileNotFoundError(f"PDF file not found: {path}")
        reader = pypdf.PdfReader(str(path))
        texts = []
        for page in reader.pages:
            t = page.extract_text()
            if t:
                texts.append(t)
        return "\n".join(texts)
