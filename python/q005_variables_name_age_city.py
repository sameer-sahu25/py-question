"""
Question 5 (Easy)

Question: Store your name, age and city in variables and print them.

Solution for Python Logic-Building Question Bank
"""


def store_and_print(name, age, city):
    """Store the given values in variables and print them."""
    # Store values in variables
    user_name = name
    user_age = age
    user_city = city

    print("Name:", user_name)
    print("Age:", user_age)
    print("City:", user_city)


if __name__ == "__main__":
    store_and_print("Alice", 21, "Delhi")
