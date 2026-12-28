"""
Question 146 (Medium)
Create a list of words longer than five characters.
Solution for Python Logic-Building Question Bank
"""

if __name__ == "__main__":
    # Non-interactive demo
    words = ["apple", "banana", "cat", "elephant", "dog", "python", "hi"]
    long_words = [word for word in words if len(word) > 5]
    print(f"Words: {words}")
    print(f"Words longer than five characters: {long_words}")
