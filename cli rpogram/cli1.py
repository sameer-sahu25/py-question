items = []

while True:
    text = input("Item (or 'done'): ").strip()

    if text == "done":
        break

    if text == "":
        print("Please type something.")
        continue

    items.append(text)

print("Total items:", len(items))
for item in items:
    print("-", item)