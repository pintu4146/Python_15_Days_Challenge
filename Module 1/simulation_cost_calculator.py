"""
Problem 001 — Simulation cost calculator
Business requirement
Your simulation platform charges customers based on execution duration.
Premium customers may receive a percentage discount.

Develop a function named calculate_cost.
Requirements
- Execution duration in minutes is mandatory.
- Cost per minute is mandatory.
- Discount percentage is optional and defaults to zero.
- Support positional and keyword arguments.
- Support integers and floats.
- Return the final cost rounded to two decimal places.
- Zero duration is valid.
- Reject negative duration and cost.
- Discount must be between 0 and 100 inclusive.
- Reject boolean and non-numeric inputs.
Expected behaviour
calculate_cost(10, 5)
# 50.0

calculate_cost(10, 5, 20)
# 40.0

calculate_cost(duration=10, rate=5)
# 50.0

calculate_cost(rate=5, discount=10, duration=20)
# 90.0

calculate_cost(0, 100)
# 0.0

calculate_cost(2.5, 4.5)
# 11.25

Edge cases
"""
import math


def calculate_cost(rate: int | float, duration: int | float, discount: int | float = 0) -> float:
    if not all(isinstance(x, (int, float)) for x in (rate, duration, discount)):
        raise ValueError("Provided input is not type of Integer | float")
    cost = rate * duration
    if 0 < discount <= 100:
        cost -= cost * (discount * 0.01)
    else:
        raise ValueError("Discount is out of bound")
    return round(float(cost), 2)


print(calculate_cost(3, 100, discount=50 ))


def register_simulation(simulation_id: int, /,
                        cell: str,
                        voltage: int | float,
                        *
                        , temperature: int | float = 20,
                        timeout: int = 60) -> dict:
    """register simulation"""
    return {
        "simulation_id": simulation_id,
        "cell": cell,
        "voltage": voltage,
        "temperature": temperature,
        "timeout": timeout
    }


try:
    print(register_simulation(
        101,
        cell="SRAM_01",
         voltage=1.2
    ))
except Exception as e:
    print(str(e))
