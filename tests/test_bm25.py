import pytest
from src.bm25 import bm25_search, build_index


PAGES = [["mains", "filter", "filter"], ["motor", "cable"], ["mains", "cable"]]


def test_score():
    """Check the ranking and scores, and that pages without a match are left out."""
    scores = bm25_search(
        ["mains", "filter"],
        build_index(PAGES),
        [len(page) for page in PAGES],
    )

    assert scores[0][0] == 0 and scores[0][1] == pytest.approx(1.70, abs=0.01), (
        f"Expected page 0 with score 1.70, got page {scores[0][0]} with {scores[0][1]:.4f}"
    )
    assert scores[1][0] == 2 and scores[1][1] == pytest.approx(0.50, abs=0.01), (
        f"Expected page 2 with score 0.50, got page {scores[1][0]} with {scores[1][1]:.4f}"
    )

    pages = [page for page, _ in scores]
    assert 1 not in pages, (
        f"Page 1 has no query token and should be left out, got pages {pages}"
    )


def test_unknown_word():
    """Check that a query with only unknown words returns no pages."""
    scores = bm25_search(
        ["banana"],
        build_index(PAGES),
        [len(page) for page in PAGES],
    )

    assert scores == [], f"Expected no results for an unknown word, got {scores}"


def test_top_k():
    """Check that top_k=1 returns only the best page."""
    scores = bm25_search(
            ["mains", "filter"],
            build_index(PAGES),
            [len(page) for page in PAGES],
            top_k=1
        )

    assert scores[0][0] == 0 and len(scores) == 1, f"Expected only page 0, got {scores}"
