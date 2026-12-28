"""
Question 163 (Medium): Build a menu-driven account program with multiple users
and separate balances.

Solution for Python Logic-Building Question Bank
"""


class Bank:
    def __init__(self):
        # Each user maps to their own balance.
        self.accounts = {}

    def login(self, name):
        # Create the account on first login.
        self.accounts.setdefault(name, 0.0)

    def deposit(self, name, amount):
        self.accounts[name] += amount

    def withdraw(self, name, amount):
        self.accounts[name] -= amount

    def balance(self, name):
        return self.accounts[name]


def run_menu(bank, script=None):
    """Run the menu. If `script` is provided, feed those choices instead of input()."""
    actions = [
        "Select a user (name): ",
        "1) Deposit  2) Withdraw  3) Balance  4) Switch user  0) Quit: ",
        "Amount: ",
    ]

    def next_input(prompt):
        if script is not None:
            return script.pop(0)
        return input(prompt)

    user = next_input(actions[0])
    bank.login(user)
    while True:
        choice = next_input(actions[1])
        if choice == "0":
            break
        if choice == "1":
            bank.deposit(user, float(next_input(actions[2])))
        elif choice == "2":
            bank.withdraw(user, float(next_input(actions[2])))
        elif choice == "3":
            print(f"{user}: {bank.balance(user):.2f}")
        elif choice == "4":
            user = next_input(actions[0])
            bank.login(user)
        else:
            print("Unknown option.")


if __name__ == "__main__":
    # Non-interactive demo using a scripted sequence of inputs.
    demo_script = [
        "Asha",
        "1", "500",   # Asha deposits 500
        "2", "200",   # Asha withdraws 200
        "3",          # show Asha balance
        "4", "Ravi",  # switch to Ravi
        "1", "300",   # Ravi deposits 300
        "3",          # show Ravi balance
        "0",          # quit
    ]
    run_menu(Bank(), demo_script)
