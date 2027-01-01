"""RunLab 003B | Streaming RAG similarity scores.

Implement analyze_retrieval(scores, **metadata) in practice/retrieval_stream.py.
From the RunLab root run python -m pytest -q tests/test_retrieval_stream.py -x
For a first milestone append -k basics. No API, database or NumPy is required.

In addition to passing tests, review that your solution keeps O(1) aggregation
space and does not buffer the stream. These tests check behavior, not peak RAM.
"""
import pytest

from practice.retrieval_stream import analyze_retrieval


@pytest.mark.parametrize("source", [list, tuple, lambda values: (x for x in values)],
                         ids=["list", "tuple", "generator"])
def test_basics(source):
    scores = source([0.90, 0.70, -0.10, 0.50])
    result = analyze_retrieval(scores, query_id="Q101", retriever="dense")
    assert result == {
        "total_chunks": 4,
        "lowest_score": -0.10,
        "highest_score": 0.90,
        "average_score": 0.5,
        "above_threshold": 2,
        "metadata": {"query_id": "Q101", "retriever": "dense"},
    }


@pytest.mark.parametrize("kind", ["list", "tuple", "generator", "exhausted"])
def test_empty_input(kind):
    if kind == "list":
        source = []
    elif kind == "tuple":
        source = ()
    elif kind == "generator":
        source = (x for x in [])
    else:
        source = (x for x in [0.8])
        next(source)
    with pytest.raises(ValueError):
        analyze_retrieval(source)


@pytest.mark.parametrize("invalid", [True, False, "0.8", None])
def test_invalid_type(invalid):
    with pytest.raises(TypeError):
        analyze_retrieval(iter([0.9, invalid]))


@pytest.mark.parametrize("invalid", [
    -1.01, 1.01, float("nan"), float("inf"), float("-inf"),
])
def test_invalid_number(invalid):
    with pytest.raises(ValueError):
        analyze_retrieval(iter([0.9, invalid]))


def test_zero_is_a_score_and_metadata_is_optional():
    assert analyze_retrieval(iter([0])) == {
        "total_chunks": 1, "highest_score": 0, "lowest_score": 0,
        "average_score": 0, "above_threshold": 0, "metadata": {},
    }


def test_inclusive_boundaries_and_unrounded_threshold():
    result = analyze_retrieval(iter([-1, 1, 0.69999, 0.70]))
    assert result["highest_score"] == 1
    assert result["lowest_score"] == -1
    assert result["above_threshold"] == 2


def test_only_negative_scores():
    result = analyze_retrieval(iter([-0.9, -0.4]))
    assert result["highest_score"] == -0.4
    assert result["lowest_score"] == -0.9
    assert result["above_threshold"] == 0


def test_fixed_cutoff_and_four_decimal_mean():
    result = analyze_retrieval(iter([0.2, 0.1, 0.1]))
    assert result["average_score"] == 0.1333
    assert result["above_threshold"] == 0


def test_preserve_metadata_without_adding_fields():
    extra = {"source": "vector-db", "tags": ["rag"], "enabled": False, "batch": 0}
    result = analyze_retrieval([0.75], **extra)
    assert result["metadata"] == extra


def test_no_second_pass():
    class SinglePassScores:
        used = False

        def __iter__(self):
            if self.used:
                pytest.fail("The source was traversed more than once")
            self.used = True
            yield 0.71
            yield 0.20
            yield 0.80

    result = analyze_retrieval(SinglePassScores())
    assert result["total_chunks"] == 3
    assert result["above_threshold"] == 2
    assert result["average_score"] == 0.57


def test_stop_at_first_invalid_score():
    def stream():
        yield 0.9
        yield True
        pytest.fail("An invalid score should stop consumption immediately")

    with pytest.raises(TypeError):
        analyze_retrieval(stream())
