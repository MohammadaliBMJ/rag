# Data extraction

From the raw PDFs to one text record per page.

## `src/check_pdfs.py`: sanity check

Reads every PDF in `data/raw/` and prints its file name, page count, and the number of characters in its first pages. A very low count means the PDF is probably scanned images with no extractable text.

## `src/extract_pages.py`: extract text

Reads every PDF in `data/raw/` (named `<doc>_<lang>.pdf`) and writes one JSON record per page to `data/processed/pages.jsonl`:

```json
{"doc": "...", "lang": "en", "page": 1, "text": "..."}
```

`page` starts at 1. The file is overwritten on each run.

### Words split at line ends

The PDFs split words at line ends (`cor‐` / `rection`), so a search for "correction" misses them. Before the fix, this affected 3490 of 5684 pages (61%): 84% of the German pages and 50% of the English ones. To count the pages that still have one:

```bash
grep -c '‐\\n' data/processed/pages.jsonl
```

- **Two hyphens:** split words use `‐` (U+2010), real hyphens as in `P-0-1367` use the normal `-`. The samples we checked never mixed them up.
- **Fix:** `join_broken_words` removes `‐` and the line break during extraction, so every later step gets clean text.
- **Exception:** if a page ends in the middle of a word, the footer comes next (`cur‐` / `IndraDrive MPx-2...`). These are not joined, to avoid words like `curIndraDrive`.
- **Footer rule:** a footer is a line starting with `IndraDrive`, a page number like `728/1405`, `DOK-INDRV` or `Bosch Rexroth AG`. The last two are only needed for `R911332634`. This covers all 10 current manuals, but new manuals may use other footers. A general solution would be to detect lines that repeat at the bottom of many pages.
- **Checked:** we searched for words glued to other footer texts (`Bosch`, `Rexroth`, `DOK-`, `R911`) and found none.
- **Known limit:** words split across two pages stay split, because correct answers and citations are per page.
