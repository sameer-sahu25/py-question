items = []

while True:
    text = input("Item (or 'done'): ").strip()

    if text == "done":
        break

    if text == "":
        print("Please type something.")
        continue

    try:
        number = float(text)
    except ValueError:
        print("That is not a number. Try again.")
    else:
        items.append(number)


print("Total items:", len(items))
for item in items:
    print("-", item)