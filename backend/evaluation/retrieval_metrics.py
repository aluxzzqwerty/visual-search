def recall_at_k(
    predictions,
    targets,
    k=5
):
    correct = 0

    for pred, target in zip(
        predictions,
        targets
    ):
        if target in pred[:k]:
            correct += 1

    return correct / len(targets)