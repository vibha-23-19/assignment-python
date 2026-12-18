# TASK 1.
#<p>Write 'tiffin_orders.py' that uses `while True` to keep taking orders for a fictional tiffin service 
# (customer name, then number of tiffins) and uses `break` to stop when the customer name is typed as 'stop'. 
# Print the total tiffins ordered at the end. Hint: Check for 'stop' straight after the name is typed, 
# before asking for the number of tiffins.</p>

tiffin = 0

while True:
    name=(input("Enter a customer name : "))
    if name == "stop":
        break
    number_tiffin=(int(input("Enter a number of tiffin :")))
    tiffin = tiffin + number_tiffin
print("Total no of tiffin  is : ", tiffin)
