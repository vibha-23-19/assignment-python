#TASK 2.
#<p>Extend 'tiffin_orders.py' to ask for a plan number for each order: 1 Regular ₹60, 2 Jain ₹70, 3 Special ₹90. 
# If the plan number is anything else, print an error and use `continue` so the order is not counted or billed. 
# Keep a running bill and print it at the end.</p>

tiffin = 0
bill = 0

while True:
    name=(input("Enter a customer name : "))
    if name == "stop":
        break
    plan_number =int(input("plan(1 Regular ₹60, 2 Jain ₹70, 3 Special ₹90) : "))
    if plan_number == 1 :
        price = 60
    elif plan_number == 2 :
        price = 70
    elif plan_number == 3 :
        price = 90
    else :
        print("Error : invaild plan")
        continue

    number_tiffin=(int(input("Enter a number of tiffin :")))
    tiffin = tiffin + number_tiffin
    bill = bill + price * number_tiffin 

print("Total no of tiffin is : ", tiffin)
print("Total bill is : Rs.",bill)
