def batch_generator(iterable, batch_size):
    if batch_size < 1:
        yield 0
    iterator = iter(iterable)
    while True:
        batch = []
        for _ in range(batch_size):
            try:
                batch.append(next(iterator))
            except StopIteration:
                if batch:
                    yield batch
                return
        if batch:
            yield batch


numbers = range(1, 11)
for batch in batch_generator(numbers, 3):
    print(batch)

numbers = (x for x in range(1, 11))

first = batch_generator(numbers, 3)
second = batch_generator(numbers, 3)

print(list(first))
print(f"second output", list(second))
