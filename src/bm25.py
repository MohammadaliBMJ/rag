from collections import defaultdict, Counter
import math
import numpy as np


def build_index(pages: list[list[str]]) -> dict[str, dict[int, int]]:
    """Count how often each token appears on each page.

    Args:
        pages: Tokens of each page.

    Returns:
        For each token, a dictionary of page index (position in pages,
        starting at 0) to count, e.g. {"bit": {0: 2, 1: 1}}.
    """
    token_count = defaultdict(dict)
    for page_n, page in enumerate(pages):
        count = Counter(page)

        for token, n in count.items():
            token_count[token][page_n] = n

    return dict(token_count)


def idf(n_pages: int, n_contain: int) -> float:
    """Score how rare a token is (inverse document frequency).

    Rare tokens get a high score, common tokens a score close to 0.

    Args:
        n_pages: Total number of pages.
        n_contain: Number of pages that contain the token.

    Returns:
        The idf score, always above 0.
    """
    return math.log((((n_pages - n_contain + 0.5) / (n_contain + 0.5)) + 1))


def bm25_search(
        query: list[str],
        index: dict[str, dict[int, int]],
        pages_len: list[int],
        top_k: int = 10,
        k1: float = 1.5,
        b: float = 0.75,
) -> list[tuple[int, float]]:
    """Find the pages that best match a query, ranked by BM25 score.

    Args:
        query: Tokens of the query.
        index: Token counts per page, from build_index.
        pages_len: Number of tokens on each page, in the same order as the
            pages given to build_index.
        top_k: Maximum number of pages to return.
        k1: How much repeated tokens add to the score. Higher means more.
        b: How strongly long pages are penalized, from 0 (not at all) to 1.

    Returns:
        (page index, score) pairs, best first. Pages that contain no query
        token are left out.
    """
    scores = defaultdict(float)
    avg_page_len = np.mean(pages_len)
    for t in query:
        pages_t = [page for page in index.get(t, {})]
        n_contain_t = len(pages_t)
        idf_t = idf(len(pages_len), n_contain_t)
        for page in pages_t:
            f_t_d = index.get(t, {})[page]
            score_t_d = idf_t * ((f_t_d * (k1 + 1)) / (f_t_d + k1 * (1 - b + b * (pages_len[page] / avg_page_len))))
            scores[page] += score_t_d

    top_pages = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    return top_pages[:top_k]