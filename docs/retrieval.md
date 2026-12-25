# Retrieval

How pages are searched to find the ones that answer a question.

## `src/tokenize_text.py`: tokenizer

Provides `tokenize(text)`, which lowercases the text and splits it into tokens.

Words joined by hyphens or dots stay whole, because the manuals are full of codes like `P-0-1367` and `HNF01.1`:

```
"Check P-0-1367, bit 4."  ->  ["check", "p-0-1367", "bit", "4"]
```

Pattern: `\w+(?:[-.]\w+)*`, a word followed by any number of further words joined by `-` or `.`.

Limitation: joined words only match as a whole. For example:

- `HCS01` does not match `HCS01.1E-W0028`
- `24 V` does not match `24-V-fähig`, because `24 V` becomes `24` and `v`, while `24-V-fähig` stays one token

The tokenizer is kept as it is for now. Recall@k (see [metrics.md](metrics.md)) will show whether this hurts the results. If it does, one option is to index both the whole word and its parts.
