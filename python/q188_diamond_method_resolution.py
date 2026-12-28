"""
Question 188 (Medium): Predict which method is called when both parent classes
define the same method.

Solution for Python Logic-Building Question Bank
"""


class A:
    def show(self):
        print("A.show called")


class B:
    def show(self):
        print("B.show called")


class C(A, B):  # A comes first in the MRO
    pass


class D(B, A):  # B comes first in the MRO
    pass


def explain():
    print("When two parents define the same method, Python uses the Method")
    print("Resolution Order (MRO): the LEFT-MOST parent is searched first.")
    print("class C(A, B) -> A.show is used")
    print("class D(B, A) -> B.show is used")


if __name__ == "__main__":
    explain()
    print("\nDemonstration:")
    C().show()   # -> A.show (A is listed first)
    D().show()   # -> B.show (B is listed first)

    print("\nMRO of C:", [cls.__name__ for cls in C.__mro__])
    print("MRO of D:", [cls.__name__ for cls in D.__mro__])
