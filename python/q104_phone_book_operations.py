"""
Question 104 (Medium): Build a phone book with search, add and delete operations.
Solution for Python Logic-Building Question Bank
"""


class PhoneBook:
    def __init__(self):
        self.contacts = {}

    def add(self, name, number):
        self.contacts[name] = number
        return f"Added {name} -> {number}"

    def search(self, name):
        return self.contacts.get(name, "Contact not found")

    def delete(self, name):
        if name in self.contacts:
            del self.contacts[name]
            return f"Deleted {name}"
        return "Contact not found"


if __name__ == "__main__":
    book = PhoneBook()

    print(book.add("Aarav", "555-1234"))
    print(book.add("Diya", "555-5678"))
    print(book.add("Kabir", "555-9999"))

    print("\nSearch Diya:", book.search("Diya"))
    print("Search Meera:", book.search("Meera"))

    print("\n", book.delete("Aarav"))
    print("Search Aarav:", book.search("Aarav"))

    print("\nFinal phone book:", book.contacts)
