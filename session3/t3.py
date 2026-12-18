#Q-3.
#<p>Format the bill in 'kirana_bill.py' using escape characters: print your made-up shop name inside double quotes using 
# `\"`, put a blank line between the customer details and the amounts using `\n`, and line up every label and amount using 
# `\t`. Constraint: Use only print() with escape characters; do not use f-strings or `format()`.</p>
name="vibha"
iname="sugar"
quantity=4
price=45.50

amount = quantity * price
gst = amount * 5/100
total = amount + gst

print("\"Aashapura kirana Store\"")
print("Name of customer : \t", name)
print("Name of item :\t",iname)
print("No of quantity : \t\t" , str(quantity) )
print("price of per unit :\t Rs." , str(price))

print("\nTotal amount :\t\t Rs.", str(amount))
print("Total gst(5%) :\t\t Rs.",str(gst))
print("Final Total :\t\t Rs." , str(total)) 