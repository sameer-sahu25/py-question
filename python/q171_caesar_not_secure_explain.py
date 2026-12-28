"""
Question 171 (Important): Explain why a Caesar cipher is not secure for
real-world encryption.

Solution for Python Logic-Building Question Bank
"""


def explain():
    print("Why a Caesar cipher is NOT secure for real-world encryption:")
    print("-" * 60)
    print("1. Tiny key space: only 26 possible shifts (25 useful ones).")
    print("   An attacker can try all of them in microseconds (brute force).")
    print("2. Trivial frequency analysis: in English, 'E', 'T', 'A' appear most")
    print("   often. The shifted most-common letter reveals the key instantly.")
    print("3. No diffusion: each plaintext letter maps to exactly one ciphertext")
    print("   letter, so patterns (e.g. repeated words) remain visible.")
    print("4. No key exchange security / no authentication: anyone who learns the")
    print("   shift can read and forge the message; there is no integrity check.")
    print("5. It only supports a 26-letter alphabet and ignores structure that")
    print("   modern ciphers exploit (blocks, rounds, mixing).")
    print()
    print("Modern encryption (e.g. AES, ChaCha20) uses large keys, diffusion and")
    print("confusion across rounds, and authenticated modes (GCM) to stay secure.")


def demo_break():
    """Show how easily a Caesar shift can be brute-forced."""
    cipher = "KHOOR ZRUOG"
    print("\nBrute-forcing ciphertext:", cipher)
    for shift in range(26):
        decoded = "".join(
            chr((ord(c) - ord("A") - shift) % 26 + ord("A")) if c.isalpha() else c
            for c in cipher
        )
        print(f"  shift {shift:2d}: {decoded}")


if __name__ == "__main__":
    explain()
    demo_break()
