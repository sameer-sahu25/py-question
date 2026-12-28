"""
Question 144 (Easy)
Create a list containing only even numbers.
Solution for Python Logic-Building Question Bank
"""

if __name__ == "__main__":
    # Non-interactive demo
    numbers = range(1, 21)
    even_numbers = [n for n in numbers if n % 2 == 0]
    print("All numbers :", list(numbers))
    print("Even numbers:", even_numbers)
