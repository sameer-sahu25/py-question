"""
Question 39 - Easy
Check whether a person is eligible based on age and ID availability.

Solution for Python Logic-Building Question Bank
"""


def is_eligible(age, has_id):
    """A person is eligible if age >= 18 AND they have an ID."""
    return age >= 18 and has_id


def run_interactive():
    """Ask for age and ID status, then report eligibility."""
    age = int(input("Enter age: "))
    answer = input("Do you have an ID? (yes/no): ").strip().lower()
    has_id = answer in ("yes", "y")
    if is_eligible(age, has_id):
        print("You are eligible.")
    else:
        print("You are NOT eligible.")


if __name__ == "__main__":
    # Non-interactive demo.
    print("Eligibility demo")
    print("Age 20, has ID   ->", is_eligible(20, True))
    print("Age 20, no ID    ->", is_eligible(20, False))
    print("Age 15, has ID   ->", is_eligible(15, True))

    # Uncomment the next line to try the interactive version.
    # run_interactive()
