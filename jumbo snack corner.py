# Simple Restaurant Management System

menu = {
    "Burger": 100,
    "Pizza": 200,
    "Pasta": 150,
    "Coffee": 80
}

order_total = 0

print("Welcome to jumbo snack  corner")
print("------- MENU -------")
for item, price in menu.items():
    print(item, ":", price)

while True:
    item = input("\nEnter item name to order (or 'done' to finish): ")

    if item.lower() == "done":
        break

    if item in menu:
        qty = int(input("Enter quantity: "))
        cost = menu[item] * qty
        order_total += cost
        print(f"{item} x {qty} added. Cost = ₹{cost}")
    else:
        print("Item not available")

print("\n------ BILL ------")
print("Total Amount: ₹", order_total)
print("Thank you! Visit again 😊")
