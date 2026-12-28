"""
Question 138 (Medium)
Create an iterator that returns values from a collection one at a time and handles exhaustion.
Solution for Python Logic-Building Question Bank
"""


class CollectionIterator:
    """Iterator that yields items from a collection one at a time."""

    def __init__(self, collection):
        self._items = list(collection)
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index >= len(self._items):
            raise StopIteration
        value = self._items[self._index]
        self._index += 1
        return value


if __name__ == "__main__":
    # Non-interactive demo
    iterator = CollectionIterator([1, 2, 3])

    print("Using for loop:")
    for value in CollectionIterator(["a", "b", "c"]):
        print(f"  {value}")

    print("Using next() with exhaustion handling:")
    while True:
        try:
            print(f"  {next(iterator)}")
        except StopIteration:
            print("  StopIteration: no more items.")
            break
