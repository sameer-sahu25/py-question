"""
Question 156 (Easy)
Demonstrate local and global variables with a function.
Solution for Python Logic-Building Question Bank
"""

# Global variable (defined at module level)
counter = 0
message = "Hello from the global scope"


def read_variables():
    """Local variables exist only inside this function."""
    local_message = "Hello from inside the function (local)"
    print("Inside function:")
    print(f"  local_message = {local_message}")
    print(f"  global message = {message}")
    print(f"  global counter = {counter}")


def update_global():
    """Use the 'global' keyword to modify a global variable."""
    global counter
    counter += 1
    print(f"After update, global counter = {counter}")


if __name__ == "__main__":
    # Non-interactive demo
    print(f"Global 'message' at module level: {message}")
    read_variables()
    update_global()
    update_global()
    # 'local_message' is NOT accessible here (would raise NameError):
    # print(local_message)
    print("Demonstration complete.")
