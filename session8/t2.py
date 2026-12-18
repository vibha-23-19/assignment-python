#TASK 2.
#<p>Extend 'password_checker.py' with a for loop over the password that counts digits, 
# uppercase letters, lowercase letters and special characters (anything else), using `isdigit()`, 
#`isupper()` and `islower()`. For 'Tops@2026' the counts must be 4, 1, 3 and 1. Print all four counts.</p>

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
 