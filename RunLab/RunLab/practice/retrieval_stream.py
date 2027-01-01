from collections.abc import Iterable

THRESHOLD_SCORE = .7


def analyze_retrieval(scores: Iterable[int | float], **metadata: object) -> dict[str | object]:
    """

    :param scores:
    :param metadata:
    :return:
    """
    max_score = float('-inf')
    min_score = float('inf')
    threshold_count = sum_scores = 0
    num_scores = 0
    if not scores:
        raise ValueError("Got empty scores, vector scores")
    for score in scores:
        if type(score) not in (int, float):
            raise TypeError("score must be int or float")
        if not -1 <= score <= 1:
            raise ValueError("value should be bounded between -1 and 1")
        if score > max_score:
            max_score = score
        if score < min_score:
            min_score = score
        if score >= THRESHOLD_SCORE:
            threshold_count += 1
        sum_scores += score
        num_scores += 1
    if num_scores == 0:
        raise ValueError("There must be atleast one score")
    return {
        "total_chunks": num_scores,
        "lowest_score": min_score,
        "highest_score": max_score,
        "average_score": round(sum_scores / num_scores, 4),
        "above_threshold": threshold_count,
        "metadata": metadata if metadata else {}
    }


# List
analyze_retrieval([0.90, 0.70, -0.10, 0.50])

# Tuple
analyze_retrieval((0.90, 0.70, -0.10, 0.50))

# Generator
print(analyze_retrieval(
    score for score in [0.90, 0.70, -0.10, 0.50]
))
