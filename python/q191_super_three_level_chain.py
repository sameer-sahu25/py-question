"""
Question 191 (Medium): Demonstrate super() with a three-level inheritance chain.

Solution for Python Logic-Building Question Bank
"""


class A:
    def __init__(self):
        print("A.__init__")
        super().__init__()  # in a 3-level chain this keeps the chain going


class B(A):
    def __init__(self):
        print("B.__init__")
        super().__init__()


class C(B):
    def __init__(self):
        print("C.__init__")
        super().__init__()


def describe():
    print("Three levels: C -> B -> A.")
    print("Each class calls super().__init__(), so the chain runs top-down:")
    print("C.__init__ -> B.__init__ -> A.__init__")


if __name__ == "__main__":
    describe()
    print("\nCreating a C object:")
    c = C()
    print("\nMRO:", [cls.__name__ for cls in C.__mro__])
