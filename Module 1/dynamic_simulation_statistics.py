"""
Dynamic simulation statistics
Let's increase the difficulty slightly.
Concepts: *args, **kwargs, generators, aggregation, validation and computational complexity.
Business requirement
Design a function named analyze_delays that accepts an arbitrary number of simulation delay measurements and arbitrary metadata.

"""

def analyze_delays(*arg, **kwargs):
    print(arg)
    print(tuple(kwargs.values()))



analyze_delays(
    10, 20, 30, 40, 50,
    cell="SRAM_01",
    environment="production",
    voltage=1.2
)