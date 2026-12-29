#TASK 4.
#<p>Finish 'cricket_scorecard.py' by replacing player number 7 with the first reserve: convert `team_players` 
#to a list, change that item, and convert it back to a tuple. Then print a final scorecard of 11 lines as 
#'name - runs' and the total runs. Paste the output as a comment at the end of the file. Constraint: Do not 
#assign to a tuple index directly.</p>

team_players= ("Rohit","Virat","Dhoni","Gill","Rahul","Bumrah","Siraj","Jadeja","Ashwin","Shami","Hardik")

team_reserve=("Vaibhav","Kunal","Arshdeep")

team_run =(45,12,78,33,56,0,9,101,24,7,15)

total=0

players_list=list(team_players)
print(players_list)
players_list[6]=team_reserve[0]
print(players_list)
team_players=tuple(players_list)
print(team_players)

for i in range(len(team_players)):
    print(f"{team_players[i]} - {team_run[i]}")
    total += team_run[i]
print("Total Runs : ",total)