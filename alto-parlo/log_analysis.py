"""
Problem 1: Python — API / Service Log Error & Latency Analyzer
Prompt:
Given a list of log strings in the format "TIMESTAMP|SERVICE|ENDPOINT|STATUS_CODE|LATENCY_MS", return a dictionary mapping each SERVICE to a summary dictionary containing:

"total_requests": total count of requests for that service

"error_rate": percentage of requests with STATUS_CODE >= 500, rounded to 2 decimal places

"p95_latency": the 95th percentile latency (using nearest-rank method: sorted_latencies[math.ceil(0.95 * n) - 1])

Handle empty input lists gracefully by returning {}.

Sample Input:


logs = [
    "2026-11-29T10:00:01Z|auth|/login|200|120",
    "2026-11-29T10:00:02Z|auth|/login|503|450",
    "2026-11-29T10:00:03Z|billing|/charge|200|300",
    "2026-11-29T10:00:04Z|auth|/verify|200|80",
]
"""
import math

logs = [
    "2026-11-29T10:00:01Z|auth|/login|200|120",
    "2026-11-29T10:00:02Z|auth|/login|503|450",
    "2026-11-29T10:00:03Z|billing|/charge|200|300",
    "2026-11-29T10:00:04Z|auth|/verify|200|80",
]

from collections import defaultdict


def log_analyzer(logs: list) -> dict:
    response = {}
    if not logs:
        return response
    service_data = defaultdict(lambda: {"latencies": [], "errors": 0})
    for entry in logs:
        split_entry = entry.strip().split('|')
        if len(split_entry) != 5:
            continue
        _, service_name, _, status_code_str, latency_str = split_entry
        status_code = int(status_code_str)
        latency = int(latency_str)
        service_data[service_name]["latencies"].append(latency)
        if status_code >= 500:
            service_data[service_name]["errors"] += 1

    for service, stats in service_data.items():
        latencies = sorted(stats["latencies"])
        n = len(latencies)
        p95_idx = max(0, math.ceil(0.95 * n) - 1)
        error_rate = round((stats["errors"] / n) * 100, 2)
        response[service] = {
            "total_requests": n,
            "error_rate": error_rate,
            "p95_latency": latencies[p95_idx],
        }

    return response


print(log_analyzer(logs))
