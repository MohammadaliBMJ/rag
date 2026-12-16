from pathlib import Path
import pypdf


def check_pdf(path: Path) -> dict:
    """Summarize the basic contents of a PDF file.

    Args:
        path (Path): Path to the PDF file.

    Returns:
        dict: File name, page count, and character count for the first ten pages.
    """
    pdf_file = pypdf.PdfReader(path)
    page_n = len(pdf_file.pages)

    chars_first_10 = 0
    for i in range(min(10, page_n)-1):
        chars_first_10 += len(pdf_file.pages[i].extract_text())

    return {"file": path.name, "pages": page_n, "chars_first_10": chars_first_10}

def main() -> None:
    for path in Path(("data/raw")).glob("*.pdf"):
        print(check_pdf(path))

if __name__ == "__main__":
    main()


