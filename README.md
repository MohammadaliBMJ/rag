# rag

A retrieval-augmented generation (RAG) project over Bosch Rexroth IndraDrive manuals in English and German. The goal is to answer questions about the manuals and point to the page the answer comes from.

**Status:** work in progress. Text extraction, the evaluation set and the retrieval metric are done. Retrieval is next.

## Setup

Requires Python 3.10 or newer.

```bash
pip install pypdf pytest
```

The PDFs are not included in the repository. Put them in `data/raw/`, named `<doc>_<lang>.pdf`, for example `R911318790_EN.pdf`.

## Usage

Run everything from the project root:

```bash
python src/check_pdfs.py          # check that the PDFs contain text
python src/extract_pages.py       # extract the text of each page
python src/sample_pages.py        # sample pages for the evaluation set
python src/evaluate_questions.py  # review the draft questions
```

The draft questions for the last step are not created by a script, see [docs/eval_set.md](docs/eval_set.md). The reviewed questions are already in `eval/questions.jsonl`.

Run the tests:

```bash
python -m pytest
```

## Structure

```
data/    PDFs and extracted text (not in git)
docs/    documentation
eval/    evaluation questions
src/     source code
tests/   tests
```

## Documentation

- [Pipeline](docs/pipeline.md): overview of all steps
- [Data extraction](docs/data.md): from PDFs to page records
- [Evaluation set](docs/eval_set.md): how the test questions are made
- [Retrieval](docs/retrieval.md): how pages are searched
- [Metrics](docs/metrics.md): how retrieval is measured
