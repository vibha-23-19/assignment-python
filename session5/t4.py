# TASK 4.
#<p>Finish 'canteen_menu.py' with a for loop over a canteen board name you invent (at least 15 characters, with spaces)
#that counts the vowels and the spaces, and prints both counts. Run the whole program and paste its output as a comment 
#at the end of the file.Hint: Test each letter with `if letter in "aeiouAEIOU":`.</p>

board_name= "Aashapura Student Food Corner"

vowel=0
spaces=0

for letter in board_name:
    if letter in "aeiouAEIOU":
        vowel = vowel+1
    elif letter == " " :
        spaces = spaces+1
print("Vowels in the name  : " ,vowel)
print("Spaces in the name : ",spaces)

#vowel = 11
#speaces = 3 