print("Welcome to Inventory List Analyzer!")

item_dict = {}          
item_list = []          
categories_set = set()  
quantities = []       

while True:
    print()
    name = input("Enter item name: ").strip().lower()
    category = input("Enter category: ").strip().lower()
    qty = int(input("Enter quantity: "))

    item_dict[name] = qty
    item_list.append((name, category, qty))
    categories_set.add(category)
    quantities.append(qty)

    choice = input("\nDo you want to add more items? (y/n): ").strip().lower()
    if choice != 'y':
        break

total_items = len(item_list)
total_stock = sum(quantities)
avg_qty = total_stock / total_items
max_qty = max(quantities)
min_qty = min(quantities)

most_stocked_item = ""
least_stocked_item = ""

for item in item_list:
    if item[2] == max_qty:
        most_stocked_item = item[0].capitalize()
    if item[2] == min_qty:
        least_stocked_item = item[0].capitalize()

print("\n========== INVENTORY SUMMARY ==========")
print(f"Total Different Items: {total_items}")

names_formatted = [i[0].capitalize() for i in item_list]
print(f"Explanation: You entered {total_items} different items: {', '.join(names_formatted)}.")

print(f"\nTotal Quantity in Stock: {total_stock}")
qty_str = " + ".join(str(q) for q in quantities)
print(f"Explanation: Sum of all quantities: {qty_str} = {total_stock}")

print(f"\nAverage Quantity per Item: {round(avg_qty, 2)}")
print(f"Explanation: Average = {total_stock} total / {total_items} items")

print(f"\nMost Stocked Item: {most_stocked_item} ({max_qty} units)")
print(f"Explanation: {most_stocked_item} has the highest quantity among all items.")

print(f"\nLeast Stocked Item: {least_stocked_item} ({min_qty} units)")
print(f"Explanation: {least_stocked_item} has the lowest quantity.")

print("\n----------------------------------------")
print(f"Unique Categories in Inventory: {categories_set}")
print("Explanation: Categories are taken from user input and converted to lowercase.")
print("No duplicates are shown here.")

print("\n----------------------------------------")
print("Items Sorted by Quantity (High to Low):")

sorted_items = item_list.copy()
n = len(sorted_items)
for i in range(n):
    for j in range(0, n - i - 1):
        if sorted_items[j][2] < sorted_items[j + 1][2]:
            temp = sorted_items[j]
            sorted_items[j] = sorted_items[j + 1]
            sorted_items[j + 1] = temp

count = 1
for item in sorted_items:
    print(f"{count}. {item[0].capitalize()} - {item[2]} units")
    count += 1
print("Explanation: Items are sorted using the quantity field from highest to lowest.")

print("\n----------------------------------------")
print("Categories in Alphabetical Order:")

sorted_categories = sorted(categories_set)
count = 1
for cat in sorted_categories:
    print(f"{count}. {cat}")
    count += 1
print("Explanation: The set of unique categories was sorted alphabetically for display.")

print("\n========== END OF REPORT ==========")