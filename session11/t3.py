# TASK 3.
#<p>Add a Restock option to the menu of 'hardware_inventory.py' that asks for an item and units. 
#If the item exists, add the units to its stock; if not, ask for its price and create the new key in both 
#`stock` and `prices`. Print the updated units after each restock.</p>

stock = {
    "Hammer": 24,
    "Nails": 79,
    "Screws": 65,
    "Drill": 10,
    "Wrench": 32,
    "Hooks": 12
}

prices = {
    "Hammer": 250,
    "Nails": 2,
    "Screws": 3,
    "Drill": 1500,
    "Wrench": 180,
    "Hooks": 15
}

choice = ""

while choice != "exit":
    choice = input("\nType Sale, Restock or Exit : ").lower()

    if choice == "sale":
        item = input("Item : ").title()

        if item not in stock:
            print("Not available")
            continue

        quantity = int(input("Quantity : "))

        if quantity <= 0:
            print("Invalid quantity")
        elif quantity > stock[item]:
            print("Not enough stock")
        else:
            stock[item] = stock[item] - quantity
            print(f"Bill : {item} X {quantity} @ Rs.{prices[item]} = Rs.{quantity * prices[item]}")

    elif choice == "restock":
        item = input("Item : ").title()
        units = int(input("Units : "))

        if units <= 0:
            print("Invalid units")
            continue

        if item in stock:
            stock[item] = stock[item] + units
        else:
            price = int(input("Price per unit : "))
            stock[item] = units
            prices[item] = price

        print(f"Updated units of {item} : {stock[item]}")

    elif choice != "exit":
        print("Invalid choice")

print("Thank You !")