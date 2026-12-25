# Pipeline

Overview of the project. Run the scripts from the project root, in this order.

| Step | What | Output | Details |
|---|---|---|---|
| 1 | `src/check_pdfs.py`: check that the PDFs contain text | printed to the terminal | [data.md](data.md) |
| 2 | `src/extract_pages.py`: extract the text of each page | `data/processed/pages.jsonl` | [data.md](data.md) |
| 3 | `src/sample_pages.py`: sample good pages | `eval/candidates.jsonl` | [eval_set.md](eval_set.md) |
| 4 | Draft questions, written by an AI (no script) | `eval/draft_questions.jsonl` | [eval_set.md](eval_set.md) |
| 5 | `src/evaluate_questions.py`: human review of the questions | `eval/questions.jsonl` | [eval_set.md](eval_set.md) |

These files are not steps, other code imports them:

- `src/tokenize_text.py`: splits text into tokens, see [retrieval.md](retrieval.md)
- `src/metrics.py`: the retrieval metric, see [metrics.md](metrics.md)
