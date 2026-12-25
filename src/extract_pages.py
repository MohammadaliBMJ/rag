import pypdf
from pathlib import Path
import json
import logging
import re

logger = logging.getLogger(__name__)


def extract_pages(pdf_path: Path) ->list[dict]:
    """Extract page text and metadata from a PDF.

    Args:
        pdf_path: Path to a PDF whose filename stem contains a document ID
            and language code separated by an underscore.

    Returns:
        A list of dictionaries, one per page. Each contains the document ID,
        lowercase language code, one-based page number, and extracted text.
    """
    pdf_file = pypdf.PdfReader(pdf_path)
    doc, lang = pdf_path.stem.split("_")

    page_list = []
    for page_number, page in enumerate(pdf_file.pages, start=1):
        page_list.append({
            "doc": doc,
            "lang": lang.lower(),
            "page": page_number,
            "text": page.extract_text()
        })

    return page_list


def join_broken_words(text: str) -> str:
    """Join words that the PDF splits at line ends.

    Removes the hyphen U+2010 and the line break after it, unless a page
    footer comes next. Normal hyphens ("-") are not changed.

    Args:
        text: Extracted text of one page.

    Returns:
        The text with split words joined.
    """
    footer = r"\s*(?:IndraDrive\b|\d+/\d+|DOK-INDRV|Bosch Rexroth AG)"
    text_fixed = re.sub(rf"\u2010\n(?!{footer})", "", text)

    return text_fixed


def main():
    """Extract pages from PDFs in data/raw and write them to JSONL.

    Creates data/processed if needed, then overwrites pages.jsonl with one
    JSON record per page from each PDF.
    """
    Path("data/processed").mkdir(parents=True, exist_ok=True)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

    with open("data/processed/pages.jsonl", "w", encoding="utf-8") as jsonl_file:
        for pdf_path in sorted(Path("data/raw").glob("*.pdf")):
            page_list = extract_pages(pdf_path)
            logger.info("%s: %d pages", pdf_path.name, len(page_list))

            for page in page_list:
                page["text"] = join_broken_words(page["text"])
                json.dump(page, jsonl_file, ensure_ascii=False)
                jsonl_file.write("\n")


if __name__ == "__main__": main()