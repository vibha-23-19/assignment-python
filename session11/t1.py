# TASK 1.
#<p>Write 'hardware_inventory.py' with a dictionary `stock` for a fictional hardware shop holding 6 items 
# (item name as key, units in stock between 5 and 80 as value), and print every item and its units, one per 
# line and lined up with `\t`, using a for loop on `stock.items()`.</p>

stock ={
    "Hammer": 24,
    "Nails" : 79,
    "Screws": 65,
    "Drill" : 10,
    "Wrench": 32,
    "Hooks":  12
}
for item , unit in stock.items():
    print(f"{item}\t{unit}")
