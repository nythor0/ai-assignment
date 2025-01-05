# Restaurant Billing System

# Menu with items and prices
menu = {
    1: ["Burger", 249],
    2: ["Pizza", 199],
    3: ["Pasta", 179],
    4: ["Fries", 149],
    5: ["Coke", 69],
}

# Show the menu
print("Menu:")
for number in menu:
    print(number, "-", menu[number][0], "- ₹", menu[number][1])

# Ask for customer name
customer_name = input("\nEnter your name! ")

# Take orders
order = {}
while True:
    choice = input("\nEnter item number or name to order (or 0 to finish): ").strip().lower()
    if choice == "0":  # Stop if the user types 0
        break
    valid_item = False

    # Check if the input is an item number
    if choice.isdigit() and int(choice) in menu:
        item_number = int(choice)
        valid_item = True
    else:
        # Check if the input matches an item name
        for number in menu:
            if menu[number][0].lower() == choice:
                item_number = number
                valid_item = True
                break

    if valid_item:  # If valid item, ask for quantity
        quantity = int(input("How many " + menu[item_number][0] + "? "))
        if item_number in order:
            order[item_number] += quantity  # Add to existing order
        else:
            order[item_number] = quantity  # Add new item
    else:
        print("Invalid choice. Try again!")

# Print the bill
print("\n--- BILL ---")
print("Customer Name:", customer_name)
print("Item         Quantity    Price    Total")
total_amount = 0

for item_number in order:
    item_name = menu[item_number][0]
    item_price = menu[item_number][1]
    quantity = order[item_number]
    item_total = quantity * item_price
    total_amount += item_total
    print(item_name, " " * (12 - len(item_name)), quantity, " " * 7, "₹", item_price, "   ₹", round(item_total, 2))

print("-----------------------------")
print("Total Amount: ₹", round(total_amount, 2))
print("Thank you for dining with us !")