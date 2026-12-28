"""
Question 169 (Medium): Add decryption using the reverse shift.

Solution for Python Logic-Building Question Bank
"""


def caesar_encrypt(text, shift):
    result = []
    for ch in text:
        if "A" <= ch <= "Z":
            result.append(chr((ord(ch) - ord("A") + shift) % 26 + ord("A")))
        else:
            result.append(ch)
    return "".join(result)


def caesar_decrypt(text, shift):
    """Decrypt by shifting in the opposite direction."""
    return caesar_encrypt(text, -shift)


if __name__ == "__main__":
    message = "HELLO WORLD"
    shift = 3
    cipher = caesar_encrypt(message, shift)
    print("Plain :", message)
    print("Cipher:", cipher)
    print("Decoded:", caesar_decrypt(cipher, shift))
