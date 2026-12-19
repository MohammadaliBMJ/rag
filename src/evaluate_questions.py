import logging
from pathlib import Path
from sample_pages import load_pages
import json


logger = logging.getLogger(__name__)

ROOT = Path(__file__).resolve().parents[1]


def find_page_text(pages: list[dict], doc: str, page_n: int) -> str:
    """Find the text of one page.

    Args:
        pages: Page records loaded from pages.jsonl.
        doc: Document ID.
        page_n: One-based page number.

    Returns:
        The page text, or None if the page is not found.
    """
    for page in pages:
        if page["doc"] == doc and page["page"] == page_n:
            return page["text"]


def main() -> None:
    """Review the draft questions one by one in the terminal.

    Each question can be kept, edited or deleted. Progress is saved to
    draft_questions.jsonl, and the verified questions are written to
    questions.jsonl with an ID.
    """
    drafted_q_path = ROOT / "eval" / "draft_questions.jsonl"
    drafted_q = load_pages(drafted_q_path)

    pages_path = ROOT / "data" / "processed" / "pages.jsonl"
    pages = load_pages(pages_path)

    print("Evaluate each question and it's answer based on these rules: \n" \
        "1- The answer compared to the original page text should be correct. \n" \
        "2- The question is clear even without looking at the page content. \n" \
        "3- They don't reuse more than 4 words in a row from the original page. \n\n")
    page_texts = {}
    for question in drafted_q:
        if question.get("skipped") == True or question["verified"] == True or question.get("deleted") == True:
            continue
        for page_n in question["pages"]:
            page_texts[(question["doc"], page_n)] = find_page_text(pages, question["doc"], page_n)
        
            print(
                f"Doc: {question['doc']} - Lang: {question['lang']} - Page: {page_n}\n"
                f"Question:\n{question['question']}\n\n"
                f"Answer: {question['answer']}\n\n"
                f"Page text:\n{page_texts[(question['doc'], page_n)]}\n"
            )

            while True:
                user_choice = input("Enter: k=keep / e=edit question / d=delete / q=quit\n")

                if user_choice == "k":
                    question["verified"] = True
                    break
                elif user_choice == "e":
                    question["question"] = input("New question: ")
                    question["verified"] = True
                    break
                elif user_choice == "d":
                    question["deleted"] = True
                    break
                elif user_choice == "q":
                    break
                else:
                    print("Wrong input\n Enter: k=keep / e=edit question / d=delete / q=quit\n")
            if user_choice == "q":
                break

        with open (drafted_q_path, "w", encoding="utf-8") as draft_q_file:
            for q in drafted_q:
                json.dump(q, draft_q_file, ensure_ascii=False)
                draft_q_file.write("\n")

        if user_choice == "q":
            break

    final = [q for q in drafted_q if q.get("verified") and not q.get("deleted")]
    valid_q_path = ROOT / "eval" / "questions.jsonl"
    with open (valid_q_path, "w", encoding="utf-8") as valid_q_file:
        for i, q in enumerate(final, start=1):
            q["id"] = i
            json.dump(q, valid_q_file, ensure_ascii=False)
            valid_q_file.write("\n")


if __name__ == "__main__": main()