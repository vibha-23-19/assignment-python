#TASK 2.
#<p>Add a tuple `team_runs` of 11 integers between 0 and 120 to 'cricket_scorecard.py', in the same order 
#as the players. Use a for loop to find the highest score, then use `team_runs.index(highest)` 
#to print the top scorer's name from `team_players`. Constraint: Do not use `max()`.</p>

team_players= ("Rohit","Virat","Dhoni","Gill","Rahul","Bumrah","Siraj","Jadeja","Ashwin","Shami","Hardik")
team_run =(45,12,78,33,56,0,9,101,24,7,15)

for i in range(11):
    print(team_players[i] , " - ", team_run[i])

highest = team_run[0]
for run in team_run:
    if run > highest:
        highest=run
top_index = team_run.index(highest)
print("Top scorer : ",team_players[top_index], "with", highest , "Runs")