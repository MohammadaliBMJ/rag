from src.metrics import recall_at_k
import pytest


def make_retriever(rank: int | None, length: int = 10) -> list[tuple[str, int]]:
    """Build fake results with the correct page at position rank (None: absent)."""
    retrieved = [("x", l) for l in range(length)]

    if rank is not None:
        retrieved[rank - 1] = ("d", 1)

    return retrieved


def test_k_values():
    """Check recall@k for k = 1, 3 and 7."""
    retrieved = [make_retriever(r) for r in [1, 3, 7, 2, None]]
    golden = [{("d", 1)}] * 5

    assert recall_at_k(retrieved, golden, 1) == pytest.approx(0.2), "recall@k for k=1 should return 0.2"
    assert recall_at_k(retrieved, golden, 3) == pytest.approx(0.6), "recall@k for k=3 should return 0.6"
    assert recall_at_k(retrieved, golden, 7) == pytest.approx(0.8), "recall@k for k=7 should return 0.8"


def test_two_golden():
    """Check that finding one of two golden pages counts as a hit."""
    retrieved = [make_retriever(2)]
    golden = [{("d", 1), ("y", 4)}]

    assert recall_at_k(retrieved, golden, 2) == 1, (
        "recall@k should detect a hit for "
        "a question with 2 golden pages."
    )


def test_monotonic():
    """Check that recall@k never decreases as k grows."""
    retrieved = [make_retriever(r) for r in range(1, 11)]
    golden = [{("d", 1)}] * 10

    for k in range(1, 10):
        assert recall_at_k(retrieved, golden, k) <= recall_at_k(retrieved, golden, k + 1), (
            f"the value of recall@k can not decrease while increasing k")


def test_input_length():
    """Check that mismatched input lengths raise ValueError."""
    retrieved = [make_retriever(r) for r in range(1, 4)]
    golden = [{("d", 1)}]

    with pytest.raises(ValueError):
        recall_at_k(retrieved, golden, 5)


def test_k_empty_input():
    """Check that empty inputs and k < 1 raise ValueError."""
    retrieved = []
    golden = []

    with pytest.raises(ValueError):
        recall_at_k(retrieved, golden, 5)

    retrieved = [make_retriever(1)]
    golden = [{("d", 1)}]

    with pytest.raises(ValueError):
        recall_at_k(retrieved, golden, 0)