#TASK 4.
#<p>Write 'type_id_check.py' that stores a fee (int), a rate (float), a gym name (str), an open flag (bool), 
#a list of 3 workouts and a dictionary with a trainer's name and age, then prints the `type()` of each with a label. 
#Then set `fee_copy = fee`, print `id(fee)`and `id(fee_copy)`, change `fee_copy` to a new value and print both ids again.</p>

fee = 1200
rate = 4.3
gym_name ="H R Fitness"
open = True
workouts = ["Cardio","Yoga","Weights"]
trainer = {"name":"Dharam","age":29}

print("Fee :",type(fee))
print("Rate :",type(rate))
print("Gym name :",type(gym_name))
print("Open :",type(open))
print("Workouts :",type(workouts))
print("Trainer",type(trainer))

fee_copy = fee 
print("Id of Fee :",id(fee))
print("Id of Fee_copy :",id(fee_copy))

fee_copy = 1500
print("Id of Fee :",id(fee))
print("Id of Fee_copy :",id(fee_copy))