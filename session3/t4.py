# Q-4.
#<p>Finish 'kirana_bill.py' by printing the final total again as whole rupees, converted with `int()`. 
# Then run it for 4 units at ₹45.50 and for 2 units at ₹150, and paste both bills as a comment at the end of the file. 
# Hint: `int(191.1)` gives 191; it cuts the decimal part and does not round.</p

name=(input("Enter a Customer name : "))
iname=(input("Enter a Item name :"))
quantity=(int(input("Enter a Quantity Bought : ")))
price=(float(input("Enter a price of per unit :")))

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

print("Total Whole Rupees :\t ",str(int(total)))


# Bill-1
#"Aashapura kirana Store"
#Name of customer :       vibha
#Name of item :   sugar
#No of quantity :                 4
#price of per unit :      Rs. 45.5

#Total amount :           Rs. 182.0
#Total gst(5%) :          Rs. 9.1
#Final Total :            Rs. 191.1
#Total Whole Rupees :      191

# Bill -2
#"Aashapura kirana Store"
#Name of customer :       vibha
#Name of item :   rice
#No of quantity :                 2
#price of per unit :      Rs. 150.0

#Total amount :           Rs. 300.0
#Total gst(5%) :          Rs. 15.0
#Final Total :            Rs. 315.0
#Total Whole Rupees :      315