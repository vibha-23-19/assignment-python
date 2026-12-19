#TASK 1 .
#<p>Write 'cricket_scorecard.py' with a tuple `team_players` of 11 fictional player names.
#Use slicing to print the 2 openers, the middle order (positions 3 to 7) and the last 3 players 
#using a negative index, and use indexing to print the captain (first name) and the last name in the tuple.
# Hint: In a slice the end index is not included.</p>

team_players= ("Rohit","Virat","Dhoni","Gill","Rahul","Bumrah","Siraj","Jadeja","Ashwin","Shami","Hardik")

print("Captain(first name) : ",team_players[0])
print("Last name : ",team_players[-1])
print("Openers : ",team_players[:2])
print("Middle order : ",team_players[2:7])
print("Last 3 players : ",team_players[-3:])