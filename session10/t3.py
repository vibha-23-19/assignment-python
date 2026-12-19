#TASK 3.
#<p>Add a tuple `reserves` of 3 fictional names to 'cricket_scorecard.py' and join it to the players using 
#the + sign to build the tuple `full_squad`. Print the squad size with `len()` and each name on its own line with a for loop.</p>

team_players= ("Rohit","Virat","Dhoni","Gill","Rahul","Bumrah","Siraj","Jadeja","Ashwin","Shami","Hardik")

team_reserves=("Vaibhav","Kunal","Arshdeep")

full_squad = team_players + team_reserves

print("Squad Size : ", len(full_squad))

for name in full_squad:
    print(name)