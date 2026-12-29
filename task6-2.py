inventory = ["apple", "banana", "orange", "apple", "kiwi", "apple"]
new_items = ["mango", "grape"]

print(f"Apples: {inventory.count("apple")}")
print(f"First orange index: {inventory.index("orange")}")
inventory.extend(new_items)
print(f"Inventory with new items: {inventory}")
print(f"Reversed inventory list: {inventory[::-1]}")

