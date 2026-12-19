# Pipeline

Run the scripts from the project root, in this order.

## 1. `src/check_pdfs.py`: sanity check

Reads every PDF in `data/raw/` and prints its file name, page count, and the number of characters in its first pages. A very low count means the PDF is probably scanned images with no extractable text.

## 2. `src/extract_pages.py`: extract text

Reads every PDF in `data/raw/` (named `<doc>_<lang>.pdf`) and writes one JSON record per page to `data/processed/pages.jsonl`:

```json
{"doc": "...", "lang": "en", "page": 1, "text": "..."}
```

`page` starts at 1. The file is overwritten on each run.

## 3. `src/sample_pages.py`: sample candidate pages

Loads `data/processed/pages.jsonl`, keeps only good pages, and randomly picks up to 10 per document (fixed seed, so the result is reproducible). Writes them to `eval/candidates.jsonl`.

A page is **not good** if:
- it is in the first 15 pages or the last 10 pages of its document
- its text is shorter than 600 characters
- more than 20% of its lines contain `....` (likely a table of contents)

## 4. Draft questions: `eval/draft_questions.jsonl`

For each page in `eval/candidates.jsonl`, one question and a short answer (max 25 words) were written by an AI. A human then checks them (`verified` is set to `true` once checked).

Language follows the record (`en` or `de`). Pages with only figures or number tables are marked `"skipped": true`, with `question` and `answer` set to `null`.

```json
{"lang": "en", "question": "...", "doc": "R911318790", "pages": [33], "answer": "...", "verified": false}
```
