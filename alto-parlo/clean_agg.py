"""
Given a list of (model_name, metric_score) pairs where metric_score may be None or NaN (float('nan')),
 return the average score per model for valid scores,
 rounded to 2 decimal places,
 sorted by average descending.
"""
import math
from collections import defaultdict


def avg_metric(data: list[tuple[str , float | None]]):
    total = defaultdict(float)
    count = defaultdict(int)
    for model, score in data:
        if score is None or isinstance(score, float) and math.isnan(score):
            continue
        total[model] += float(score)
        count[model] += 1
    avg = [
        (model, round(total[model] / count[model], 2))
        for model in total if count[model] > 0
    ]
    sorted_avg = sorted(avg, key=lambda item: (-item[1], item[0]))
    print(avg)
    return sorted_avg


records = [
    ("xgboost", 0.85),
    ("xgboost", 0.90),
    ("xgboost", None),
    ("lightgbm", 0.875),
    ("lightgbm", float("nan")),
    ("catboost", 0.875),  # Tie on average with lightgbm (0.875 -> 0.88)
    ("random_forest", None),  # Only None -> excluded from output
    ("svm", float("nan")),  # Only NaN -> excluded from output
    ("linear_reg", 0),  # Valid zero score (must not be treated as falsy/None!)
    ("linear_reg", 1),
    ("baseline", -0.25),  # Negative metric (e.g., R2 or log-diff)
    ("baseline", -0.50),
]

# Expected Output:
# [
#     ("catboost", 0.88),
#     ("lightgbm", 0.88),
#     ("xgboost", 0.88),   # (0.85 + 0.90) / 2 = 0.875 -> 0.88 (round-half-to-even in Python!)
#     ("linear_reg", 0.5),
#     ("baseline", -0.38), # -0.375 -> -0.38
# ]
print(avg_metric(records))
