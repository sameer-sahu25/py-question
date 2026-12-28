"""
Question 17 (Easy)

Question: Create a short story using a name, city and animal entered by the user.

Solution for Python Logic-Building Question Bank
"""


def build_story(name, city, animal):
    """Return a short story built from the three provided words."""
    return (
        f"One sunny morning, {name} left {city} to explore the forest.\n"
        f"Along the way, they met a friendly {animal} who offered to guide them.\n"
        f"Together, {name} and the {animal} found a hidden waterfall and became best friends."
    )


def interactive():
    """Interactive version: reads name, city and animal from the user."""
    name = input("Enter a name: ")
    city = input("Enter a city: ")
    animal = input("Enter an animal: ")
    print(build_story(name, city, animal))


if __name__ == "__main__":
    # Non-interactive demo; set interactive_demo = True to enable input().
    interactive_demo = False

    if interactive_demo:
        interactive()
    else:
        print(build_story("Maya", "Lisbon", "fox"))
