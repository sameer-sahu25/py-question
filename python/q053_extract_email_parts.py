"""
Question 53 - Medium
Extract the username and domain from an email address.

Solution for Python Logic-Building Question Bank
"""


def split_email(email):
    """Return (username, domain) from an email address.

    Returns (None, None) if the email does not contain exactly one '@'.
    """
    if email.count("@") != 1:
        return None, None
    username, domain = email.split("@")
    return username, domain


def run_interactive():
    """Ask for an email address and print the username and domain."""
    email = input("Enter an email address: ")
    username, domain = split_email(email)
    if username is None:
        print("Invalid email address.")
    else:
        print("Username:", username)
        print("Domain:", domain)


if __name__ == "__main__":
    # Non-interactive demo.
    print("Email split demo")
    for email in ("user@example.com", "first.last@mail.co.uk", "invalid-email"):
        username, domain = split_email(email)
        print(f"{email!r} -> username={username!r}, domain={domain!r}")

    # Uncomment the next line to try the interactive version.
    # run_interactive()
