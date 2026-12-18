# TASK 1.
#<p>Write 'fest_gate.py' that uses a while loop to keep asking for visitor names at the gate of a fictional college 
#fest until the user types 'done', then prints how many visitors entered, not counting 'done'. Hint: Ask for the first 
#name before the loop and ask again at the end of each round. Constraint: Do not use break; it is taught later.</p>

name =(input("Enter a Visitor Name : "))
count_visitor = 0

while name != "done":
    count_visitor = count_visitor + 1
    name =(input("Enter a visitor name : "))

print("Total visitors : ", count_visitor)