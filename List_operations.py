items=["apple", "banana", "mango"]
items.append("orange")
print("After append:", items)
items.remove("banana")
print("After remove:", items)
print("Length =", len(items))
print("All elements:")
for x in items:
    print(x)