from pathlib import Path
import json
import random
from collections import defaultdict
import logging

logger = logging.getLogger(__name__)


def load_pages(path: Path) -> list[dict]:
    """Load page records from a JSONL file.

    Args:
        path: Path to a JSONL file with one page record per line.

    Returns:
        A list of page record dictionaries.
    """
    pages = []
    with open(path, "r", encoding="utf-8") as pages_jsonl:
        for line in pages_jsonl:
            pages.append(json.loads(line))

    return pages


def is_good_page(page_record: dict, n_pages: int) -> bool:
    """Check whether a page is suitable for sampling.

    A page is rejected if it is in the first 15 pages or the last 10,
    has fewer than 600 characters, or more than 20% of its lines
    contain "...." (likely a table of contents).

    Args:
        page_record: Page record with "page" and "text" keys.
        n_pages: Total number of pages in the page's document.

    Returns:
        True if the page is good, otherwise False.
    """
    if page_record["page"] <= 15 or page_record["page"] > n_pages - 10:
        return False

    if len(page_record["text"]) < 600:
        return False

    total = len(page_record["text"].splitlines())
    contain_dot = 0
    for line in page_record["text"].splitlines():
        if "...." in line:
            contain_dot += 1

    if contain_dot/total > 0.2:
        return False

    return True


def sample_pages(pages: list[dict], n_sample: int, seed: int = 10) -> list[dict]:
    """Randomly sample good pages from each document.

    Args:
        pages: Page records from all documents.
        n_sample: Maximum number of pages to sample per document.
        seed: Random seed for reproducible sampling.

    Returns:
        The sampled page records of all documents.
    """
    doc_pages = defaultdict(list)
    for page in pages:
        doc_pages[page["doc"]].append(page)

    good_pages = defaultdict(list)
    for doc, pages_list in doc_pages.items():
        n_page = len(pages_list)
        for page in pages_list:
            if is_good_page(page, n_page):
                good_pages[doc].append(page)

    pages_sampled = []
    rng = random.Random(seed)
    for doc, pages_list in good_pages.items():
        sampled = rng.sample(pages_list, min(n_sample, len(pages_list)))
        pages_sampled.extend(sampled)
        logger.info("%s: %d good pages - %d pages sampled ", 
                    doc, len(good_pages[doc]), 
                    len(sampled))
        



    return pages_sampled


def main() -> None:
    """Sample pages from data/processed/pages.jsonl and save them.

    Writes the sampled pages to eval/candidates.jsonl.
    """
    ROOT = Path(__file__).resolve().parents[1]
    file_path = ROOT / "data" / "processed" / "pages.jsonl"
    pages = load_pages(file_path)
    
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    sampled_pages = sample_pages(pages, 10)

    sampled_file = ROOT / "eval" / "candidates.jsonl"
    sampled_file.parent.mkdir(parents=True, exist_ok=True)
    with open(sampled_file, "w", encoding="utf-8") as file:
        for page in sampled_pages:
            json.dump(page, file, ensure_ascii=False)
            file.write("\n")


if __name__ == "__main__": main()