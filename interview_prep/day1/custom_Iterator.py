"""
Exercise 1
Easy

Build a custom iterator
Problem statement

Implement a custom Python iterator called NumberIterator that iterates over numbers from 1 to N.

Requirements:
1. Accept N through the constructor.
2. Implement __iter__().
3. Implement __next__().
4. Return numbers sequentially from 1 to N.
5. Raise StopIteration when the sequence is exhausted.
Expected output
iterator = NumberIterator(5)

for num in iterator:
    print(num)



1
2
3
4
5
"""


class NumberIterator:
    def __init__(self, n):
        self.n = n
        self.current = 1

    # iterator must have both iterator function and the next() on top of that

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.n:
            raise StopIteration
        rtn = self.current
        self.current += 1
        return rtn


obj = NumberIterator(3)
numiter = iter(obj)

print(next(numiter))
print(next(numiter))
print(next(numiter))
print(type(numiter))
