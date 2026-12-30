import pytest

from practice.core import check_measurement


@pytest.mark.parametrize("delay,passed", [(0, False), (15, True), (1_000_000_000, False)])
def test_valid_measurement(delay, passed):
    assert check_measurement(delay, passed) is None


@pytest.mark.parametrize("delay,passed", [
    (False, False), (True, True), (1, 1), (0, 0), (-1, True), (1_000_000_001, False),
    ("0", False), (1.0, True), (None, True), (2, None), (1, "false"), ([], {}),
])
def test_invalid_measurement(delay, passed):
    with pytest.raises(ValueError):
        check_measurement(delay, passed)
