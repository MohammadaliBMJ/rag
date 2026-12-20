def recall_at_k(
        retrieved: list[list[tuple[str, int]]],
        golden: list[set[tuple[str, int]]],
        k: int) -> float:
    """Compute the share of questions with a correct page in the top k.

    Args:
        retrieved: Ranked (doc, page) results for each question.
        golden: Correct (doc, page) pairs for each question.
        k: Number of top results to check.

    Raises:
        ValueError: If the lengths differ, k is below 1 or the input is empty.

    Returns:
        A score between 0 and 1.
    """
    if len(retrieved) != len(golden):
        raise ValueError("Length of retrieved and golden should be same.")

    if k < 1:
        raise ValueError("k can not be less than 1.")

    if len(golden) == 0:
        raise ValueError("Empty input for the retrieved and golden pages")

    hits = 0
    for ret_pages, answer_pages in zip(retrieved, golden):
        if set(ret_pages[:k]) & set(answer_pages):
            hits += 1

    return hits/len(golden)