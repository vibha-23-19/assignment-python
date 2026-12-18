#TASK 3.
#<p>Add a kitchen capacity limit of 20 tiffins to 'tiffin_orders.py': as soon as the running total of tiffins 
# reaches or goes above 20, print 'Kitchen full' and leave the loop with `break`. Test with three orders 
# of 8, 7 and 9 tiffins on plan 1.</p>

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
    if tiffin >= 20 :
        print("Kitchen full")
        break

    bill = bill + price * number_tiffin 

print("Total no of tiffin is : ", tiffin)
print("Total bill is : Rs.",bill)

