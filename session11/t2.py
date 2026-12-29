# TASK 2.
#<p>Add a dictionary `prices` with the same 6 keys (₹ per unit) to 'hardware_inventory.py', 
#and a while-loop menu with Sale and Exit. For a sale, ask for an item and quantity, check `if item in stock`, 
#reduce the stock and print the bill. Print 'Not available' or 'Not enough stock' otherwise. Hint: Update with 
#`stock[item] = stock[item] - quantity`. Constraint: Do not use try/except.</p>

stock ={
    "Hammer": 24,
    "Nails" : 79,
    "Screws": 65,
    "Drill" : 10,
    "Wrench": 32,
    "Hooks" : 12
}

price ={
    "Hammer": 250,
    "Nails" : 2,
    "Screws": 3,
    "Drill" : 1500,
    "Wrench": 180,
    "Hooks" : 15
}
choice= ""

while choice != "exit":
    choice =(input("\nType Sale or Exit :")).lower()

    if choice =="sale":
        item=(input("Item : ")).title()

        if item not in stock:
            print("Not available")
            continue
        quantity =int(input("Quanatity :"))

        if quantity <= 0:
            print("Invalid Quantity")
        elif quantity > stock[item]:
            print("Not enough stock")
        else:
            stock[item]=stock[item]-quantity
            print(f"Bill : {item} X {quantity} @ {price[item]} = {quantity * price[item]}")

    elif choice !="exit":
        print("Invalid choice")

print("Thank You !")