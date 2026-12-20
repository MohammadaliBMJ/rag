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

## 5. `src/evaluate_questions.py`: human review

Goes through `eval/draft_questions.jsonl` in the terminal and shows each question with its answer and the page text. Skipped, verified and deleted records are not shown again. For each question you choose:
- `k`: keep (sets `verified` to `true`)
- `e`: edit the question, then keep it
- `d`: delete (sets `deleted` to `true`)
- `q`: quit

Progress is saved to the draft file after every question, so you can quit and continue later. All verified, non-deleted questions are written to `eval/questions.jsonl` with an `id`. The file is rebuilt on every run, and IDs are reassigned each time.

Review rules:
1. The answer is correct compared to the page text.
2. The question is clear without the page.
3. It does not reuse more than 4 words in a row from the page.

## 6. `src/metrics.py`: retrieval metric

Not a script: it provides `recall_at_k(retrieved, golden, k)`, the share of questions with at least one correct page in the top `k` results (0 to 1).

- `retrieved`: for each question, a ranked list of `(doc, page)` results
- `golden`: for each question, the set of correct `(doc, page)` pairs

It raises `ValueError` if the two inputs differ in length, are empty, or `k` is below 1.

Formula:

$$
\text{recall@}k = \frac{1}{N} \sum_{i=1}^{N} h_i
$$

$$
h_i =
\begin{cases}
1 & \text{if } \text{top}_k(R_i) \cap G_i \neq \emptyset \\
0 & \text{otherwise}
\end{cases}
$$

where $N$ is the number of questions, $R_i$ the retrieved pages and $G_i$ the correct pages of question $i$.
