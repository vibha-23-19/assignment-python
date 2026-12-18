#TASK 4.
#<p>Finish 'password_checker.py' by printing a masked version that keeps the first 2 and last 2 characters 
#and replaces the middle with stars, so 'Tops@2026' shows as 'To*****26'. Run the program for 'Tops@2026', 
#'tops2026' and 'abcde', and paste the outputs as a comment at the end of the file. 
#Hint: Repeat a star with `"*" * 5`; use slices for the first and last 2 characters.</p>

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

masked = password[:2] +"*" * (len(password)-4) + password[-2:]
print("Masked of password : ",masked)