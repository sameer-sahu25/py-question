numbers = []

while True:
    text = input("Number (or 'done'): ").strip()

    if text == "done": 
        break

    if text == "":
        print("Please type something.")
        continue

    numbers.append(float(text))

total = sum(numbers)
print("Total:", total)

if len(numbers) > 0:
    average = total / len(numbers)
    print("Average:", average)
