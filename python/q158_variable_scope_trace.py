"""
Question 158 (Medium)
Trace a program with local, enclosing and global variables and predict its output.
Solution for Python Logic-Building Question Bank
"""

# The snippet we will trace:
#
#   value = "global"
#
#   def outer():
#       value = "enclosing"
#       def inner():
#           print(value)
#       inner()
#
#   outer()
#   print(value)

value = "global"  # global variable


def outer():
    value = "enclosing"  # enclosing variable (shadows the global)

    def inner():
        # No local 'value', so Python looks up the enclosing scope -> "enclosing"
        print("inner sees:", value)

    inner()
    print("outer sees:", value)


if __name__ == "__main__":
    # Step-by-step trace (prediction then verification)
    print("PREDICTION:")
    print("  1. outer() defines its own 'value' = 'enclosing'.")
    print("  2. inner() finds no local 'value' -> uses enclosing -> prints 'enclosing'.")
    print("  3. outer()'s scope still has 'value' = 'enclosing' -> prints 'enclosing'.")
    print("  4. Module-level print uses global 'value' -> prints 'global'.")
    print()
    print("ACTUAL OUTPUT:")
    outer()
    print("module sees:", value)
