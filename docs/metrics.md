# Metrics

## `src/metrics.py`: retrieval metric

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
