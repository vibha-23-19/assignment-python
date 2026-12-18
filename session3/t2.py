#Q-2.
#<p>Extend 'kirana_bill.py' to calculate the item amount (quantity times price), GST at a fixed 5 percent, 
# and the final total, and print each on its own line, for example 'GST (5%): ₹9.1', joining text and numbers with
# `str()` and the + sign. Test with 4 units at ₹45.50. Hint: Calculate GST as `amount * 5 / 100`.</p>

quantity=(int(input("Enter a Quantity Bought : ")))
price=(float(input("Enter a price of per unit :")))

amount = quantity * price
gst = amount * 5/100
total = amount + gst

print("No of quantity : " + str(quantity) )
print("price of per unit : Rs." + str(price))
print("Total amount : Rs."+ str(amount))
print("Total gst(5%) : Rs."+ str(gst))
print("Final Total : Rs." + str(total)) 