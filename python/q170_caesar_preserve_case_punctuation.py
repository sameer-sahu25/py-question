"""
Question 170 (Medium): Preserve spaces, punctuation and letter case.

Solution for Python Logic-Building Question Bank
"""


def caesar(text, shift):
    """Shift letters (both cases) by `shift`; leave spaces/punctuation intact."""
    result = []
    for ch in text:
        if "A" <= ch <= "Z":
            base = ord("A")
            result.append(chr((ord(ch) - base + shift) % 26 + base))
        elif "a" <= ch <= "z":
            base = ord("a")
            result.append(chr((ord(ch) - base + shift) % 26 + base))
        else:
            # Keep spaces, digits and punctuation unchanged.
            result.append(ch)
    return "".join(result)


if __name__ == "__main__":
    message = "Hello, World! 123"
    shift = 3
    cipher = caesar(message, shift)
    print("Plain  :", message)
    print("Cipher :", cipher)
    print("Decoded:", caesar(cipher, -shift))
