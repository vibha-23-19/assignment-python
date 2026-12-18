# TASK 2.
#<p>Add a second list of 8 prices in ₹ (each between 15 and 120) to 'canteen_menu.py' and use a for loop to add up 
#all the prices and count how many dishes cost more than ₹60, then print both numbers. Hint: Create `total = 0` and 
#`costly_count = 0` before the loop.</p>

price=[40,60,25,30,90,70,20,89]
total=0
costly_count=0

for i in price:
    total = total + i
    if i > 60:
        costly_count = costly_count + 1
print("Total of all price : Rs.",total)
print("Dishes costing more than Rs. 60 is : ",costly_count) 