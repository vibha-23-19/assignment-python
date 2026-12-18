# TASK 4.
#<p>Finish 'tiffin_orders.py' by adding a bulk-discount branch `if tiffins >= 10:` whose body is only `pass`
# with the comment '# bulk discount to be added later'. Then run it with Asha (plan 1, 3 tiffins), Ravi (plan 9),
# Mehul (plan 2, 12 tiffins) and 'stop', and paste the output as a comment at the end of the file.</p>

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

    if number_tiffin >= 10:
        pass  # bulk discount to be added later

    tiffin = tiffin + number_tiffin
    if tiffin >= 20 :
        print("Kitchen full")
        break

    bill = bill + price * number_tiffin 

print("Total no of tiffin is : ", tiffin)
print("Total bill is : Rs.",bill)

#output

#Enter a customer name : Asha
#plan(1 Regular ₹60, 2 Jain ₹70, 3 Special ₹90) : 1
#Enter a number of tiffin :3
#Enter a customer name : Ravi
#plan(1 Regular ₹60, 2 Jain ₹70, 3 Special ₹90) : 2
#Enter a number of tiffin :9
#Enter a customer name : Mehul
#plan(1 Regular ₹60, 2 Jain ₹70, 3 Special ₹90) : 2
#Enter a number of tiffin :12
#Kitchen full
#Total no of tiffin is :  24
#Total bill is : Rs. 810