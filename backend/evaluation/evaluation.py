from retrieval_metrics import (
    recall_at_k
)

predictions = [
    [1, 2, 3, 4, 5],
    [8, 7, 6, 5, 4]
]

targets = [3, 1]

score = recall_at_k(
    predictions,
    targets,
    k=5
)

print(score)