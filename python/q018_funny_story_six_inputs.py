"""
Question 18 (Medium)

Question: Create a funny story with at least six user inputs and formatted output.

Solution for Python Logic-Building Question Bank
"""


def build_funny_story(name, animal, place, food, color, verb):
    """Return a funny story using six user-provided words."""
    return (
        f"One day, {name} decided to take a {animal} to {place}.\n"
        f"They packed a giant bag of {food} and a {color} umbrella,\n"
        f"because you never know when you'll need to {verb} in the rain.\n"
        f"The {animal} disagreed, ate all the {food}, and refused to {verb}.\n"
        f"By sunset, {name} and the {animal} were the most famous duo in {place}!"
    )


def interactive():
    """Interactive version: collects six words from the user."""
    name = input("Enter a name: ")
    animal = input("Enter an animal: ")
    place = input("Enter a place: ")
    food = input("Enter a food: ")
    color = input("Enter a color: ")
    verb = input("Enter a verb: ")
    print(build_funny_story(name, animal, place, food, color, verb))


if __name__ == "__main__":
    # Non-interactive demo; set interactive_demo = True to enable input().
    interactive_demo = False

    if interactive_demo:
        interactive()
    else:
        print(build_funny_story("Tom", "penguin", "Paris", "pizza", "purple", "dance"))
