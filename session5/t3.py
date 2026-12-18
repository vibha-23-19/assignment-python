# TASK 3.
#<p>Add a for loop with `range()` to 'canteen_menu.py' that prints a weekly offer slip for 6 days, such as 'Day 1: ₹10 off', 
#where the discount starts at ₹10 and rises by ₹5 each day, ending with 'Day 6: ₹35 off'. Hint: `range(1, 7)
# gives the numbers 1 to 6.</p>

for i in range(1,7):
    discount = 10 + (i-1) * 5
    print("Day", i , "Rs.",discount,"% off")

