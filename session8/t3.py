#TASK 3.
#<p>Add a strength rating to 'password_checker.py' using if-elif-else: 'Strong' if the length is 8 
# or more and every one of the four counts is at least 1, 'Medium' if the length is 6 or more with 
# at least one digit and one letter, otherwise 'Weak'. Test with 'Tops@2026', 'tops2026' and 'abcde'.</p>

password = (input("Enter a password : "))

digits = 0 
upper = 0
lower = 0
spchar = 0

for char in password:
    if char.isdigit():
        digits = digits + 1
    elif char.isupper():
        upper = upper + 1
    elif char.islower():
        lower = lower +1
    else:
        spchar = spchar + 1

print("Digits : ", digits)
print("Uppercase : ", upper)
print("Lowercase : ", lower)
print("Special characters :",spchar)  
 

if len(password) >= 8 and digits >=1 and upper >=1 and lower >=1 and spchar>=1:
    strength = "strong"
elif len(password) >=6 and digits >= 1 and (upper +lower) >=1 :
    strength = "Medium"
else :
    strength = "Weak"
    
print("Strength : ",strength)