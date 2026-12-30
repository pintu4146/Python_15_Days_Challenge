"""
Problem statement
You are developing a Python debugging utility for an engineering automation platform.

Develop a function named inspect_objects that accepts
any two Python objects and returns a dictionary containing their identity,
type and comparison information.
Function signature
def inspect_objects(obj1, obj2):
    pass

You need to implement the complete function.
Functional requirements
The function should return:
- Identity of the first object.
- Identity of the second object.
- Type name of the first object.
- Type name of the second object.
- Whether both objects have the same identity.
- Whether both objects have equal values.
- Whether both objects have exactly the same type.
Example 1
Input
a = [10, 20]
b = [10, 20]

inspect_objects(a, b)

Expected output
{
    "object_1_id": 140001,
    "object_2_id": 140002,
    "object_1_type": "list",
    "object_2_type": "list",
    "same_identity": False,
    "same_value": True,
    "same_type": True
}

The identity numbers are illustrative. Your actual values will differ.
Test cases
Write and execute your implementation against all these cases.
Test 1 — Integer
a = 100
b = 100

Test 2 — Large integer
a = int("10000")
b = int("10000")

Test 3 — Independent lists
a = [1, 2, 3]
b = [1, 2, 3]

Test 4 — Assignment
a = [1, 2, 3]
b = a

Test 5 — Different numeric types
a = 10
b = 10.0

Test 6 — Boolean and integer
a = True
b = 1

Test 7 — Dictionary
a = {"name": "Pintu"}
b = {"name": "Pintu"}

Test 8 — None
a = None
b = None

Test 9 — String
a = "Python"
b = "".join(["Py", "thon"])

Test 10 — Nested objects
a = [[1, 2], [3, 4]]
b = a.copy()
"""


def inspect_object(obj1: object, obj2: object) -> dict:
    if not obj1 or not obj2:
        raise ValueError("objects are missing")
    id1 = id(obj1)
    id2 = id(obj2)
    type1 = type(obj1)
    type2 = type(obj2)
    return {
        "object_1_id": id1,
        "object_2_id": id2,
        "object_1_type": type1,
        "object_2_type": type2,
        "same_identity": id1 == id2,
        "same_value": obj1 == obj2,
        "same_type": type1 == type2
    }


a = [10, 20]
b = [10, 20]
print(f"Output: {inspect_object(a, b)}")
