# TASK 4.
#<p>Finish 'hardware_inventory.py' by adding a Report option that prints the items with fewer than 10 units 
#using `stock.items()`, the total units using `stock.values()`, and all item names in one line using `stock.keys()`. 
#Run it: sell 5 units of one item, try to sell 500, restock a new 'Door Hinge' with 40 units at ₹35, then show the report. 
#Paste the output as a comment at the end of the file.</p>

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
    choice = input("\nType Sale, Restock, Report or Exit : ").lower()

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

    elif choice == "report":
        print("\nItems with fewer than 10 units:")
        for item, units in stock.items():
            if units < 10:
                print(f"{item}\t{units}")

        print("Total units :", sum(stock.values()))
        print("All items :", ", ".join(stock.keys()))

    elif choice != "exit":
        print("Invalid choice")

print("Thank You !")