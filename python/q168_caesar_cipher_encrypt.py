"""
Question 168 (Easy): Implement a Caesar cipher for uppercase English letters.

Solution for Python Logic-Building Question Bank
"""


def caesar_encrypt(text, shift):
    """Encrypt uppercase A-Z by shifting each letter forward by `shift`."""
    result = []
    for ch in text:
        if "A" <= ch <= "Z":
            # Map to 0-25, shift, wrap with modulo, map back.
            result.append(chr((ord(ch) - ord("A") + shift) % 26 + ord("A")))
        else:
            result.append(ch)
    return "".join(result)


if __name__ == "__main__":
    message = "HELLO WORLD"
    print("Plain :", message)
    print("Cipher:", caesar_encrypt(message, 3))
