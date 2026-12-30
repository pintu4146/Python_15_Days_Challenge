"""Exercise 2. Run python -m pytest -q tests/test_core.py -x"""


def check_measurement(delay_ns: object, passed: object) -> None:
    """Validate a reading from a Python script, without any framework.

    Accept only a built-in int in [0, 1_000_000_000] and a built-in bool.
    Return None on success. Raise ValueError for an invalid pair.
    """
    if type(delay_ns).__name__ is not "int" or (delay_ns < 0 or delay_ns > 1_000_000_000):
        raise ValueError("delay_ns is not in the range or its not Integer")
    if type(passed).__name__ is not "bool":
        raise ValueError(f"variable {passed} is not of type bool")

    return
