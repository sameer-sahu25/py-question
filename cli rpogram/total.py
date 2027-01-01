#Write total.py that:
#Keeps asking for a number
#Stops when the user types done.
#stores the numbers in a list.
#Prints the count, total and average

numbers = []
while True:
    text = input("Item (or 'done'): ").strip()

    if text.lower() == "done":
        break

    if text == "":
        print("type something")
        continue

    try:
        numbers.append(float(text))
    except ValueError:
        print("Please enter a number")

count = len(numbers)
total = sum(numbers)
average = total / count if count > 0 else 0

print("Count:", count)
print("Total:", total)
print("Average:", average)



