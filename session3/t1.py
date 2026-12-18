# Q-1.
#<p>Write 'kirana_bill.py' that asks for a customer name, an item name, the quantity bought and the price per unit, 
# and prints one line with the customer, item and quantity. Store the quantity using `int()` and the price using 
# `float()`. Hint: `input()` always returns text, so convert before doing any arithmetic. Constraint: Do not use if/else; 
# it is not taught yet.</p>

name=(input("Enter a Customer name : "))
iname=(input("Enter a Item name :"))
quantity=(int(input("Enter a Quantity Bought : ")))
price=(float(input("Enter a price of per unit :")))

print("Name of customer :", name ,"Name of item :",iname,"Total No Quantity :",quantity,"Per unit price :",price)