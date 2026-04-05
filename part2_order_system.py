menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
    "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock":  8, "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock":  6, "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
    "Rasgulla":       {"stock":  4, "reorder_level": 3},
    "Ice Cream":      {"stock":  7, "reorder_level": 4},
}

sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],          "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],              "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],        "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],             "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],           "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],             "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],        "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],           "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
    ],
}


print("\n===== MENU =====")

categories = set([item["category"] for item in menu.values()])

for cat in categories:
    print(f"\n===== {cat} =====")
    for name, details in menu.items():
        if details["category"] == cat:
            status = "Available" if details["available"] else "Unavailable"
            print(f"{name:<15} ₹{details['price']:<6} [{status}]")

print("\nTotal items:", len(menu))
print("Available items:", sum(1 for i in menu.values() if i["available"]))

most_exp = max(menu.items(), key=lambda x: x[1]["price"])
print("Most expensive:", most_exp[0], most_exp[1]["price"])

print("Under ₹150:")
for name, d in menu.items():
    if d["price"] < 150:
        print(name, d["price"])

cart = []

def add_item(item, qty):
    if item not in menu:
        print("Item not in menu")
        return
    if not menu[item]["available"]:
        print("Item unavailable")
        return

    for c in cart:
        if c["item"] == item:
            c["quantity"] += qty
            return

    cart.append({"item": item, "quantity": qty, "price": menu[item]["price"]})


def remove_item(item):
    for c in cart:
        if c["item"] == item:
            cart.remove(c)
            return
    print("Item not in cart")


# Simulation
add_item("Paneer Tikka", 2)
add_item("Gulab Jamun", 1)
add_item("Paneer Tikka", 1)
add_item("Mystery Burger", 1)
add_item("Chicken Wings", 1)
remove_item("Gulab Jamun")

# Bill
print("\n===== ORDER SUMMARY =====")
subtotal = 0

for c in cart:
    total = c["quantity"] * c["price"]
    subtotal += total
    print(f"{c['item']:<15} x{c['quantity']} ₹{total}")

gst = subtotal * 0.05
total_pay = subtotal + gst

print("Subtotal:", subtotal)
print("GST:", round(gst,2))
print("Total:", round(total_pay,2))

#--- Task-3 ---
import copy
inventory_backup = copy.deepcopy(inventory)

# Change value
inventory["Paneer Tikka"]["stock"] = 1

print("\nCheck Deep Copy:")
print("Inventory:", inventory["Paneer Tikka"])
print("Backup:", inventory_backup["Paneer Tikka"])

# Restore
inventory = copy.deepcopy(inventory_backup)

# Deduct stock
for c in cart:
    item = c["item"]
    qty = c["quantity"]

    if inventory[item]["stock"] >= qty:
        inventory[item]["stock"] -= qty
    else:
        print("Not enough stock for", item)
        inventory[item]["stock"] = 0

# Reorder alerts
for name, d in inventory.items():
    if d["stock"] <= d["reorder_level"]:
        print(f"⚠ Reorder Alert: {name} — {d['stock']} left")

print("\nFinal Inventory:", inventory["Paneer Tikka"])
print("Backup Inventory:", inventory_backup["Paneer Tikka"])

#--- Task-4 ---
print("\n===== SALES =====")

revenue = {}

for date, orders in sales_log.items():
    total = sum(o["total"] for o in orders)
    revenue[date] = total
    print(date, total)

best_day = max(revenue, key=revenue.get)
print("Best Day:", best_day)

# Most ordered item
item_count = {}

for orders in sales_log.values():
    for o in orders:
        for item in o["items"]:
            item_count[item] = item_count.get(item, 0) + 1

most_item = max(item_count, key=item_count.get)
print("Most ordered:", most_item)

# Add new day
sales_log["2025-01-05"] = [
    {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"], "total": 260.0},
]

# Print again
print("\nUpdated Revenue:")
for d, o in sales_log.items():
    print(d, sum(x["total"] for x in o))

# Enumerate orders
print("\nAll Orders:")
i = 1
for date, orders in sales_log.items():
    for o in orders:
        items = ", ".join(o["items"])
        print(f"{i}. [{date}] Order #{o['order_id']} — ₹{o['total']} — {items}")
        i += 1